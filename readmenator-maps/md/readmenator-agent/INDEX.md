# Index

| File | Purpose | Subsystem | Symbols | Used by |
|------|---------|-----------|---------|---------|
| `app/__init__.py` | - | app | 0 | 0 |
| `app/live.py` | Live multi-universe training view. | app | 4 | 2 |
| `app/main.py` | - | app | 1 | 1 |
| `app/player.py` | Pygame ROM player: timeline, zoom, overlays, branching-free replay. | app | 7 | 2 |
| `app/renderer.py` | Shared pygame rendering helpers. | app | 9 | 2 |
| `discover.py` | - | root | 1 | 0 |
| `install.sh` | - | root | 0 | 0 |
| `play.py` | - | root | 0 | 0 |
| `srcad/__init__.py` | SRCAD: Self-Referential Cellular Architecture Discovery. | srcad | 0 | 5 |
| `srcad/conway.py` | Batched Conway's Game of Life engine (B3/S23) on numpy arrays. | srcad | 6 | 0 |
| `srcad/discovery.py` | Evolutionary discovery engine with episodic (MAP-Elites style) memory. | srcad | 19 | 3 |
| `srcad/formal.py` | Pure-Python reference semantics, translatable to Lean by TestMe. | srcad | 7 | 2 |
| `srcad/functional.py` | Functional probing: does an emergent configuration implement a known gate? | srcad | 5 | 3 |
| `srcad/metrics.py` | Crystallization metrics over Game of Life configurations. | srcad | 7 | 0 |
| `srcad/recorder.py` | Records a candidate evolution into an SRR ROM. | srcad | 4 | 3 |
| `srcad/replay.py` | Deterministic replay with seeking, plus branching execution sessions. | srcad | 8 | 3 |
| `srcad/rom.py` | SRCAD Replay ROM (.srr): a zip container of scientific evidence. | srcad | 26 | 6 |
| `srcad/verifier.py` | External verification: the universe executes, an independent spec judges. | srcad | 11 | 0 |
| `tests/test_conway.py` | - | tests | 5 | 0 |
| `tests/test_discovery.py` | - | tests | 2 | 0 |
| `tests/test_formal.py` | - | tests | 4 | 0 |
| `tests/test_found.py` | - | tests | 2 | 0 |
| `tests/test_functional.py` | - | tests | 2 | 0 |
| `tests/test_laws.py` | - | tests | 9 | 0 |
| `tests/test_rom.py` | - | tests | 2 | 0 |
| `tests/test_verifier.py` | - | tests | 3 | 0 |
| `verify.py` | - | root | 1 | 0 |
