# Gotchas

## God Nodes (high connectivity)

These files have the most connections. Changes here have high blast radius.

- `srcad/rom.py` (score: 14.60, imported by 6 files)
- `app/live.py` (score: 12.40, imported by 2 files)
- `app/player.py` (score: 10.70, imported by 2 files)
- `srcad/__init__.py` (score: 10.00, imported by 5 files)
- `srcad/replay.py` (score: 8.80, imported by 3 files)
- `srcad/recorder.py` (score: 8.40, imported by 3 files)
- `verify.py` (score: 8.10)
- `srcad/discovery.py` (score: 7.90, imported by 3 files)
- `srcad/functional.py` (score: 6.50, imported by 3 files)

## Blast Radius (change impact)

Editing these files can break the listed number of dependents. Run their tests after any change.

- `srcad/rom.py` -- 6 direct, 10 total dependents
- `srcad/discovery.py` -- 3 direct, 6 total dependents
- `srcad/recorder.py` -- 3 direct, 6 total dependents
- `srcad/replay.py` -- 3 direct, 6 total dependents
- `app/renderer.py` -- 2 direct, 5 total dependents
- `srcad/__init__.py` -- 5 direct, 5 total dependents
- `srcad/functional.py` -- 3 direct, 5 total dependents
- `app/live.py` -- 2 direct, 3 total dependents
- `app/player.py` -- 2 direct, 3 total dependents
- `srcad/formal.py` -- 2 direct, 2 total dependents

## Hotspots (complexity + centrality)

- `srcad/rom.py` -- complexity: 1.0, centrality: 1.0, combined: 1.0
- `app/live.py` -- complexity: 0.2, centrality: 1.0, combined: 0.7
- `app/player.py` -- complexity: 0.3, centrality: 0.9, combined: 0.6
- `srcad/discovery.py` -- complexity: 0.7, centrality: 0.5, combined: 0.6
- `verify.py` -- complexity: 0.0, centrality: 0.8, combined: 0.5
- `srcad/replay.py` -- complexity: 0.3, centrality: 0.6, combined: 0.5
- `srcad/recorder.py` -- complexity: 0.2, centrality: 0.6, combined: 0.4
- `app/renderer.py` -- complexity: 0.3, centrality: 0.3, combined: 0.3
- `discover.py` -- complexity: 0.0, centrality: 0.5, combined: 0.3
- `srcad/verifier.py` -- complexity: 0.4, centrality: 0.2, combined: 0.3
