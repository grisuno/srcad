"""Functional probing: does an emergent configuration implement a known gate?"""

from __future__ import annotations

import numpy as np

from . import verifier


class FunctionalProbe:
    def __init__(
        self,
        specs=("and", "or", "xor", "nand", "nor", "xnor"),
        settle: int = 32,
        settle_delta: int = 8,
        margin: int = 6,
        port_size: int = 5,
        decoy_shift: int | None = None,
    ):
        self.specs = tuple(specs)
        self.settle = int(settle)
        self.settle_delta = int(settle_delta)
        self.margin = int(margin)
        self.port_size = int(port_size)
        self.decoy_shift = int(
            decoy_shift if decoy_shift is not None else port_size + 14
        )

    def architecture(self, shape, settle=None, out_shift: int = 0):
        h, w = [int(v) for v in shape]
        ps, m = self.port_size, self.margin
        settle = self.settle if settle is None else int(settle)
        ports = {}
        for i, name in enumerate(("in_a", "in_b")):
            ports[name] = {"region": [m + i * (ps + 2), m, ps, ps], "bits": 1}
        ports["out"] = {
            "region": [m, max(m, w - m - ps - int(out_shift)), ps, ps],
            "decode": "parity",
        }
        return {
            "base_generation": 0,
            "settle": settle,
            "input_order": ["in_a", "in_b"],
            "ports": ports,
            "inject": {"pattern": [[1]], "spacing": ps + 1},
        }

    def evaluate(self, seed):
        seed = np.asarray(seed, dtype=bool)
        rep = verifier.GridReplayer(seed)
        observations = {}
        for settle in (self.settle, self.settle + self.settle_delta):
            for label, shift in (("primary", 0), ("decoy", self.decoy_shift)):
                outs = {}
                for value in range(4):
                    bits = [(value >> 1) & 1, value & 1]
                    arch = self.architecture(seed.shape, settle=settle, out_shift=shift)
                    run = verifier.run_program(rep, arch, bits)
                    outs[tuple(bits)] = next(iter(run["outputs"].values()), None)
                observations[(settle, label)] = outs

        findings = []
        for spec in self.specs:
            fn = verifier.SPECS[spec]

            def matches(outs, fn=fn):
                return all(
                    outs[bits] == int(fn(list(bits))) for bits in outs
                )

            settles = (self.settle, self.settle + self.settle_delta)
            primary = all(
                matches(observations[(s, "primary")]) for s in settles
            )
            ambiguous = any(
                matches(observations[(s, "decoy")]) for s in settles
            )
            findings.append({
                "spec": spec,
                "passed": bool(primary and not ambiguous),
                "primary_pass": bool(primary),
                "ambiguous": bool(ambiguous),
                "p_chance": 2.0 ** -(2 * 4),
                "observations": {
                    f"{s}:{label}": {
                        f"{b[0]}{b[1]}": v for b, v in outs.items()
                    }
                    for (s, label), outs in observations.items()
                },
            })
        return findings
