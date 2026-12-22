# API

## app/live.py
Depends on: `app/renderer.py`, `srcad/discovery.py`, `srcad/functional.py`, `srcad/recorder.py`
Imported by: `app/main.py`, `tests/test_found.py`
- `cycle_preset` (function) `app/live.py:30` `def cycle_preset(n, direction)`
- `run_live` (function) `app/live.py:104` `def run_live(args)`

## app/main.py
Depends on: `app/live.py`, `app/player.py`
Imported by: `play.py`
- `main` (function) `app/main.py:7` `def main(argv)`

## app/player.py
Depends on: `app/renderer.py`, `srcad/replay.py`, `srcad/rom.py`
Imported by: `app/main.py`, `tests/test_found.py`
- `run_player` (function) `app/player.py:57` `def run_player(args)`
- `fit_zoom` (function) `app/player.py:94` `def fit_zoom()`
- `center` (function) `app/player.py:103` `def center()`
- `gen_to_x` (function) `app/player.py:112` `def gen_to_x(g)`
- `x_to_gen` (function) `app/player.py:117` `def x_to_gen(x)`

## app/renderer.py
Imported by: `app/live.py`, `app/player.py`
- `layout` (function) `app/renderer.py:27` `def layout(n)`
- `score_color` (function) `app/renderer.py:34` `def score_color(score)`
- `fingerprint_color` (function) `app/renderer.py:45` `def fingerprint_color(fp)`
- `grid_surface` (function) `app/renderer.py:66` `def grid_surface(grid, prev)`
- `UniverseView.compose` (method) `app/renderer.py:72` `def compose(self, grids, prev)`
- `draw_text` (function) `app/renderer.py:105` `def draw_text(screen, font, text, pos, color)`
- `draw_panel` (function) `app/renderer.py:111` `def draw_panel(screen, font, title, lines, origin)`

## discover.py
Depends on: `srcad/discovery.py`, `srcad/recorder.py`
- `main` (function) `discover.py:10` `def main()`

## srcad/conway.py
- `step` (function) `srcad/conway.py:8` `def step(grid, wrap)` -- Advance one generation.
- `evolve` (function) `srcad/conway.py:25` `def evolve(grid, generations, wrap)`
- `random_seed` (function) `srcad/conway.py:32` `def random_seed(height, width, density, rng)`
- `batch_random` (function) `srcad/conway.py:37` `def batch_random(n, height, width, density, rng)`
- `stamp` (function) `srcad/conway.py:42` `def stamp(grid, pattern, x, y)` -- OR a 2D pattern into a grid at (x, y), clipped to bounds.
- `extract` (function) `srcad/conway.py:56` `def extract(grid, x, y, h, w)`

## srcad/discovery.py
Imported by: `app/live.py`, `discover.py`, `tests/test_discovery.py`
- `EpisodicArchive.__init__` (method) `srcad/discovery.py:14` `def __init__(self, alive_bins, entropy_bins, coherence_bins)`
- `EpisodicArchive.key` (method) `srcad/discovery.py:22` `def key(self, alive, entropy, coherence)`
- `EpisodicArchive.offer` (method) `srcad/discovery.py:28` `def offer(self, seed, score, meta)`
- `EpisodicArchive.sample` (method) `srcad/discovery.py:41` `def sample(self, rng, n)`
- `EpisodicArchive.best` (method) `srcad/discovery.py:48` `def best(self)`
- `EpisodicArchive.top` (method) `srcad/discovery.py:53` `def top(self, k)`
- `DiscoveryEngine.__init__` (method) `srcad/discovery.py:61` `def __init__(self, universes, height, width, horizon, density, elite_frac, mutation_rate, immigrant_rate...`
- `DiscoveryEngine.species_count` (method) `srcad/discovery.py:118` `def species_count(self)`
- `DiscoveryEngine.step` (method) `srcad/discovery.py:121` `def step(self)`
- `DiscoveryEngine.resize` (method) `srcad/discovery.py:228` `def resize(self, n)`
- `DiscoveryEngine.snapshot` (method) `srcad/discovery.py:265` `def snapshot(self)`

## srcad/formal.py
Imported by: `tests/test_formal.py`, `tests/test_laws.py`
- `gate_nand` (function) `srcad/formal.py:6` `def gate_nand(a, b)`
- `gate_xor` (function) `srcad/formal.py:12` `def gate_xor(a, b)`
- `parity3` (function) `srcad/formal.py:16` `def parity3(a, b, c)`
- `cell5` (function) `srcad/formal.py:20` `def cell5(cells, r, c)`
- `next_cell5` (function) `srcad/formal.py:26` `def next_cell5(cells, r, c)`
- `life_step_5x5` (function) `srcad/formal.py:37` `def life_step_5x5(cells)`
- `life_step2_5x5` (function) `srcad/formal.py:47` `def life_step2_5x5(cells)`

## srcad/functional.py
Imported by: `app/live.py`, `tests/test_found.py`, `tests/test_functional.py`
- `FunctionalProbe.__init__` (method) `srcad/functional.py:11` `def __init__(self, specs, settle, settle_delta, margin, port_size, decoy_shift)`
- `FunctionalProbe.architecture` (method) `srcad/functional.py:29` `def architecture(self, shape, settle, out_shift)`
- `FunctionalProbe.evaluate` (method) `srcad/functional.py:48` `def evaluate(self, seed)`
- `matches` (function) `srcad/functional.py:66` `def matches(outs, fn)`

## srcad/metrics.py
- `alive_fraction` (function) `srcad/metrics.py:13` `def alive_fraction(grid)`
- `change_fraction` (function) `srcad/metrics.py:17` `def change_fraction(a, b)`
- `block_entropy` (function) `srcad/metrics.py:23` `def block_entropy(grid, block)`
- `spatial_coherence` (function) `srcad/metrics.py:37` `def spatial_coherence(grid)`
- `crystallization` (function) `srcad/metrics.py:48` `def crystallization(alive, delta, entropy, coherence, alive_target, alive_width, entropy_target, entropy_width)`
- `summarize` (function) `srcad/metrics.py:74` `def summarize(grid, prev, block)`

## srcad/recorder.py
Depends on: `srcad/rom.py`
Imported by: `app/live.py`, `discover.py`, `verify.py`
- `BasicEventDetector.__init__` (method) `srcad/recorder.py:19` `def __init__(self, interval, history, quiet_delta)`
- `BasicEventDetector.__call__` (method) `srcad/recorder.py:29` `def __call__(self, gen, grid, prev, row)`
- `record_candidate` (function) `srcad/recorder.py:69` `def record_candidate(path, seed, generations, checkpoint_interval, discovery, architecture, validation...`

## srcad/replay.py
Depends on: `srcad/rom.py`
Imported by: `app/player.py`, `tests/test_rom.py`, `verify.py`
- `Replayer.__init__` (method) `srcad/replay.py:15` `def __init__(self, rom)`
- `Replayer.grid_at` (method) `srcad/replay.py:20` `def grid_at(self, gen)`
- `Replayer.invalidate` (method) `srcad/replay.py:35` `def invalidate(self)`
- `ExecutionSession.__init__` (method) `srcad/replay.py:43` `def __init__(self, replayer, architecture, base_gen)`
- `ExecutionSession.run` (method) `srcad/replay.py:56` `def run(self, program)`
- `ExecutionSession.save` (method) `srcad/replay.py:80` `def save(self, path)`

## srcad/rom.py
Imported by: `app/player.py`, `srcad/recorder.py`, `srcad/replay.py`, `tests/test_found.py`, `tests/test_rom.py`, `verify.py`
- `pack_grid` (function) `srcad/rom.py:23` `def pack_grid(grid)`
- `unpack_grid` (function) `srcad/rom.py:28` `def unpack_grid(data, shape)`
- `ROMWriter.__init__` (method) `srcad/rom.py:39` `def __init__(self, path, engine)`
- `ROMWriter.set_seed` (method) `srcad/rom.py:52` `def set_seed(self, grid)`
- `ROMWriter.add_checkpoint` (method) `srcad/rom.py:55` `def add_checkpoint(self, gen, grid)`
- `ROMWriter.add_metrics` (method) `srcad/rom.py:60` `def add_metrics(self, gen, alive, delta, entropy, coherence, score)`
- `ROMWriter.add_event` (method) `srcad/rom.py:71` `def add_event(self, gen, kind)`
- `ROMWriter.set_architecture` (method) `srcad/rom.py:74` `def set_architecture(self, architecture)`
- `ROMWriter.set_validation` (method) `srcad/rom.py:77` `def set_validation(self, validation)`
- `ROMWriter.set_discovery` (method) `srcad/rom.py:80` `def set_discovery(self, discovery)`
- `ROMWriter.close` (method) `srcad/rom.py:83` `def close(self)`
- `ROM.__init__` (method) `srcad/rom.py:142` `def __init__(self, path, verify)`
- `ROM.width` (method) `srcad/rom.py:177` `def width(self)`
- `ROM.height` (method) `srcad/rom.py:181` `def height(self)`
- `ROM.wrap` (method) `srcad/rom.py:185` `def wrap(self)`
- `ROM.verify_integrity` (method) `srcad/rom.py:188` `def verify_integrity(self)`
- `ROM.seed` (method) `srcad/rom.py:196` `def seed(self)`
- `ROM.checkpoint_gens` (method) `srcad/rom.py:199` `def checkpoint_gens(self)`
- `ROM.checkpoint_grid` (method) `srcad/rom.py:202` `def checkpoint_grid(self, gen)`
- `ROM.has_checkpoint` (method) `srcad/rom.py:206` `def has_checkpoint(self, gen)`

## srcad/verifier.py
- `GridReplayer.__init__` (method) `srcad/verifier.py:25` `def __init__(self, grid, wrap)`
- `GridReplayer.grid_at` (method) `srcad/verifier.py:30` `def grid_at(self, gen)`
- `decode_region` (function) `srcad/verifier.py:34` `def decode_region(grid, region, mode)`
- `inject_bits` (function) `srcad/verifier.py:49` `def inject_bits(grid, port, bits, pattern, spacing)`
- `run_program` (function) `srcad/verifier.py:64` `def run_program(replayer, architecture, input_bits, settle, gen)`
- `expected_output` (function) `srcad/verifier.py:99` `def expected_output(program)`
- `truth_table` (function) `srcad/verifier.py:109` `def truth_table(fn, nbits)`
- `verify_architecture` (function) `srcad/verifier.py:117` `def verify_architecture(replayer, architecture, spec, nbits, settle)`
- `glider_architecture` (function) `srcad/verifier.py:133` `def glider_architecture(origin, travel)`
- `selftest` (function) `srcad/verifier.py:157` `def selftest()`

## verify.py
Depends on: `srcad/__init__.py`, `srcad/recorder.py`, `srcad/replay.py`, `srcad/rom.py`
- `main` (function) `verify.py:13` `def main()`
