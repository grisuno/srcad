# Symbols

| Symbol | Kind | File:Line | Signature |
|--------|------|-----------|-----------|
| `_save_best` | function | `app/live.py:42` | `def _save_best(engine, out_dir, generations)` |
| `_save_finding` | function | `app/live.py:72` | `def _save_finding(seed, finding, probe, engine, out_dir)` |
| `cycle_preset` | function | `app/live.py:30` | `def cycle_preset(n, direction)` |
| `run_live` | function | `app/live.py:104` | `def run_live(args)` |
| `main` | function | `app/main.py:7` | `def main(argv)` |
| `_port_color` | function | `app/player.py:34` | `def _port_color(name)` |
| `_validation_badge` | function | `app/player.py:42` | `def _validation_badge(validation)` |
| `center` | function | `app/player.py:103` | `def center()` |
| `fit_zoom` | function | `app/player.py:94` | `def fit_zoom()` |
| `gen_to_x` | function | `app/player.py:112` | `def gen_to_x(g)` |
| `run_player` | function | `app/player.py:57` | `def run_player(args)` |
| `x_to_gen` | function | `app/player.py:117` | `def x_to_gen(x)` |
| `UniverseView` | class | `app/renderer.py:71` | `class UniverseView` |
| `_rgb` | function | `app/renderer.py:54` | `def _rgb(grid, prev)` |
| `compose` | method | `app/renderer.py:72` | `def compose(self, grids, prev)` |
| `draw_panel` | function | `app/renderer.py:111` | `def draw_panel(screen, font, title, lines, origin)` |
| `draw_text` | function | `app/renderer.py:105` | `def draw_text(screen, font, text, pos, color)` |
| `fingerprint_color` | function | `app/renderer.py:45` | `def fingerprint_color(fp)` |
| `grid_surface` | function | `app/renderer.py:66` | `def grid_surface(grid, prev)` |
| `layout` | function | `app/renderer.py:27` | `def layout(n)` |
| `score_color` | function | `app/renderer.py:34` | `def score_color(score)` |
| `main` | function | `discover.py:10` | `def main()` |
| `batch_random` | function | `srcad/conway.py:37` | `def batch_random(n, height, width, density, rng)` |
| `evolve` | function | `srcad/conway.py:25` | `def evolve(grid, generations, wrap)` |
| `extract` | function | `srcad/conway.py:56` | `def extract(grid, x, y, h, w)` |
| `random_seed` | function | `srcad/conway.py:32` | `def random_seed(height, width, density, rng)` |
| `stamp` | function | `srcad/conway.py:42` | `def stamp(grid, pattern, x, y)` |
| `step` | function | `srcad/conway.py:8` | `def step(grid, wrap)` |
| `DiscoveryEngine` | class | `srcad/discovery.py:60` | `class DiscoveryEngine` |
| `EpisodicArchive` | class | `srcad/discovery.py:13` | `class EpisodicArchive` |
| `__init__` | method | `srcad/discovery.py:14` | `def __init__(self, alive_bins, entropy_bins, coherence_bins)` |
| `__init__` | method | `srcad/discovery.py:61` | `def __init__(self, universes, height, width, horizon, density, elite_frac, mutation_rate, immigrant_rate...` |
| `__len__` | method | `srcad/discovery.py:56` | `def __len__(self)` |
| `_breed` | method | `srcad/discovery.py:171` | `def _breed(self, idx)` |
| `_complete` | method | `srcad/discovery.py:136` | `def _complete(self, idx)` |
| `_elite_pool` | method | `srcad/discovery.py:161` | `def _elite_pool(self, k)` |
| `_fingerprints` | method | `srcad/discovery.py:108` | `def _fingerprints(seeds)` |
| `_mutate` | method | `srcad/discovery.py:200` | `def _mutate(self, i)` |
| `best` | method | `srcad/discovery.py:48` | `def best(self)` |
| `key` | method | `srcad/discovery.py:22` | `def key(self, alive, entropy, coherence)` |
| `offer` | method | `srcad/discovery.py:28` | `def offer(self, seed, score, meta)` |
| `resize` | method | `srcad/discovery.py:228` | `def resize(self, n)` |
| `sample` | method | `srcad/discovery.py:41` | `def sample(self, rng, n)` |
| `snapshot` | method | `srcad/discovery.py:265` | `def snapshot(self)` |
| `species_count` | method | `srcad/discovery.py:118` | `def species_count(self)` |
| `step` | method | `srcad/discovery.py:121` | `def step(self)` |
| `top` | method | `srcad/discovery.py:53` | `def top(self, k)` |
| `cell5` | function | `srcad/formal.py:20` | `def cell5(cells, r, c)` |
| `gate_nand` | function | `srcad/formal.py:6` | `def gate_nand(a, b)` |
| `gate_xor` | function | `srcad/formal.py:12` | `def gate_xor(a, b)` |
| `life_step2_5x5` | function | `srcad/formal.py:47` | `def life_step2_5x5(cells)` |
| `life_step_5x5` | function | `srcad/formal.py:37` | `def life_step_5x5(cells)` |
| `next_cell5` | function | `srcad/formal.py:26` | `def next_cell5(cells, r, c)` |
| `parity3` | function | `srcad/formal.py:16` | `def parity3(a, b, c)` |
| `FunctionalProbe` | class | `srcad/functional.py:10` | `class FunctionalProbe` |
| `__init__` | method | `srcad/functional.py:11` | `def __init__(self, specs, settle, settle_delta, margin, port_size, decoy_shift)` |
| `architecture` | method | `srcad/functional.py:29` | `def architecture(self, shape, settle, out_shift)` |
| `evaluate` | method | `srcad/functional.py:48` | `def evaluate(self, seed)` |
| `matches` | function | `srcad/functional.py:66` | `def matches(outs, fn)` |
| `_as_batch` | function | `srcad/metrics.py:8` | `def _as_batch(grid)` |
| `alive_fraction` | function | `srcad/metrics.py:13` | `def alive_fraction(grid)` |
| `block_entropy` | function | `srcad/metrics.py:23` | `def block_entropy(grid, block)` |
| `change_fraction` | function | `srcad/metrics.py:17` | `def change_fraction(a, b)` |
| `crystallization` | function | `srcad/metrics.py:48` | `def crystallization(alive, delta, entropy, coherence, alive_target, alive_width, entropy_target, entropy_width)` |
| `spatial_coherence` | function | `srcad/metrics.py:37` | `def spatial_coherence(grid)` |
| `summarize` | function | `srcad/metrics.py:74` | `def summarize(grid, prev, block)` |
| `BasicEventDetector` | class | `srcad/recorder.py:18` | `class BasicEventDetector` |
| `__call__` | method | `srcad/recorder.py:29` | `def __call__(self, gen, grid, prev, row)` |
| `__init__` | method | `srcad/recorder.py:19` | `def __init__(self, interval, history, quiet_delta)` |
| `record_candidate` | function | `srcad/recorder.py:69` | `def record_candidate(path, seed, generations, checkpoint_interval, discovery, architecture, validation...` |
| `ExecutionSession` | class | `srcad/replay.py:40` | `class ExecutionSession` |
| `Replayer` | class | `srcad/replay.py:14` | `class Replayer` |
| `__init__` | method | `srcad/replay.py:15` | `def __init__(self, rom)` |
| `__init__` | method | `srcad/replay.py:43` | `def __init__(self, replayer, architecture, base_gen)` |
| `grid_at` | method | `srcad/replay.py:20` | `def grid_at(self, gen)` |
| `invalidate` | method | `srcad/replay.py:35` | `def invalidate(self)` |
| `run` | method | `srcad/replay.py:56` | `def run(self, program)` |
| `save` | method | `srcad/replay.py:80` | `def save(self, path)` |
| `ROM` | class | `srcad/rom.py:141` | `class ROM` |
| `ROMWriter` | class | `srcad/rom.py:38` | `class ROMWriter` |
| `__init__` | method | `srcad/rom.py:39` | `def __init__(self, path, engine)` |
| `__init__` | method | `srcad/rom.py:142` | `def __init__(self, path, verify)` |
| `_json_bytes` | function | `srcad/rom.py:34` | `def _json_bytes(obj)` |
| `_optional_json` | method | `srcad/rom.py:164` | `def _optional_json(self, name)` |
| `_parse_metrics` | method | `srcad/rom.py:169` | `def _parse_metrics(self)` |
| `_sha` | function | `srcad/rom.py:19` | `def _sha(data)` |
| `add_checkpoint` | method | `srcad/rom.py:55` | `def add_checkpoint(self, gen, grid)` |
| `add_event` | method | `srcad/rom.py:71` | `def add_event(self, gen, kind)` |
| `add_metrics` | method | `srcad/rom.py:60` | `def add_metrics(self, gen, alive, delta, entropy, coherence, score)` |
| `checkpoint_gens` | method | `srcad/rom.py:199` | `def checkpoint_gens(self)` |
| `checkpoint_grid` | method | `srcad/rom.py:202` | `def checkpoint_grid(self, gen)` |
| `close` | method | `srcad/rom.py:83` | `def close(self)` |
| `has_checkpoint` | method | `srcad/rom.py:206` | `def has_checkpoint(self, gen)` |
| `height` | method | `srcad/rom.py:181` | `def height(self)` |
| `pack_grid` | function | `srcad/rom.py:23` | `def pack_grid(grid)` |
| `seed` | method | `srcad/rom.py:196` | `def seed(self)` |
| `set_architecture` | method | `srcad/rom.py:74` | `def set_architecture(self, architecture)` |
| `set_discovery` | method | `srcad/rom.py:80` | `def set_discovery(self, discovery)` |
| `set_seed` | method | `srcad/rom.py:52` | `def set_seed(self, grid)` |
| `set_validation` | method | `srcad/rom.py:77` | `def set_validation(self, validation)` |
| `unpack_grid` | function | `srcad/rom.py:28` | `def unpack_grid(data, shape)` |
| `verify_integrity` | method | `srcad/rom.py:188` | `def verify_integrity(self)` |
| `width` | method | `srcad/rom.py:177` | `def width(self)` |
| `wrap` | method | `srcad/rom.py:185` | `def wrap(self)` |
| `GridReplayer` | class | `srcad/verifier.py:24` | `class GridReplayer` |
| `__init__` | method | `srcad/verifier.py:25` | `def __init__(self, grid, wrap)` |
| `decode_region` | function | `srcad/verifier.py:34` | `def decode_region(grid, region, mode)` |
| `expected_output` | function | `srcad/verifier.py:99` | `def expected_output(program)` |
| `glider_architecture` | function | `srcad/verifier.py:133` | `def glider_architecture(origin, travel)` |
| `grid_at` | method | `srcad/verifier.py:30` | `def grid_at(self, gen)` |
| `inject_bits` | function | `srcad/verifier.py:49` | `def inject_bits(grid, port, bits, pattern, spacing)` |
| `run_program` | function | `srcad/verifier.py:64` | `def run_program(replayer, architecture, input_bits, settle, gen)` |
| `selftest` | function | `srcad/verifier.py:157` | `def selftest()` |
| `truth_table` | function | `srcad/verifier.py:109` | `def truth_table(fn, nbits)` |
| `verify_architecture` | function | `srcad/verifier.py:117` | `def verify_architecture(replayer, architecture, spec, nbits, settle)` |
| `test_batch_matches_single` | function | `tests/test_conway.py:29` | `def test_batch_matches_single()` |
| `test_blinker_period_two` | function | `tests/test_conway.py:11` | `def test_blinker_period_two()` |
| `test_block_still_life` | function | `tests/test_conway.py:6` | `def test_block_still_life()` |
| `test_glider_translates` | function | `tests/test_conway.py:19` | `def test_glider_translates()` |
| `test_wrap_boundary_shape` | function | `tests/test_conway.py:37` | `def test_wrap_boundary_shape()` |
| `test_engine_runs_and_archives` | function | `tests/test_discovery.py:4` | `def test_engine_runs_and_archives()` |
| `test_resize_keeps_consistency` | function | `tests/test_discovery.py:15` | `def test_resize_keeps_consistency()` |
| `_flat` | function | `tests/test_formal.py:7` | `def _flat(grid)` |
| `test_parity3_matches_definition` | function | `tests/test_formal.py:27` | `def test_parity3_matches_definition()` |
| `test_unrolled_life_matches_numpy_on_random_5x5` | function | `tests/test_formal.py:11` | `def test_unrolled_life_matches_numpy_on_random_5x5()` |
| `test_unrolled_life_two_steps_matches_numpy` | function | `tests/test_formal.py:19` | `def test_unrolled_life_two_steps_matches_numpy()` |
| `test_badges` | function | `tests/test_found.py:31` | `def test_badges()` |
| `test_found_rom_roundtrip` | function | `tests/test_found.py:11` | `def test_found_rom_roundtrip(tmp_path)` |
| `test_architecture_ports_inside_grid` | function | `tests/test_functional.py:6` | `def test_architecture_ports_inside_grid()` |
| `test_empty_seed_finds_nothing` | function | `tests/test_functional.py:17` | `def test_empty_seed_finds_nothing()` |
| `_flat` | function | `tests/test_laws.py:15` | `def _flat(grid)` |
| `_literal` | function | `tests/test_laws.py:19` | `def _literal(cells)` |
| `test_blinker_period_two` | function | `tests/test_laws.py:48` | `def test_blinker_period_two()` |
| `test_block_is_still_life` | function | `tests/test_laws.py:43` | `def test_block_is_still_life()` |
| `test_empty_stays_empty` | function | `tests/test_laws.py:38` | `def test_empty_stays_empty()` |
| `test_nand_10` | function | `tests/test_laws.py:58` | `def test_nand_10()` |
| `test_nand_11` | function | `tests/test_laws.py:53` | `def test_nand_11()` |
| `test_parity3_odd_count` | function | `tests/test_laws.py:68` | `def test_parity3_odd_count()` |
| `test_xor_11` | function | `tests/test_laws.py:63` | `def test_xor_11()` |
| `test_rom_integrity_detects_corruption` | function | `tests/test_rom.py:53` | `def test_rom_integrity_detects_corruption(tmp_path)` |
| `test_rom_roundtrip_and_replay` | function | `tests/test_rom.py:8` | `def test_rom_roundtrip_and_replay(tmp_path)` |
| `test_decode_region_modes` | function | `tests/test_verifier.py:11` | `def test_decode_region_modes()` |
| `test_glider_wire_selftest` | function | `tests/test_verifier.py:6` | `def test_glider_wire_selftest()` |
| `test_specs_truth_tables` | function | `tests/test_verifier.py:20` | `def test_specs_truth_tables()` |
| `main` | function | `verify.py:13` | `def main()` |
