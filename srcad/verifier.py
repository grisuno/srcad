"""External verification: the universe executes, an independent spec judges."""

from __future__ import annotations

from types import SimpleNamespace

import numpy as np

from . import conway

SPECS = {
    "and": lambda b: int(all(b)),
    "or": lambda b: int(any(b)),
    "nand": lambda b: int(not all(b)),
    "nor": lambda b: int(not any(b)),
    "xor": lambda b: int(sum(b) % 2),
    "xnor": lambda b: int(not (sum(b) % 2)),
    "not": lambda b: int(not b[0]),
    "wire": lambda b: int(b[0]),
    "majority": lambda b: int(sum(b) * 2 > len(b)),
}


class GridReplayer:
    def __init__(self, grid, wrap: bool = False):
        self.grid = np.asarray(grid, dtype=bool)
        self.wrap = bool(wrap)
        self.rom = SimpleNamespace(wrap=self.wrap)

    def grid_at(self, gen: int):
        return conway.evolve(self.grid, int(gen), wrap=self.wrap)


def decode_region(grid, region, mode: str = "parity"):
    x, y, h, w = [int(v) for v in region]
    block = np.asarray(grid, dtype=bool)[x:x + h, y:y + w]
    count = int(block.sum())
    if mode == "parity":
        return count % 2
    if mode == "any":
        return int(count > 0)
    if mode == "majority":
        return int(count * 2 > block.size)
    if mode == "count":
        return count
    raise ValueError(f"unknown decode mode: {mode}")


def inject_bits(grid, port, bits, pattern, spacing=None):
    x, y, h, w = [int(v) for v in port["region"]]
    pattern = np.asarray(pattern, dtype=bool)
    ph, pw = pattern.shape
    spacing = int(
        spacing or port.get("spacing") or max(ph + 1, h // max(1, len(bits)))
    )
    for i, bit in enumerate(bits):
        if not bit:
            continue
        gx = x + (w - pw) // 2
        gy = y + i * spacing
        conway.stamp(grid, pattern, gx, gy)


def run_program(replayer, architecture: dict, input_bits, settle=None, gen=None):
    ports = architecture["ports"]
    settle = int(architecture.get("settle", 40)) if settle is None else int(settle)
    base_gen = (
        int(architecture.get("base_generation", 0)) if gen is None else int(gen)
    )
    grid = replayer.grid_at(base_gen).copy()
    inject = architecture.get("inject", {})
    pattern = inject.get("pattern", [[1]])
    spacing = inject.get("spacing")
    order = architecture.get("input_order") or sorted(
        name for name in ports if name.startswith("in")
    )
    bits = list(input_bits)
    cursor = 0
    for name in order:
        width = int(ports[name].get("bits", 1))
        chunk = bits[cursor:cursor + width]
        cursor += width
        inject_bits(grid, ports[name], chunk, pattern, spacing=spacing)
    for _ in range(settle):
        grid = conway.step(grid, wrap=getattr(replayer.rom, "wrap", False))
    outputs = {
        name: decode_region(grid, port["region"], port.get("decode", "parity"))
        for name, port in ports.items()
        if name.startswith("out")
    }
    return {
        "grid": grid,
        "outputs": outputs,
        "settle": settle,
        "base_generation": base_gen,
    }


def expected_output(program: dict):
    spec = program.get("spec")
    if spec is None:
        return None
    fn = SPECS.get(spec) if isinstance(spec, str) else None
    if fn is None:
        return None
    return int(fn(program.get("inputs", [])))


def truth_table(fn, nbits: int):
    rows = []
    for value in range(1 << nbits):
        bits = [(value >> (nbits - 1 - i)) & 1 for i in range(nbits)]
        rows.append((bits, int(fn(bits))))
    return rows


def verify_architecture(replayer, architecture: dict, spec: str, nbits: int,
                        settle=None):
    fn = SPECS[spec]
    results = []
    for bits, expected in truth_table(fn, nbits):
        run = run_program(replayer, architecture, bits, settle=settle)
        observed = next(iter(run["outputs"].values()), None)
        results.append({
            "inputs": bits,
            "expected": expected,
            "observed": observed,
            "pass": observed == expected,
        })
    return results


def glider_architecture(origin=(10, 10), travel: int = 8):
    x, y = origin
    pattern = conway.GLIDER
    pad = 4 * travel + 4
    evolved = conway.evolve(np.pad(pattern, pad), 4 * travel)
    coords = np.argwhere(evolved)
    r0, c0 = coords.min(axis=0) - pad
    r1, c1 = coords.max(axis=0) - pad
    eh, ew = int(r1 - r0 + 1), int(c1 - c0 + 1)
    return {
        "base_generation": 0,
        "settle": 4 * travel,
        "input_order": ["in_a"],
        "ports": {
            "in_a": {"region": [x, y, *pattern.shape], "bits": 1},
            "out": {
                "region": [x + int(r0), y + int(c0), eh, ew],
                "decode": "any",
            },
        },
        "inject": {"pattern": pattern.tolist(), "spacing": pattern.shape[0] + 2},
    }


def selftest():
    rep = GridReplayer(np.zeros((96, 96), dtype=bool))
    arch = glider_architecture()
    runs = []
    for bit in (1, 0):
        run = run_program(rep, arch, [bit])
        observed = run["outputs"]["out"]
        runs.append({"bit": bit, "output": observed, "pass": observed == bit})
    return runs
