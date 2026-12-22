# SRCAD

**Self-Referential Cellular Architecture Discovery** - discovering computational
architectures that emerge inside Conway's Game of Life and archiving them as
reproducible, verifiable ROMs.

![SRCAD live view: 256 Game of Life universes evolving in parallel](docs/images/universes.png)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![Pygame](https://img.shields.io/badge/pygame-2.6-green?style=for-the-badge)
![Lean](https://img.shields.io/badge/Lean_4-formal-blue?style=for-the-badge)
[![License: AGPL-NOAI-1.0](https://img.shields.io/badge/License-AGPL--NOAI--1.0-red.svg)](LICENSE)

> License: AGPLv3 + NO Anthropic + NO OpenAI + NO Google/Alphabet + NO xAI/Grok
> (`AGPL-NOAI-1.0`). See [`LICENSE`](LICENSE) and
> [`docs/AGPL-NOAI-1.0.md`](docs/AGPL-NOAI-1.0.md).

The substrate, the search space and the validation environment are the same
automaton: Conway B3/S23. SRCAD does not train an external network that produces
a circuit. It searches for a configuration `C0` whose orbit under `F_GoL`
contains a functional organization, and that organization is tested by running
inside the same cellular universe.

## Protocol

```
seed C0 ──F_GoL──▶ evolution ──▶ candidate ──▶ ROM .srr
                                                  │
                       ┌──────────────────────────┴──────────────────┐
                       ▼                                             ▼
               historical replay                        execution with new inputs
               (C0 → C1 → ... → CT)                     (spatial ports + external spec)
```

- **The universe executes.**
- **An external verifier decides**: canonical truth table, dual settle and a
  decoy region. A `FOUND` banner appears only when the external verdict is
  positive, never from a heuristic.

## Features

- Batched numpy B3/S23 engine with fixed or periodic boundaries.
- Evolutionary discovery with episodic memory (MAP-Elites style archive over
  alive/entropy/coherence niches).
- Anti-collapse diversity: random immigrants, staggered horizons and
  per-species fingerprints.
- `.srr` ROM format: seed, checkpoints, metrics, events, architecture,
  validation and SHA-256 hashes.
- Deterministic replay with checkpoint seeking and branching execution
  sessions.
- Pygame player: timeline with event markers, zoom/pan, port overlays and
  screenshots.
- Live multi-universe view while training: from 2 universes up to as many as
  the hardware supports.
- External port verifier with injectable patterns and decoders (parity, any,
  majority, count).
- Functional probe with `FOUND` banner; every finding is saved as an evidence
  ROM.
- Lean 4 + TestMe formal laws over a pure Python reference.

## Install

```bash
./install.sh            # creates .venv with testme_lean
# or, with system dependencies already present:
python3 -c "import numpy, pygame, scipy, pytest"
```

Requires Python 3.14, numpy, pygame, scipy and pytest. Formal verification
requires Lean 4 (elan) and `testme_lean`.

## Usage

Every command lives in the `Makefile`:

```bash
make help               # list all shortcuts
make run                # live multi-universe view
make run U=256 GRID=64  # hundreds of universes
make train              # headless discovery -> ROM .srr
make play               # replay the newest ROM
make demo               # verified glider-wire demo
make test               # pytest
make test-lean          # pytest + Lean kernel
make test-all           # both suites
make snapshot           # regenerate docs/images/universes.png
```

Live-view keys: `[`/`]` universes, `+`/`-` speed, `B` score/species border,
`V` FOUND probe on/off, `S` save ROM, `H` help, `ESC` quit.

## Repository layout

```
conway/
├── Makefile               # run/train/test/demo shortcuts
├── discover.py            # headless search -> .srr ROM
├── play.py                # ROM player / live view
├── verify.py              # external verification through ports
├── srcad/
│   ├── conway.py          # batched B3/S23 engine (numpy)
│   ├── metrics.py         # stability, coherence, entropy, crystallization
│   ├── discovery.py       # evolutionary search + episodic memory
│   ├── rom.py             # SRR format (writer/reader)
│   ├── recorder.py        # candidate recording
│   ├── replay.py          # replay with seeking + branched sessions
│   ├── verifier.py        # ports, injection, decoding, specs
│   ├── functional.py      # gate probe behind the FOUND banner
│   └── formal.py          # pure reference translatable to Lean
├── app/                   # renderer, live, player, main (pygame)
├── tests/                 # pytest + TestMe laws
├── Lean/                  # Lean 4 project (vendored Testme runtime)
└── dataset/               # generated ROMs (git ignored)
```

## The `.srr` ROM

Every discovery is a zip of scientific evidence: `manifest.json` with SHA-256
hashes, a packed seed, periodic checkpoints, per-generation metrics, events,
port architecture and validation results. Replay is deterministic: same seed +
B3/S23 + boundary means same trajectory. No images are stored; the ROM keeps
what is needed to reconstruct the universe.

## Formal verification

TestMe translates pure Python functions to Lean 4 and the kernel checks every
`@law`:

```bash
make test-lean
```

Today it verifies concrete laws over the formal reference (`srcad/formal.py`):
still life, blinker period, NAND/XOR and parity, plus a pytest bridge that
compares that reference against the numpy engine on random grids.

Honest limit: the kernel does not reduce loops compiled to `let rec` over
`Value`, so the formal reference is fixed-size (5x5) and loop-free. Proving a
full CPU requires a Lean model of the discovered architecture and a refinement
proof against the reference interpreter; that is future work, not a per-function
law.

## Status

v0.1. Discovery guided by crystallization, reproducible ROMs, a player with
time travel, a view of hundreds of universes and external verification through
ports are working. There is **no** CPU yet, not even a verified universal gate:
the functional probe can report `FOUND` for a 2-input spec with
`p(chance) ≈ 1/256` per dual settle, and every finding is saved as a ROM for
independent inspection.

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/Y8Y2Z73AV)

<!-- testme-footer -->

---

Tested with [TestMe](https://github.com/grisuno/testme)

<!-- /testme-footer -->

<!-- deploynator-footer -->

---

Deployed with [deploynator](https://github.com/grisuno/deploynator)

<!-- /deploynator-footer -->
