# Documentation Coverage

Overall: **14.0%** (16 of 114 public modules, types, and callables). Data members are excluded from the ratio.

[Back to index](index.md)

## By kind

| Kind | Documented | Total | Coverage |
|---|---|---|---|
| class | 1 | 10 | 10.0% |
| constructor | 0 | 9 | 0.0% |
| function | 2 | 42 | 4.8% |
| method | 0 | 31 | 0.0% |
| module | 13 | 19 | 68.4% |
| property | 0 | 3 | 0.0% |

## By module (lowest first)

| Module | Documented | Total | Coverage |
|---|---|---|---|
| [`app`](modules/app.__init__.py.md) | 0 | 1 | 0.0% |
| [`app.main`](modules/app.main.py.md) | 0 | 2 | 0.0% |
| [`discover`](modules/discover.py.md) | 0 | 2 | 0.0% |
| [`install.sh`](modules/install.sh.md) | 0 | 1 | 0.0% |
| [`play`](modules/play.py.md) | 0 | 1 | 0.0% |
| [`verify`](modules/verify.py.md) | 0 | 2 | 0.0% |
| [`srcad.rom`](modules/srcad.rom.py.md) | 1 | 23 | 4.3% |
| [`srcad.discovery`](modules/srcad.discovery.py.md) | 1 | 14 | 7.1% |
| [`srcad.verifier`](modules/srcad.verifier.py.md) | 1 | 12 | 8.3% |
| [`app.renderer`](modules/app.renderer.py.md) | 1 | 9 | 11.1% |
| [`srcad.formal`](modules/srcad.formal.py.md) | 1 | 8 | 12.5% |
| [`srcad.metrics`](modules/srcad.metrics.py.md) | 1 | 7 | 14.3% |
| [`srcad.functional`](modules/srcad.functional.py.md) | 1 | 5 | 20.0% |
| [`srcad.recorder`](modules/srcad.recorder.py.md) | 1 | 5 | 20.0% |
| [`srcad.replay`](modules/srcad.replay.py.md) | 2 | 9 | 22.2% |
| [`app.live`](modules/app.live.py.md) | 1 | 3 | 33.3% |
| [`srcad.conway`](modules/srcad.conway.py.md) | 3 | 7 | 42.9% |
| [`app.player`](modules/app.player.py.md) | 1 | 2 | 50.0% |
| [`srcad`](modules/srcad.__init__.py.md) | 1 | 1 | 100.0% |

## Warnings

DOC001 undocumented public item, DOC002 parameter not documented, DOC003 documented parameter missing from the signature (stale doc), DOC004 return value not documented, DOC005 raised exception not documented.

DOC001: 97

- DOC001 `app/__init__.py:1` module app/__init__.py is not documented
- DOC001 `app/live.py:30` function cycle_preset is not documented
- DOC001 `app/live.py:104` function run_live is not documented
- DOC001 `app/main.py:1` module app/main.py is not documented
- DOC001 `app/main.py:7` function main is not documented
- DOC001 `app/player.py:57` function run_player is not documented
- DOC001 `app/renderer.py:27` function layout is not documented
- DOC001 `app/renderer.py:34` function score_color is not documented
- DOC001 `app/renderer.py:45` function fingerprint_color is not documented
- DOC001 `app/renderer.py:66` function grid_surface is not documented
- DOC001 `app/renderer.py:71` class UniverseView is not documented
- DOC001 `app/renderer.py:72` method UniverseView.compose is not documented
- DOC001 `app/renderer.py:105` function draw_text is not documented
- DOC001 `app/renderer.py:111` function draw_panel is not documented
- DOC001 `discover.py:1` module discover.py is not documented
- DOC001 `discover.py:10` function main is not documented
- DOC001 `install.sh:1` module install.sh is not documented
- DOC001 `play.py:1` module play.py is not documented
- DOC001 `srcad/conway.py:25` function evolve is not documented
- DOC001 `srcad/conway.py:32` function random_seed is not documented
- DOC001 `srcad/conway.py:37` function batch_random is not documented
- DOC001 `srcad/conway.py:56` function extract is not documented
- DOC001 `srcad/discovery.py:13` class EpisodicArchive is not documented
- DOC001 `srcad/discovery.py:14` constructor EpisodicArchive.__init__ is not documented
- DOC001 `srcad/discovery.py:22` method EpisodicArchive.key is not documented
- DOC001 `srcad/discovery.py:28` method EpisodicArchive.offer is not documented
- DOC001 `srcad/discovery.py:41` method EpisodicArchive.sample is not documented
- DOC001 `srcad/discovery.py:48` method EpisodicArchive.best is not documented
- DOC001 `srcad/discovery.py:53` method EpisodicArchive.top is not documented
- DOC001 `srcad/discovery.py:60` class DiscoveryEngine is not documented
- DOC001 `srcad/discovery.py:61` constructor DiscoveryEngine.__init__ is not documented
- DOC001 `srcad/discovery.py:118` method DiscoveryEngine.species_count is not documented
- DOC001 `srcad/discovery.py:121` method DiscoveryEngine.step is not documented
- DOC001 `srcad/discovery.py:228` method DiscoveryEngine.resize is not documented
- DOC001 `srcad/discovery.py:265` method DiscoveryEngine.snapshot is not documented
- DOC001 `srcad/formal.py:6` function gate_nand is not documented
- DOC001 `srcad/formal.py:12` function gate_xor is not documented
- DOC001 `srcad/formal.py:16` function parity3 is not documented
- DOC001 `srcad/formal.py:20` function cell5 is not documented
- DOC001 `srcad/formal.py:26` function next_cell5 is not documented
- DOC001 `srcad/formal.py:37` function life_step_5x5 is not documented
- DOC001 `srcad/formal.py:47` function life_step2_5x5 is not documented
- DOC001 `srcad/functional.py:10` class FunctionalProbe is not documented
- DOC001 `srcad/functional.py:11` constructor FunctionalProbe.__init__ is not documented
- DOC001 `srcad/functional.py:29` method FunctionalProbe.architecture is not documented
- DOC001 `srcad/functional.py:48` method FunctionalProbe.evaluate is not documented
- DOC001 `srcad/metrics.py:13` function alive_fraction is not documented
- DOC001 `srcad/metrics.py:17` function change_fraction is not documented
- DOC001 `srcad/metrics.py:23` function block_entropy is not documented
- DOC001 `srcad/metrics.py:37` function spatial_coherence is not documented
- DOC001 `srcad/metrics.py:48` function crystallization is not documented
- DOC001 `srcad/metrics.py:74` function summarize is not documented
- DOC001 `srcad/recorder.py:18` class BasicEventDetector is not documented
- DOC001 `srcad/recorder.py:19` constructor BasicEventDetector.__init__ is not documented
- DOC001 `srcad/recorder.py:29` method BasicEventDetector.__call__ is not documented
- DOC001 `srcad/recorder.py:69` function record_candidate is not documented
- DOC001 `srcad/replay.py:14` class Replayer is not documented
- DOC001 `srcad/replay.py:15` constructor Replayer.__init__ is not documented
- DOC001 `srcad/replay.py:20` method Replayer.grid_at is not documented
- DOC001 `srcad/replay.py:35` method Replayer.invalidate is not documented
- DOC001 `srcad/replay.py:56` method ExecutionSession.run is not documented
- DOC001 `srcad/replay.py:80` method ExecutionSession.save is not documented
- DOC001 `srcad/rom.py:23` function pack_grid is not documented
- DOC001 `srcad/rom.py:28` function unpack_grid is not documented
- DOC001 `srcad/rom.py:38` class ROMWriter is not documented
- DOC001 `srcad/rom.py:39` constructor ROMWriter.__init__ is not documented
- DOC001 `srcad/rom.py:52` method ROMWriter.set_seed is not documented
- DOC001 `srcad/rom.py:55` method ROMWriter.add_checkpoint is not documented
- DOC001 `srcad/rom.py:60` method ROMWriter.add_metrics is not documented
- DOC001 `srcad/rom.py:71` method ROMWriter.add_event is not documented
- DOC001 `srcad/rom.py:74` method ROMWriter.set_architecture is not documented
- DOC001 `srcad/rom.py:77` method ROMWriter.set_validation is not documented
- DOC001 `srcad/rom.py:80` method ROMWriter.set_discovery is not documented
- DOC001 `srcad/rom.py:83` method ROMWriter.close is not documented
- DOC001 `srcad/rom.py:141` class ROM is not documented
- DOC001 `srcad/rom.py:142` constructor ROM.__init__ is not documented
- DOC001 `srcad/rom.py:177` property ROM.width is not documented
- DOC001 `srcad/rom.py:181` property ROM.height is not documented
- DOC001 `srcad/rom.py:185` property ROM.wrap is not documented
- DOC001 `srcad/rom.py:188` method ROM.verify_integrity is not documented
- DOC001 `srcad/rom.py:196` method ROM.seed is not documented
- DOC001 `srcad/rom.py:199` method ROM.checkpoint_gens is not documented
- DOC001 `srcad/rom.py:202` method ROM.checkpoint_grid is not documented
- DOC001 `srcad/rom.py:206` method ROM.has_checkpoint is not documented
- DOC001 `srcad/verifier.py:24` class GridReplayer is not documented
- DOC001 `srcad/verifier.py:25` constructor GridReplayer.__init__ is not documented
- DOC001 `srcad/verifier.py:30` method GridReplayer.grid_at is not documented
- DOC001 `srcad/verifier.py:34` function decode_region is not documented
- DOC001 `srcad/verifier.py:49` function inject_bits is not documented
- DOC001 `srcad/verifier.py:64` function run_program is not documented
- DOC001 `srcad/verifier.py:99` function expected_output is not documented
- DOC001 `srcad/verifier.py:109` function truth_table is not documented
- DOC001 `srcad/verifier.py:117` function verify_architecture is not documented
- DOC001 `srcad/verifier.py:133` function glider_architecture is not documented
- DOC001 `srcad/verifier.py:157` function selftest is not documented
- DOC001 `verify.py:1` module verify.py is not documented
- DOC001 `verify.py:13` function main is not documented
