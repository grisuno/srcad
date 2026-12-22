"""Records a candidate evolution into an SRR ROM."""

from __future__ import annotations

from collections import deque

import numpy as np

from . import conway, metrics
from .rom import ROMWriter

try:
    from scipy import ndimage
except Exception:
    ndimage = None


class BasicEventDetector:
    def __init__(self, interval: int = 25, history: int = 8,
                 quiet_delta: float = 0.0005):
        self.interval = int(interval)
        self.recent = deque(maxlen=int(history))
        self.quiet_delta = float(quiet_delta)
        self.quiet = 0
        self.last_objects = None
        self.stable = 0
        self.settled = False

    def __call__(self, gen, grid, prev, row):
        events = []
        alive = float(row["alive"])
        delta = float(row["delta"])
        if delta <= self.quiet_delta and alive > 0:
            self.quiet += 1
        else:
            self.quiet = 0
        if self.quiet == 4:
            events.append(("crystallized", {"alive": alive, "delta": delta}))
        if alive == 0.0:
            events.append(("extinct", {}))
        for k, old in enumerate(self.recent, start=1):
            if old.shape == grid.shape and np.array_equal(old, grid):
                events.append(("periodic", {"period": k * self.interval}))
                break
        self.recent.appendleft(np.asarray(grid, dtype=bool).copy())
        if ndimage is not None:
            _, count = ndimage.label(np.asarray(grid, dtype=bool))
            count = int(count)
            if (
                self.last_objects
                and abs(count - self.last_objects)
                >= max(2, self.last_objects // 5)
            ):
                events.append(
                    ("objects", {"count": count, "previous": self.last_objects})
                )
            if count and count == self.last_objects:
                self.stable += 1
                if self.stable == 4 and not self.settled:
                    events.append(("objects_settled", {"count": count}))
                    self.settled = True
            else:
                self.stable = 0
                self.settled = False
            self.last_objects = count
        return events


def record_candidate(
    path,
    seed,
    generations: int,
    checkpoint_interval: int = 50,
    discovery: dict | None = None,
    architecture: dict | None = None,
    validation: dict | None = None,
    event_interval: int = 25,
    engine_meta: dict | None = None,
    wrap: bool = False,
):
    seed = np.asarray(seed, dtype=bool)
    h, w = seed.shape
    engine = {
        "automaton": "Conway",
        "rules": "B3/S23",
        "boundary": "periodic" if wrap else "fixed",
        "width": int(w),
        "height": int(h),
        "checkpoint_interval": int(checkpoint_interval),
        "event_interval": int(event_interval),
        "update": "synchronous",
    }
    if engine_meta:
        engine.update(engine_meta)

    writer = ROMWriter(path, engine)
    writer.set_seed(seed)
    writer.add_checkpoint(0, seed)
    detector = BasicEventDetector(interval=event_interval)

    grid = seed.copy()
    prev = grid.copy()
    for gen in range(1, int(generations) + 1):
        grid = conway.step(grid, wrap=wrap)
        m = metrics.summarize(grid, prev)
        row = {
            "alive": float(m["alive"][0]),
            "delta": float(m["delta"][0]),
            "entropy": float(m["entropy"][0]),
            "coherence": float(m["coherence"][0]),
            "score": float(m["score"][0]),
        }
        writer.add_metrics(gen, **row)
        if gen % checkpoint_interval == 0:
            writer.add_checkpoint(gen, grid)
            for kind, data in detector(gen, grid, prev, row):
                writer.add_event(gen, kind, **data)
        prev = grid

    last_gen = writer.checkpoints[-1][0] if writer.checkpoints else 0
    if last_gen != int(generations):
        writer.add_checkpoint(int(generations), grid)

    writer.set_discovery(discovery)
    if architecture is not None:
        writer.set_architecture(architecture)
    if validation is not None:
        writer.set_validation(validation)
    return writer.close()
