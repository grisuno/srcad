# app

*Community 0 | 8 files | cohesion 0.67*

## Definition

This community groups 8 file(s) rooted at `app` with dominant language py (cohesion 0.67). Central symbols: `FunctionalProbe`, `UniverseView`, `__init__`, `_port_color`, `_rgb`, `_save_best`, `_save_finding`, `_validation_badge`. Core file: `app/renderer.py` (9 symbols). Documented purpose: Live multi-universe training view..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `app/live.py` | py | utility | 4 | yes |
| `app/main.py` | py | utility | 1 | no |
| `app/player.py` | py | utility | 7 | yes |
| `app/renderer.py` | py | presentation | 9 | yes |
| `play.py` | py | utility | 0 | no |
| `srcad/functional.py` | py | utility | 5 | yes |
| `tests/test_found.py` | py | testing | 2 | no |
| `tests/test_functional.py` | py | testing | 2 | no |

## Key Symbols

- `cycle_preset` (function, `app/live.py:30`) `def cycle_preset(n, direction)`
- `_save_best` (function, `app/live.py:42`) `def _save_best(engine, out_dir, generations)`
- `_save_finding` (function, `app/live.py:72`) `def _save_finding(seed, finding, probe, engine, out_dir)`
- `run_live` (function, `app/live.py:104`) `def run_live(args)`
- `main` (function, `app/main.py:7`) `def main(argv)`
- `_port_color` (function, `app/player.py:34`) `def _port_color(name)`
- `_validation_badge` (function, `app/player.py:42`) `def _validation_badge(validation)`
- `run_player` (function, `app/player.py:57`) `def run_player(args)`
- `fit_zoom` (function, `app/player.py:94`) `def fit_zoom()`
- `center` (function, `app/player.py:103`) `def center()`
- `gen_to_x` (function, `app/player.py:112`) `def gen_to_x(g)`
- `x_to_gen` (function, `app/player.py:117`) `def x_to_gen(x)`
- `layout` (function, `app/renderer.py:27`) `def layout(n)`
- `score_color` (function, `app/renderer.py:34`) `def score_color(score)`
- `fingerprint_color` (function, `app/renderer.py:45`) `def fingerprint_color(fp)`
- `_rgb` (function, `app/renderer.py:54`) `def _rgb(grid, prev)`
- `grid_surface` (function, `app/renderer.py:66`) `def grid_surface(grid, prev)`
- `UniverseView` (class, `app/renderer.py:71`) `class UniverseView`
- `compose` (method, `app/renderer.py:72`) `def compose(self, grids, prev)`
- `draw_text` (function, `app/renderer.py:105`) `def draw_text(screen, font, text, pos, color)`
- `draw_panel` (function, `app/renderer.py:111`) `def draw_panel(screen, font, title, lines, origin)`
- `FunctionalProbe` (class, `srcad/functional.py:10`) `class FunctionalProbe`
- `__init__` (method, `srcad/functional.py:11`) `def __init__(self, specs, settle, settle_delta, margin, port_size, decoy_shift)`
- `architecture` (method, `srcad/functional.py:29`) `def architecture(self, shape, settle, out_shift)`
- `evaluate` (method, `srcad/functional.py:48`) `def evaluate(self, seed)`
- `matches` (function, `srcad/functional.py:66`) `def matches(outs, fn)`
- `test_found_rom_roundtrip` (function, `tests/test_found.py:11`) `def test_found_rom_roundtrip(tmp_path)`
- `test_badges` (function, `tests/test_found.py:31`) `def test_badges()`
- `test_architecture_ports_inside_grid` (function, `tests/test_functional.py:6`) `def test_architecture_ports_inside_grid()`
- `test_empty_seed_finds_nothing` (function, `tests/test_functional.py:17`) `def test_empty_seed_finds_nothing()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 10
- Cross-boundary resolved imports (EXTRACTED): 5

## Connections

- [EXTRACTED] depends_on community 0 <-> 3 (strength 0.9): Extracted import edge crosses communities: app/live.py imports srcad/discovery.py.
- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: app/live.py imports srcad/recorder.py.
- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 0 (app) and community 4 (orphans).
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: play.py reaches tests/test_laws.py in 8 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: tests/test_functional.py reaches tests/test_laws.py in 8 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: app/main.py reaches tests/test_laws.py in 7 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: app/renderer.py reaches tests/test_laws.py in 7 hops.

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 4 file(s) lack file-level docs (e.g. `app/main.py`)? What purpose do they serve?
- What would break if the most connected file in app changed?
- Should app be split, given cohesion 0.67?

## Sources

- `app/live.py`
- `app/main.py`
- `app/player.py`
- `app/renderer.py`
- `play.py`
- `srcad/functional.py`
- `tests/test_found.py`
- `tests/test_functional.py`
