"""Deterministic replay with seeking, plus branching execution sessions."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from . import conway
from .rom import ROM


class Replayer:
    def __init__(self, rom: ROM):
        self.rom = rom
        self._gen = None
        self._grid = None

    def grid_at(self, gen: int):
        gen = int(max(0, min(gen, self.rom.total_generations)))
        if self._grid is not None and gen == self._gen:
            return self._grid
        if self._grid is not None and gen == self._gen + 1:
            self._grid = conway.step(self._grid, wrap=self.rom.wrap)
            self._gen = gen
            return self._grid
        base = max(g for g in self.rom.checkpoint_gens() if g <= gen)
        grid = self.rom.checkpoint_grid(base)
        for _ in range(gen - base):
            grid = conway.step(grid, wrap=self.rom.wrap)
        self._gen, self._grid = gen, grid
        return grid

    def invalidate(self):
        self._gen = None
        self._grid = None


class ExecutionSession:
    """A branch off a ROM: inject a program and run it without touching evidence."""

    def __init__(self, replayer: Replayer, architecture: dict, base_gen: int | None = None):
        self.replayer = replayer
        self.architecture = architecture
        self.base_gen = (
            int(architecture.get("base_generation", 0))
            if base_gen is None
            else int(base_gen)
        )
        self.grid = replayer.grid_at(self.base_gen).copy()
        self.trace = []
        self.program = None
        self.outputs = None

    def run(self, program: dict):
        from . import verifier

        self.program = program
        bits = program.get("inputs", [])
        settle = program.get("settle")
        result = verifier.run_program(
            self.replayer,
            self.architecture,
            bits,
            settle=settle,
            gen=self.base_gen,
        )
        self.grid = result["grid"]
        self.outputs = result["outputs"]
        self.trace.append({
            "program": program.get("name", "anonymous"),
            "inputs": bits,
            "outputs": self.outputs,
            "spec": program.get("spec"),
            "expected": verifier.expected_output(program),
        })
        return self.trace[-1]

    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        meta = {
            "base_generation": self.base_gen,
            "architecture": self.architecture,
            "program": self.program,
            "outputs": self.outputs,
            "trace": self.trace,
        }
        path.with_suffix(".json").write_text(json.dumps(meta, indent=2))
        np.save(path.with_suffix(".grid.npy"), self.grid)
        return path
