# srcad: rom

*Community 2 | 5 files | cohesion 0.50*

## Definition

This community groups 5 file(s) rooted at `srcad` with dominant language py (cohesion 0.50). Central symbols: `BasicEventDetector`, `ExecutionSession`, `ROM`, `ROMWriter`, `Replayer`, `__call__`, `__init__`, `_json_bytes`. Core file: `srcad/rom.py` (26 symbols). Documented purpose: Records a candidate evolution into an SRR ROM..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `srcad/recorder.py` | py | utility | 4 | yes |
| `srcad/replay.py` | py | utility | 8 | yes |
| `srcad/rom.py` | py | utility | 26 | yes |
| `tests/test_rom.py` | py | testing | 2 | no |
| `verify.py` | py | utility | 1 | no |

## Key Symbols

- `BasicEventDetector` (class, `srcad/recorder.py:18`) `class BasicEventDetector`
- `__init__` (method, `srcad/recorder.py:19`) `def __init__(self, interval, history, quiet_delta)`
- `__call__` (method, `srcad/recorder.py:29`) `def __call__(self, gen, grid, prev, row)`
- `record_candidate` (function, `srcad/recorder.py:69`) `def record_candidate(path, seed, generations, checkpoint_interval, discovery, ar`
- `Replayer` (class, `srcad/replay.py:14`) `class Replayer`
- `__init__` (method, `srcad/replay.py:15`) `def __init__(self, rom)`
- `grid_at` (method, `srcad/replay.py:20`) `def grid_at(self, gen)`
- `invalidate` (method, `srcad/replay.py:35`) `def invalidate(self)`
- `ExecutionSession` (class, `srcad/replay.py:40`) `class ExecutionSession` - A branch off a ROM: inject a program and run it without touching evidence.
- `__init__` (method, `srcad/replay.py:43`) `def __init__(self, replayer, architecture, base_gen)`
- `run` (method, `srcad/replay.py:56`) `def run(self, program)`
- `save` (method, `srcad/replay.py:80`) `def save(self, path)`
- `_sha` (function, `srcad/rom.py:19`) `def _sha(data)`
- `pack_grid` (function, `srcad/rom.py:23`) `def pack_grid(grid)`
- `unpack_grid` (function, `srcad/rom.py:28`) `def unpack_grid(data, shape)`
- `_json_bytes` (function, `srcad/rom.py:34`) `def _json_bytes(obj)`
- `ROMWriter` (class, `srcad/rom.py:38`) `class ROMWriter`
- `__init__` (method, `srcad/rom.py:39`) `def __init__(self, path, engine)`
- `set_seed` (method, `srcad/rom.py:52`) `def set_seed(self, grid)`
- `add_checkpoint` (method, `srcad/rom.py:55`) `def add_checkpoint(self, gen, grid)`
- `add_metrics` (method, `srcad/rom.py:60`) `def add_metrics(self, gen, alive, delta, entropy, coherence, score)`
- `add_event` (method, `srcad/rom.py:71`) `def add_event(self, gen, kind)`
- `set_architecture` (method, `srcad/rom.py:74`) `def set_architecture(self, architecture)`
- `set_validation` (method, `srcad/rom.py:77`) `def set_validation(self, validation)`
- `set_discovery` (method, `srcad/rom.py:80`) `def set_discovery(self, discovery)`
- `close` (method, `srcad/rom.py:83`) `def close(self)`
- `ROM` (class, `srcad/rom.py:141`) `class ROM`
- `__init__` (method, `srcad/rom.py:142`) `def __init__(self, path, verify)`
- `_optional_json` (method, `srcad/rom.py:164`) `def _optional_json(self, name)`
- `_parse_metrics` (method, `srcad/rom.py:169`) `def _parse_metrics(self)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 7
- Cross-boundary resolved imports (EXTRACTED): 7

## Connections

- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: app/live.py imports srcad/recorder.py.
- [EXTRACTED] depends_on community 3 <-> 2 (strength 0.9): Extracted import edge crosses communities: discover.py imports srcad/recorder.py.
- [EXTRACTED] depends_on community 2 <-> 1 (strength 0.9): Extracted import edge crosses communities: tests/test_rom.py imports srcad/__init__.py.
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 2 (srcad: rom) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 2 file(s) lack file-level docs (e.g. `tests/test_rom.py`)? What purpose do they serve?
- What would break if the most connected file in srcad: rom changed?
- Should srcad: rom be split, given cohesion 0.50?

## Sources

- `srcad/recorder.py`
- `srcad/replay.py`
- `srcad/rom.py`
- `tests/test_rom.py`
- `verify.py`
