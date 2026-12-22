# Subsystem: srcad

## srcad/__init__.py
- Doc: SRCAD: Self-Referential Cellular Architecture Discovery.
- Layer: utility
- Language: py
- Imported by: `tests/test_conway.py`, `tests/test_formal.py`, `tests/test_rom.py`, `tests/test_verifier.py`, `verify.py`

## srcad/conway.py
- Doc: Batched Conway's Game of Life engine (B3/S23) on numpy arrays.
- Layer: utility
- Language: py
- Symbols:
  - `step` (function, line 8) `def step(grid, wrap)`
  - `evolve` (function, line 25) `def evolve(grid, generations, wrap)`
  - `random_seed` (function, line 32) `def random_seed(height, width, density, rng)`
  - `batch_random` (function, line 37) `def batch_random(n, height, width, density, rng)`
  - `stamp` (function, line 42) `def stamp(grid, pattern, x, y)`
  - `extract` (function, line 56) `def extract(grid, x, y, h, w)`

## srcad/discovery.py
- Doc: Evolutionary discovery engine with episodic (MAP-Elites style) memory.
- Layer: utility
- Language: py
- Symbols:
  - `EpisodicArchive` (class, line 13) `class EpisodicArchive`
  - `DiscoveryEngine` (class, line 60) `class DiscoveryEngine`
  - `__init__` (method, line 14) `def __init__(self, alive_bins, entropy_bins, coherence_bins)`
  - `key` (method, line 22) `def key(self, alive, entropy, coherence)`
  - `offer` (method, line 28) `def offer(self, seed, score, meta)`
  - `sample` (method, line 41) `def sample(self, rng, n)`
  - `best` (method, line 48) `def best(self)`
  - `top` (method, line 53) `def top(self, k)`
  - `__len__` (method, line 56) `def __len__(self)`
  - `__init__` (method, line 61) `def __init__(self, universes, height, width, horizon, density, elite_frac, mutation_rate, immigrant_rate...`
  - `_fingerprints` (method, line 108) `def _fingerprints(seeds)`
  - `species_count` (method, line 118) `def species_count(self)`
  - `step` (method, line 121) `def step(self)`
  - `_complete` (method, line 136) `def _complete(self, idx)`
  - `_elite_pool` (method, line 161) `def _elite_pool(self, k)`
  - `_breed` (method, line 171) `def _breed(self, idx)`
  - `_mutate` (method, line 200) `def _mutate(self, i)`
  - `resize` (method, line 228) `def resize(self, n)`
  - `snapshot` (method, line 265) `def snapshot(self)`
- Imported by: `app/live.py`, `discover.py`, `tests/test_discovery.py`

## srcad/formal.py
- Doc: Pure-Python reference semantics, translatable to Lean by TestMe.
- Layer: utility
- Language: py
- Symbols:
  - `gate_nand` (function, line 6) `def gate_nand(a, b)`
  - `gate_xor` (function, line 12) `def gate_xor(a, b)`
  - `parity3` (function, line 16) `def parity3(a, b, c)`
  - `cell5` (function, line 20) `def cell5(cells, r, c)`
  - `next_cell5` (function, line 26) `def next_cell5(cells, r, c)`
  - `life_step_5x5` (function, line 37) `def life_step_5x5(cells)`
  - `life_step2_5x5` (function, line 47) `def life_step2_5x5(cells)`
- Imported by: `tests/test_formal.py`, `tests/test_laws.py`

## srcad/functional.py
- Doc: Functional probing: does an emergent configuration implement a known gate?
- Layer: utility
- Language: py
- Symbols:
  - `FunctionalProbe` (class, line 10) `class FunctionalProbe`
  - `__init__` (method, line 11) `def __init__(self, specs, settle, settle_delta, margin, port_size, decoy_shift)`
  - `architecture` (method, line 29) `def architecture(self, shape, settle, out_shift)`
  - `evaluate` (method, line 48) `def evaluate(self, seed)`
  - `matches` (function, line 66) `def matches(outs, fn)`
- Imported by: `app/live.py`, `tests/test_found.py`, `tests/test_functional.py`

## srcad/metrics.py
- Doc: Crystallization metrics over Game of Life configurations.
- Layer: utility
- Language: py
- Symbols:
  - `_as_batch` (function, line 8) `def _as_batch(grid)`
  - `alive_fraction` (function, line 13) `def alive_fraction(grid)`
  - `change_fraction` (function, line 17) `def change_fraction(a, b)`
  - `block_entropy` (function, line 23) `def block_entropy(grid, block)`
  - `spatial_coherence` (function, line 37) `def spatial_coherence(grid)`
  - `crystallization` (function, line 48) `def crystallization(alive, delta, entropy, coherence, alive_target, alive_width, entropy_target, entropy_width)`
  - `summarize` (function, line 74) `def summarize(grid, prev, block)`

## srcad/recorder.py
- Doc: Records a candidate evolution into an SRR ROM.
- Layer: utility
- Language: py
- Symbols:
  - `BasicEventDetector` (class, line 18) `class BasicEventDetector`
  - `record_candidate` (function, line 69) `def record_candidate(path, seed, generations, checkpoint_interval, discovery, architecture, validation...`
  - `__init__` (method, line 19) `def __init__(self, interval, history, quiet_delta)`
  - `__call__` (method, line 29) `def __call__(self, gen, grid, prev, row)`
- Depends on: `srcad/rom.py`
- Imported by: `app/live.py`, `discover.py`, `verify.py`

## srcad/replay.py
- Doc: Deterministic replay with seeking, plus branching execution sessions.
- Layer: utility
- Language: py
- Symbols:
  - `Replayer` (class, line 14) `class Replayer`
  - `ExecutionSession` (class, line 40) `class ExecutionSession`
  - `__init__` (method, line 15) `def __init__(self, rom)`
  - `grid_at` (method, line 20) `def grid_at(self, gen)`
  - `invalidate` (method, line 35) `def invalidate(self)`
  - `__init__` (method, line 43) `def __init__(self, replayer, architecture, base_gen)`
  - `run` (method, line 56) `def run(self, program)`
  - `save` (method, line 80) `def save(self, path)`
- Depends on: `srcad/rom.py`
- Imported by: `app/player.py`, `tests/test_rom.py`, `verify.py`

## srcad/rom.py
- Doc: SRCAD Replay ROM (.srr): a zip container of scientific evidence.
- Layer: utility
- Language: py
- Symbols:
  - `_sha` (function, line 19) `def _sha(data)`
  - `pack_grid` (function, line 23) `def pack_grid(grid)`
  - `unpack_grid` (function, line 28) `def unpack_grid(data, shape)`
  - `_json_bytes` (function, line 34) `def _json_bytes(obj)`
  - `ROMWriter` (class, line 38) `class ROMWriter`
  - `ROM` (class, line 141) `class ROM`
  - `__init__` (method, line 39) `def __init__(self, path, engine)`
  - `set_seed` (method, line 52) `def set_seed(self, grid)`
  - `add_checkpoint` (method, line 55) `def add_checkpoint(self, gen, grid)`
  - `add_metrics` (method, line 60) `def add_metrics(self, gen, alive, delta, entropy, coherence, score)`
  - `add_event` (method, line 71) `def add_event(self, gen, kind)`
  - `set_architecture` (method, line 74) `def set_architecture(self, architecture)`
  - `set_validation` (method, line 77) `def set_validation(self, validation)`
  - `set_discovery` (method, line 80) `def set_discovery(self, discovery)`
  - `close` (method, line 83) `def close(self)`
  - `__init__` (method, line 142) `def __init__(self, path, verify)`
  - `_optional_json` (method, line 164) `def _optional_json(self, name)`
  - `_parse_metrics` (method, line 169) `def _parse_metrics(self)`
  - `width` (method, line 177) `def width(self)`
  - `height` (method, line 181) `def height(self)`
  - `wrap` (method, line 185) `def wrap(self)`
  - `verify_integrity` (method, line 188) `def verify_integrity(self)`
  - `seed` (method, line 196) `def seed(self)`
  - `checkpoint_gens` (method, line 199) `def checkpoint_gens(self)`
  - `checkpoint_grid` (method, line 202) `def checkpoint_grid(self, gen)`
  - `has_checkpoint` (method, line 206) `def has_checkpoint(self, gen)`
- Imported by: `app/player.py`, `srcad/recorder.py`, `srcad/replay.py`, `tests/test_found.py`, `tests/test_rom.py`, `verify.py`

## srcad/verifier.py
- Doc: External verification: the universe executes, an independent spec judges.
- Layer: utility
- Language: py
- Symbols:
  - `GridReplayer` (class, line 24) `class GridReplayer`
  - `decode_region` (function, line 34) `def decode_region(grid, region, mode)`
  - `inject_bits` (function, line 49) `def inject_bits(grid, port, bits, pattern, spacing)`
  - `run_program` (function, line 64) `def run_program(replayer, architecture, input_bits, settle, gen)`
  - `expected_output` (function, line 99) `def expected_output(program)`
  - `truth_table` (function, line 109) `def truth_table(fn, nbits)`
  - `verify_architecture` (function, line 117) `def verify_architecture(replayer, architecture, spec, nbits, settle)`
  - `glider_architecture` (function, line 133) `def glider_architecture(origin, travel)`
  - `selftest` (function, line 157) `def selftest()`
  - `__init__` (method, line 25) `def __init__(self, grid, wrap)`
  - `grid_at` (method, line 30) `def grid_at(self, gen)`
