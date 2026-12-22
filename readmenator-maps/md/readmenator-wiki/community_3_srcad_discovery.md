# srcad: discovery

*Community 3 | 3 files | cohesion 0.50*

## Definition

This community groups 3 file(s) rooted at `srcad` with dominant language py (cohesion 0.50). Central symbols: `DiscoveryEngine`, `EpisodicArchive`, `__init__`, `__len__`, `_breed`, `_complete`, `_elite_pool`, `_fingerprints`. Core file: `srcad/discovery.py` (19 symbols). Documented purpose: Evolutionary discovery engine with episodic (MAP-Elites style) memory..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `discover.py` | py | utility | 1 | no |
| `srcad/discovery.py` | py | utility | 19 | yes |
| `tests/test_discovery.py` | py | testing | 2 | no |

## Key Symbols

- `main` (function, `discover.py:10`) `def main()`
- `EpisodicArchive` (class, `srcad/discovery.py:13`) `class EpisodicArchive`
- `__init__` (method, `srcad/discovery.py:14`) `def __init__(self, alive_bins, entropy_bins, coherence_bins)`
- `key` (method, `srcad/discovery.py:22`) `def key(self, alive, entropy, coherence)`
- `offer` (method, `srcad/discovery.py:28`) `def offer(self, seed, score, meta)`
- `sample` (method, `srcad/discovery.py:41`) `def sample(self, rng, n)`
- `best` (method, `srcad/discovery.py:48`) `def best(self)`
- `top` (method, `srcad/discovery.py:53`) `def top(self, k)`
- `__len__` (method, `srcad/discovery.py:56`) `def __len__(self)`
- `DiscoveryEngine` (class, `srcad/discovery.py:60`) `class DiscoveryEngine`
- `__init__` (method, `srcad/discovery.py:61`) `def __init__(self, universes, height, width, horizon, density, elite_frac, mutat`
- `_fingerprints` (method, `srcad/discovery.py:108`) `def _fingerprints(seeds)`
- `species_count` (method, `srcad/discovery.py:118`) `def species_count(self)`
- `step` (method, `srcad/discovery.py:121`) `def step(self)`
- `_complete` (method, `srcad/discovery.py:136`) `def _complete(self, idx)`
- `_elite_pool` (method, `srcad/discovery.py:161`) `def _elite_pool(self, k)`
- `_breed` (method, `srcad/discovery.py:171`) `def _breed(self, idx)`
- `_mutate` (method, `srcad/discovery.py:200`) `def _mutate(self, i)`
- `resize` (method, `srcad/discovery.py:228`) `def resize(self, n)`
- `snapshot` (method, `srcad/discovery.py:265`) `def snapshot(self)`
- `test_engine_runs_and_archives` (function, `tests/test_discovery.py:4`) `def test_engine_runs_and_archives()`
- `test_resize_keeps_consistency` (function, `tests/test_discovery.py:15`) `def test_resize_keeps_consistency()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 2
- Cross-boundary resolved imports (EXTRACTED): 2

## Connections

- [EXTRACTED] depends_on community 0 <-> 3 (strength 0.9): Extracted import edge crosses communities: app/live.py imports srcad/discovery.py.
- [EXTRACTED] depends_on community 3 <-> 2 (strength 0.9): Extracted import edge crosses communities: discover.py imports srcad/recorder.py.
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 3 (srcad: discovery) and community 4 (orphans).
- [INFERRED] bridges community 3 <-> 1 (strength 0.4): Inferred cross-community bridge: tests/test_discovery.py reaches tests/test_laws.py in 8 hops.

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 2 file(s) lack file-level docs (e.g. `discover.py`)? What purpose do they serve?
- What would break if the most connected file in srcad: discovery changed?
- Should srcad: discovery be split, given cohesion 0.50?

## Sources

- `discover.py`
- `srcad/discovery.py`
- `tests/test_discovery.py`
