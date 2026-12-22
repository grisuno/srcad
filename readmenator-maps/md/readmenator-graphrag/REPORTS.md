# GraphRAG Community Reports

Entities: 240 | Relationships: 643 | Communities: 5 | Themes: 3 | Text units: 158

Query with `readmenator . ask "<question>"` (local: BM25 + Personalized PageRank; global: map-reduce over these reports) or the MCP tool `readmenator.graphrag`.

## Project overview (`root`, root, rating 7.0)

27 files in 5 communities and 3 themes. Highest-impact communities: app (7.0), srcad: rom (6.3), srcad: formal (5.2). God nodes: srcad/rom.py, app/live.py, app/player.py, srcad/__init__.py, srcad/replay.py.

- [app] rating 7.0: `srcad/functional.py` ranks 1 by PageRank, 3 importers, 5 symbols: Functional probing: does an emergent configuration implement a known gate?
- [srcad: rom] rating 6.3: `srcad/rom.py` ranks 1 by PageRank, 6 importers, 26 symbols: SRCAD Replay ROM (.srr): a zip container of scientific evidence.
- [srcad: formal] rating 5.2: `srcad/__init__.py` ranks 1 by PageRank, 5 importers, 0 symbols: SRCAD: Self-Referential Cellular Architecture Discovery.
- [unassigned files] rating 2.6: `app/__init__.py` ranks 1 by PageRank, 0 importers, 0 symbols.
- [srcad: discovery] rating 2.5: `srcad/discovery.py` ranks 1 by PageRank, 3 importers, 19 symbols: Evolutionary discovery engine with episodic (MAP-Elites style) memory.
- Key entities: file:app/player.py, sym:app/live.py::run_live@104, file:srcad/rom.py, file:srcad/replay.py, file:tests/test_laws.py, file:srcad/formal.py
- Children: t0, t1, t2
- Root rating = highest community rating.

## app + srcad: discovery (`t0`, theme, rating 7.0)

Theme of 2 communities and 11 files: app (8 files, rating 7.0); srcad: discovery (3 files, rating 2.5).

- [app] `srcad/functional.py` ranks 1 by PageRank, 3 importers, 5 symbols: Functional probing: does an emergent configuration implement a known gate?
- [app] `app/live.py` ranks 2 by PageRank, 2 importers, 4 symbols: Live multi-universe training view.
- [srcad: discovery] `srcad/discovery.py` ranks 1 by PageRank, 3 importers, 19 symbols: Evolutionary discovery engine with episodic (MAP-Elites style) memory.
- [srcad: discovery] `discover.py` ranks 2 by PageRank, 0 importers, 1 symbols.
- Key entities: file:app/player.py, sym:app/live.py::run_live@104, file:srcad/discovery.py, file:discover.py
- Children: c0, c3
- Theme rating = highest child community rating.

## srcad: rom + srcad: formal (`t1`, theme, rating 6.3)

Theme of 2 communities and 11 files: srcad: rom (5 files, rating 6.3); srcad: formal (6 files, rating 5.2).

- [srcad: rom] `srcad/rom.py` ranks 1 by PageRank, 6 importers, 26 symbols: SRCAD Replay ROM (.srr): a zip container of scientific evidence.
- [srcad: rom] `srcad/recorder.py` ranks 2 by PageRank, 3 importers, 4 symbols: Records a candidate evolution into an SRR ROM.
- [srcad: formal] `srcad/__init__.py` ranks 1 by PageRank, 5 importers, 0 symbols: SRCAD: Self-Referential Cellular Architecture Discovery.
- [srcad: formal] `srcad/formal.py` ranks 2 by PageRank, 2 importers, 7 symbols: Pure-Python reference semantics, translatable to Lean by TestMe.
- Key entities: file:srcad/rom.py, file:srcad/replay.py, file:tests/test_laws.py, file:srcad/formal.py
- Children: c2, c1
- Theme rating = highest child community rating.

## unassigned files (`t2`, theme, rating 2.6)

Theme of 1 communities and 5 files: unassigned files (5 files, rating 2.6).

- [unassigned files] `app/__init__.py` ranks 1 by PageRank, 0 importers, 0 symbols.
- [unassigned files] `install.sh` ranks 2 by PageRank, 0 importers, 0 symbols.
- Key entities: file:srcad/verifier.py, file:srcad/conway.py
- Children: c4
- Theme rating = highest child community rating.

## app (`c0`, community, rating 7.0)

8 files under app (py 8), mostly utility. Core file srcad/functional.py (PageRank 0.0555, imported by 3 files): Functional probing: does an emergent configuration implement a known gate? Key abstractions: FunctionalProbe, architecture, evaluate, matches, cycle_preset, run_live. Depends on srcad: rom (4), srcad: discovery (1).

- `srcad/functional.py` ranks 1 by PageRank, 3 importers, 5 symbols: Functional probing: does an emergent configuration implement a known gate?
- `app/live.py` ranks 2 by PageRank, 2 importers, 4 symbols: Live multi-universe training view.
- `app/player.py` ranks 3 by PageRank, 2 importers, 7 symbols: Pygame ROM player: timeline, zoom, overlays, branching-free replay.
- Hotspot `app/live.py`: 4 symbols, 15 connections (score 0.66).
- Hotspot `app/player.py`: 7 symbols, 13 connections (score 0.63).
- Surprising bridge: play.py <-> test_laws.py (8 hops across communities).
- Key entities: file:app/player.py, sym:app/live.py::run_live@104, file:app/live.py, file:app/renderer.py, sym:app/player.py::run_player@57, file:srcad/functional.py, file:tests/test_found.py, sym:srcad/functional.py::evaluate@48
- Rating 7.0/10 = 7 x PageRank share 1.00 + 3 x risk 0.00. Internal imports: 10.

## srcad: rom (`c2`, community, rating 6.3)

5 files under srcad (py 5), mostly utility. Core file srcad/rom.py (PageRank 0.1290, imported by 6 files): SRCAD Replay ROM (.srr): a zip container of scientific evidence. Key abstractions: ROMWriter, ROM, pack_grid, unpack_grid, set_seed, add_checkpoint. Depends on srcad: formal (2). Used by app (4), srcad: discovery (1).

- `srcad/rom.py` ranks 1 by PageRank, 6 importers, 26 symbols: SRCAD Replay ROM (.srr): a zip container of scientific evidence.
- `srcad/recorder.py` ranks 2 by PageRank, 3 importers, 4 symbols: Records a candidate evolution into an SRR ROM.
- `srcad/replay.py` ranks 3 by PageRank, 3 importers, 8 symbols: Deterministic replay with seeking, plus branching execution sessions.
- Hotspot `srcad/rom.py`: 26 symbols, 15 connections (score 1.00).
- Hotspot `verify.py`: 1 symbols, 12 connections (score 0.50).
- Key entities: file:srcad/rom.py, file:srcad/replay.py, sym:srcad/recorder.py::record_candidate@69, file:srcad/recorder.py, sym:tests/test_rom.py::test_rom_roundtrip_and_replay@8, file:verify.py, file:tests/test_rom.py, sym:verify.py::main@13
- Rating 6.3/10 = 7 x PageRank share 0.89 + 3 x risk 0.00. Internal imports: 7.

## srcad: formal (`c1`, community, rating 5.2)

6 files under tests (py 6), mostly testing. Core file srcad/__init__.py (PageRank 0.0808, imported by 5 files): SRCAD: Self-Referential Cellular Architecture Discovery. Key abstractions: gate_nand, gate_xor, parity3, cell5, next_cell5, life_step_5x5. Used by srcad: rom (2).

- `srcad/__init__.py` ranks 1 by PageRank, 5 importers, 0 symbols: SRCAD: Self-Referential Cellular Architecture Discovery.
- `srcad/formal.py` ranks 2 by PageRank, 2 importers, 7 symbols: Pure-Python reference semantics, translatable to Lean by TestMe.
- `tests/test_conway.py` ranks 3 by PageRank, 0 importers, 5 symbols.
- Hotspot `tests/test_formal.py`: 4 symbols, 5 connections (score 0.26).
- Hotspot `tests/test_laws.py`: 9 symbols, 3 connections (score 0.26).
- Surprising bridge: play.py <-> test_laws.py (8 hops across communities).
- Key entities: file:tests/test_laws.py, file:srcad/formal.py, file:tests/test_conway.py, file:tests/test_formal.py, file:tests/test_verifier.py, file:srcad/__init__.py, sym:tests/test_formal.py::test_unrolled_life_two_steps_matches_numpy@19, sym:srcad/formal.py::life_step_5x5@37
- Rating 5.2/10 = 7 x PageRank share 0.74 + 3 x risk 0.00. Internal imports: 5.

## unassigned files (`c4`, community, rating 2.6)

5 files under srcad (py 4, sh 1), mostly utility. Core file app/__init__.py (PageRank 0.0223, imported by 0 files). Key abstractions: step, evolve, random_seed, batch_random, stamp, extract.

- `app/__init__.py` ranks 1 by PageRank, 0 importers, 0 symbols.
- `install.sh` ranks 2 by PageRank, 0 importers, 0 symbols.
- `srcad/conway.py` ranks 3 by PageRank, 0 importers, 6 symbols: Batched Conway's Game of Life engine (B3/S23) on numpy arrays.
- Hotspot `srcad/verifier.py`: 11 symbols, 3 connections (score 0.29).
- Hotspot `srcad/metrics.py`: 7 symbols, 2 connections (score 0.19).
- Key entities: file:srcad/verifier.py, file:srcad/conway.py, file:srcad/metrics.py, sym:srcad/metrics.py::summarize@74, sym:srcad/verifier.py::run_program@64, sym:srcad/conway.py::evolve@25, sym:srcad/conway.py::random_seed@32, sym:srcad/verifier.py::selftest@157
- Rating 2.6/10 = 7 x PageRank share 0.38 + 3 x risk 0.00. Internal imports: 0.

## srcad: discovery (`c3`, community, rating 2.5)

3 files under srcad (py 3), mostly utility. Core file srcad/discovery.py (PageRank 0.0602, imported by 3 files): Evolutionary discovery engine with episodic (MAP-Elites style) memory. Key abstractions: EpisodicArchive, DiscoveryEngine, key, offer, sample, best. Depends on srcad: rom (1). Used by app (1).

- `srcad/discovery.py` ranks 1 by PageRank, 3 importers, 19 symbols: Evolutionary discovery engine with episodic (MAP-Elites style) memory.
- `discover.py` ranks 2 by PageRank, 0 importers, 1 symbols.
- `tests/test_discovery.py` ranks 3 by PageRank, 0 importers, 2 symbols.
- Hotspot `srcad/discovery.py`: 19 symbols, 7 connections (score 0.57).
- Hotspot `discover.py`: 1 symbols, 8 connections (score 0.34).
- Surprising bridge: test_discovery.py <-> test_laws.py (8 hops across communities).
- Key entities: file:srcad/discovery.py, file:discover.py, sym:srcad/discovery.py::_breed@171, sym:srcad/discovery.py::_complete@136, sym:srcad/discovery.py::DiscoveryEngine@60, sym:srcad/discovery.py::resize@228, file:tests/test_discovery.py, sym:srcad/discovery.py::__init__@14
- Rating 2.5/10 = 7 x PageRank share 0.35 + 3 x risk 0.00. Internal imports: 2.
