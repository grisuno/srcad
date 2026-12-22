# orphans

*Community 4 | 5 files | cohesion 0.00*

## Definition

This community groups 5 file(s) rooted at `srcad` with dominant language py (cohesion 0.00). Central symbols: `GridReplayer`, `__init__`, `_as_batch`, `alive_fraction`, `batch_random`, `block_entropy`, `change_fraction`, `crystallization`. Core file: `srcad/verifier.py` (11 symbols). Documented purpose: Batched Conway's Game of Life engine (B3/S23) on numpy arrays..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `app/__init__.py` | py | utility | 0 | no |
| `install.sh` | sh | utility | 0 | no |
| `srcad/conway.py` | py | utility | 6 | yes |
| `srcad/metrics.py` | py | utility | 7 | yes |
| `srcad/verifier.py` | py | utility | 11 | yes |

## Key Symbols

- `step` (function, `srcad/conway.py:8`) `def step(grid, wrap)` - Advance one generation. Accepts (H, W) or (N, H, W) boolean arrays.
- `evolve` (function, `srcad/conway.py:25`) `def evolve(grid, generations, wrap)`
- `random_seed` (function, `srcad/conway.py:32`) `def random_seed(height, width, density, rng)`
- `batch_random` (function, `srcad/conway.py:37`) `def batch_random(n, height, width, density, rng)`
- `stamp` (function, `srcad/conway.py:42`) `def stamp(grid, pattern, x, y)` - OR a 2D pattern into a grid at (x, y), clipped to bounds. Works batched.
- `extract` (function, `srcad/conway.py:56`) `def extract(grid, x, y, h, w)`
- `_as_batch` (function, `srcad/metrics.py:8`) `def _as_batch(grid)`
- `alive_fraction` (function, `srcad/metrics.py:13`) `def alive_fraction(grid)`
- `change_fraction` (function, `srcad/metrics.py:17`) `def change_fraction(a, b)`
- `block_entropy` (function, `srcad/metrics.py:23`) `def block_entropy(grid, block)`
- `spatial_coherence` (function, `srcad/metrics.py:37`) `def spatial_coherence(grid)`
- `crystallization` (function, `srcad/metrics.py:48`) `def crystallization(alive, delta, entropy, coherence, alive_target, alive_width,`
- `summarize` (function, `srcad/metrics.py:74`) `def summarize(grid, prev, block)`
- `GridReplayer` (class, `srcad/verifier.py:24`) `class GridReplayer`
- `__init__` (method, `srcad/verifier.py:25`) `def __init__(self, grid, wrap)`
- `grid_at` (method, `srcad/verifier.py:30`) `def grid_at(self, gen)`
- `decode_region` (function, `srcad/verifier.py:34`) `def decode_region(grid, region, mode)`
- `inject_bits` (function, `srcad/verifier.py:49`) `def inject_bits(grid, port, bits, pattern, spacing)`
- `run_program` (function, `srcad/verifier.py:64`) `def run_program(replayer, architecture, input_bits, settle, gen)`
- `expected_output` (function, `srcad/verifier.py:99`) `def expected_output(program)`
- `truth_table` (function, `srcad/verifier.py:109`) `def truth_table(fn, nbits)`
- `verify_architecture` (function, `srcad/verifier.py:117`) `def verify_architecture(replayer, architecture, spec, nbits, settle)`
- `glider_architecture` (function, `srcad/verifier.py:133`) `def glider_architecture(origin, travel)`
- `selftest` (function, `srcad/verifier.py:157`) `def selftest()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 0
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 0 (app) and community 4 (orphans).
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (language py) with no import path between community 1 (srcad: formal) and community 4 (orphans).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 2 (srcad: rom) and community 4 (orphans).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 3 (srcad: discovery) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 2 file(s) lack file-level docs (e.g. `app/__init__.py`)? What purpose do they serve?
- What would break if the most connected file in orphans changed?
- Should orphans be split, given cohesion 0.00?

## Sources

- `app/__init__.py`
- `install.sh`
- `srcad/conway.py`
- `srcad/metrics.py`
- `srcad/verifier.py`
