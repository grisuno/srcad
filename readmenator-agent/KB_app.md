# Subsystem: app

## app/__init__.py
- Layer: utility
- Language: py

## app/live.py
- Doc: Live multi-universe training view.
- Layer: utility
- Language: py
- Symbols:
  - `cycle_preset` (function, line 30) `def cycle_preset(n, direction)`
  - `_save_best` (function, line 42) `def _save_best(engine, out_dir, generations)`
  - `_save_finding` (function, line 72) `def _save_finding(seed, finding, probe, engine, out_dir)`
  - `run_live` (function, line 104) `def run_live(args)`
- Depends on: `app/renderer.py`, `srcad/discovery.py`, `srcad/functional.py`, `srcad/recorder.py`
- Imported by: `app/main.py`, `tests/test_found.py`

## app/main.py
- Layer: utility
- Language: py
- Symbols:
  - `main` (function, line 7) `def main(argv)`
- Depends on: `app/live.py`, `app/player.py`
- Imported by: `play.py`

## app/player.py
- Doc: Pygame ROM player: timeline, zoom, overlays, branching-free replay.
- Layer: utility
- Language: py
- Symbols:
  - `_port_color` (function, line 34) `def _port_color(name)`
  - `_validation_badge` (function, line 42) `def _validation_badge(validation)`
  - `run_player` (function, line 57) `def run_player(args)`
  - `fit_zoom` (function, line 94) `def fit_zoom()`
  - `center` (function, line 103) `def center()`
  - `gen_to_x` (function, line 112) `def gen_to_x(g)`
  - `x_to_gen` (function, line 117) `def x_to_gen(x)`
- Depends on: `app/renderer.py`, `srcad/replay.py`, `srcad/rom.py`
- Imported by: `app/main.py`, `tests/test_found.py`

## app/renderer.py
- Doc: Shared pygame rendering helpers.
- Layer: presentation
- Language: py
- Symbols:
  - `layout` (function, line 27) `def layout(n)`
  - `score_color` (function, line 34) `def score_color(score)`
  - `fingerprint_color` (function, line 45) `def fingerprint_color(fp)`
  - `_rgb` (function, line 54) `def _rgb(grid, prev)`
  - `grid_surface` (function, line 66) `def grid_surface(grid, prev)`
  - `UniverseView` (class, line 71) `class UniverseView`
  - `draw_text` (function, line 105) `def draw_text(screen, font, text, pos, color)`
  - `draw_panel` (function, line 111) `def draw_panel(screen, font, title, lines, origin)`
  - `compose` (method, line 72) `def compose(self, grids, prev)`
- Imported by: `app/live.py`, `app/player.py`
