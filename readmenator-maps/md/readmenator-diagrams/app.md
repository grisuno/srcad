# app

app groups 8 files (py) around FunctionalProbe, __init__, architecture, evaluate, matches. Live multi-universe training view.

```mermaid
graph LR
    app["app"]
    root["root"]
    srcad["srcad"]
    tests["tests"]
    app -- "calls into" --> srcad
    root -- "calls into" --> app
    tests -- "calls into" --> app
    tests -- "calls into" --> srcad
```

## app (1.1)

app groups 4 files (py) around cycle_preset, _save_best, _save_finding, run_live, _port_color. Live multi-universe training view.

## root (1.2)

root groups 1 files (py).

## srcad (1.3)

srcad groups 1 files (py) around FunctionalProbe, __init__, architecture, evaluate, matches. Functional probing: does an emergent configuration implement a known gate?

## tests (1.4)

tests groups 2 files (py) around test_found_rom_roundtrip, test_badges, test_architecture_ports_inside_grid, test_empty_seed_finds_nothing.

**Files**:

- app/live.py
- app/main.py
- app/player.py
- app/renderer.py
- play.py
- srcad/functional.py
- tests/test_found.py
- tests/test_functional.py
