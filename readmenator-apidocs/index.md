# conway API Reference

> Generated offline by readmenator: 19 modules, 137 documented entities, documentation coverage 14.0% (16/114 public items). Deterministic, zero tokens: signatures from source, docs parsed from Google, NumPy, reST, Javadoc/JSDoc/Doxygen, C# XML, and Rustdoc comments.

Navigate: [Interactive architecture and flows](flows.html) | [Architecture and flows (Mermaid)](architecture.md) | [Class hierarchy](classes.md) | [General index](genindex.md) | [Coverage and warnings](COVERAGE.md) | [`api/index.json`](api/index.json) | [HTML browser](index.html)

Languages: py (18), sh (1)

## Modules

### `.`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`discover`](modules/discover.py.md) |  | 0 | 1 | 0.0% |
| [`install.sh`](modules/install.sh.md) |  | 0 | 0 | 0.0% |
| [`play`](modules/play.py.md) |  | 0 | 0 | 0.0% |
| [`verify`](modules/verify.py.md) |  | 0 | 1 | 0.0% |

### `app`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`app`](modules/app.__init__.py.md) |  | 0 | 0 | 0.0% |
| [`app.live`](modules/app.live.py.md) | Live multi-universe training view. | 0 | 2 | 33.3% |
| [`app.main`](modules/app.main.py.md) |  | 0 | 1 | 0.0% |
| [`app.player`](modules/app.player.py.md) | Pygame ROM player: timeline, zoom, overlays, branching-free replay. | 0 | 1 | 50.0% |
| [`app.renderer`](modules/app.renderer.py.md) | Shared pygame rendering helpers. | 1 | 7 | 11.1% |

### `srcad`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`srcad`](modules/srcad.__init__.py.md) | SRCAD: Self-Referential Cellular Architecture Discovery. | 0 | 0 | 100.0% |
| [`srcad.conway`](modules/srcad.conway.py.md) | Batched Conway's Game of Life engine (B3/S23) on numpy arrays. | 0 | 6 | 42.9% |
| [`srcad.discovery`](modules/srcad.discovery.py.md) | Evolutionary discovery engine with episodic (MAP-Elites style) memory. | 2 | 11 | 7.1% |
| [`srcad.formal`](modules/srcad.formal.py.md) | Pure-Python reference semantics, translatable to Lean by TestMe. | 0 | 7 | 12.5% |
| [`srcad.functional`](modules/srcad.functional.py.md) | Functional probing: does an emergent configuration implement a known gate? | 1 | 3 | 20.0% |
| [`srcad.metrics`](modules/srcad.metrics.py.md) | Crystallization metrics over Game of Life configurations. | 0 | 6 | 14.3% |
| [`srcad.recorder`](modules/srcad.recorder.py.md) | Records a candidate evolution into an SRR ROM. | 1 | 3 | 20.0% |
| [`srcad.replay`](modules/srcad.replay.py.md) | Deterministic replay with seeking, plus branching execution sessions. | 2 | 6 | 22.2% |
| [`srcad.rom`](modules/srcad.rom.py.md) | SRCAD Replay ROM (.srr): a zip container of scientific evidence. | 2 | 20 | 4.3% |
| [`srcad.verifier`](modules/srcad.verifier.py.md) | External verification: the universe executes, an independent spec judges. | 1 | 10 | 8.3% |
