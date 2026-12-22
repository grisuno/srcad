"""SRCAD Replay ROM (.srr): a zip container of scientific evidence."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

FORMAT = "SRCAD-ROM"
VERSION = "0.1"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pack_grid(grid):
    g = np.asarray(grid, dtype=np.uint8)
    return np.packbits(g.reshape(-1)).tobytes(), [int(s) for s in g.shape]


def unpack_grid(data: bytes, shape):
    raw = np.frombuffer(data, dtype=np.uint8)
    n = int(np.prod(shape))
    return np.unpackbits(raw)[:n].reshape(shape).astype(bool)


def _json_bytes(obj) -> bytes:
    return json.dumps(obj, indent=2, sort_keys=False).encode("utf-8")


class ROMWriter:
    def __init__(self, path, engine: dict):
        self.path = Path(path)
        self.engine = dict(engine)
        self.seed_payload = None
        self.seed_shape = None
        self.checkpoints: list[tuple[int, bytes, list[int]]] = []
        self.metric_rows: list[dict] = []
        self.events: list[dict] = []
        self.architecture = None
        self.validation = None
        self.discovery = None
        self.total_generations = 0

    def set_seed(self, grid):
        self.seed_payload, self.seed_shape = pack_grid(grid)

    def add_checkpoint(self, gen: int, grid):
        payload, shape = pack_grid(grid)
        self.checkpoints.append((int(gen), payload, shape))
        self.total_generations = max(self.total_generations, int(gen))

    def add_metrics(self, gen: int, alive: float, delta: float, entropy: float,
                    coherence: float, score: float):
        self.metric_rows.append({
            "gen": int(gen),
            "alive": float(alive),
            "delta": float(delta),
            "entropy": float(entropy),
            "coherence": float(coherence),
            "score": float(score),
        })

    def add_event(self, gen: int, kind: str, **data):
        self.events.append({"gen": int(gen), "kind": kind, "data": data})

    def set_architecture(self, architecture):
        self.architecture = architecture

    def set_validation(self, validation):
        self.validation = validation

    def set_discovery(self, discovery):
        self.discovery = discovery

    def close(self):
        if self.seed_payload is None:
            raise ValueError("ROM has no seed")
        self.path.parent.mkdir(parents=True, exist_ok=True)

        blobs: dict[str, bytes] = {"seed.bin": self.seed_payload}
        checkpoint_meta = []
        for gen, payload, shape in self.checkpoints:
            name = f"checkpoints/gen_{gen:08d}.bin"
            blobs[name] = payload
            checkpoint_meta.append({
                "gen": gen,
                "name": name,
                "shape": shape,
                "sha256": _sha(payload),
            })

        buf = io.StringIO()
        writer = csv.DictWriter(
            buf,
            fieldnames=["gen", "alive", "delta", "entropy", "coherence", "score"],
        )
        writer.writeheader()
        for row in self.metric_rows:
            writer.writerow(row)
        text_files = {
            "metrics.csv": buf.getvalue().encode("utf-8"),
            "events.json": _json_bytes(self.events),
        }
        if self.architecture is not None:
            text_files["architecture.json"] = _json_bytes(self.architecture)
        if self.validation is not None:
            text_files["validation.json"] = _json_bytes(self.validation)
        if self.discovery is not None:
            text_files["discovery.json"] = _json_bytes(self.discovery)

        manifest = {
            "format": FORMAT,
            "version": VERSION,
            "created": datetime.now(timezone.utc).isoformat(),
            "engine": self.engine,
            "seed": {"shape": self.seed_shape, "encoding": "packbits"},
            "total_generations": self.total_generations,
            "checkpoints": checkpoint_meta,
            "hashes": {
                name: _sha(payload) for name, payload in blobs.items()
            } | {name: _sha(payload) for name, payload in text_files.items()},
        }

        with zipfile.ZipFile(self.path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("manifest.json", _json_bytes(manifest))
            for name, payload in blobs.items():
                z.writestr(name, payload)
            for name, payload in text_files.items():
                z.writestr(name, payload)
        return self.path


class ROM:
    def __init__(self, path, verify: bool = False):
        self.path = Path(path)
        with zipfile.ZipFile(self.path) as z:
            self.files = {name: z.read(name) for name in z.namelist()}
        self.manifest = json.loads(self.files["manifest.json"])
        if self.manifest.get("format") != FORMAT:
            raise ValueError(f"not a {FORMAT} file: {self.path}")
        self.engine = self.manifest["engine"]
        self.seed_shape = self.manifest["seed"]["shape"]
        self.total_generations = int(self.manifest.get("total_generations", 0))
        self._checkpoints = {
            int(c["gen"]): c for c in self.manifest.get("checkpoints", [])
        }
        self.events = json.loads(self.files.get("events.json", b"[]"))
        self.architecture = self._optional_json("architecture.json")
        self.validation = self._optional_json("validation.json")
        self.discovery = self._optional_json("discovery.json")
        self.metrics = self._parse_metrics()
        self.metrics_by_gen = {int(row["gen"]): row for row in self.metrics}
        if verify:
            self.verify_integrity()

    def _optional_json(self, name):
        if name in self.files:
            return json.loads(self.files[name])
        return None

    def _parse_metrics(self):
        text = self.files.get("metrics.csv", b"").decode("utf-8")
        rows = []
        for row in csv.DictReader(io.StringIO(text)):
            rows.append({k: (int(v) if k == "gen" else float(v)) for k, v in row.items()})
        return rows

    @property
    def width(self) -> int:
        return int(self.engine["width"])

    @property
    def height(self) -> int:
        return int(self.engine["height"])

    @property
    def wrap(self) -> bool:
        return self.engine.get("boundary") == "periodic"

    def verify_integrity(self) -> bool:
        hashes = self.manifest.get("hashes", {})
        for name, expected in hashes.items():
            payload = self.files.get(name)
            if payload is None or _sha(payload) != expected:
                raise ValueError(f"integrity check failed for {name}")
        return True

    def seed(self):
        return unpack_grid(self.files["seed.bin"], self.seed_shape)

    def checkpoint_gens(self):
        return sorted(self._checkpoints)

    def checkpoint_grid(self, gen: int):
        meta = self._checkpoints[int(gen)]
        return unpack_grid(self.files[meta["name"]], meta["shape"])

    def has_checkpoint(self, gen: int) -> bool:
        return int(gen) in self._checkpoints
