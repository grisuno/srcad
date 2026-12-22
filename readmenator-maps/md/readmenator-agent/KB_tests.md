# Subsystem: tests

## tests/test_conway.py
- Layer: testing
- Language: py
- Symbols:
  - `test_block_still_life` (function, line 6) `def test_block_still_life()`
  - `test_blinker_period_two` (function, line 11) `def test_blinker_period_two()`
  - `test_glider_translates` (function, line 19) `def test_glider_translates()`
  - `test_batch_matches_single` (function, line 29) `def test_batch_matches_single()`
  - `test_wrap_boundary_shape` (function, line 37) `def test_wrap_boundary_shape()`
- Depends on: `srcad/__init__.py`

## tests/test_discovery.py
- Layer: testing
- Language: py
- Symbols:
  - `test_engine_runs_and_archives` (function, line 4) `def test_engine_runs_and_archives()`
  - `test_resize_keeps_consistency` (function, line 15) `def test_resize_keeps_consistency()`
- Depends on: `srcad/discovery.py`

## tests/test_formal.py
- Layer: testing
- Language: py
- Symbols:
  - `_flat` (function, line 7) `def _flat(grid)`
  - `test_unrolled_life_matches_numpy_on_random_5x5` (function, line 11) `def test_unrolled_life_matches_numpy_on_random_5x5()`
  - `test_unrolled_life_two_steps_matches_numpy` (function, line 19) `def test_unrolled_life_two_steps_matches_numpy()`
  - `test_parity3_matches_definition` (function, line 27) `def test_parity3_matches_definition()`
- Depends on: `srcad/__init__.py`, `srcad/formal.py`

## tests/test_found.py
- Layer: testing
- Language: py
- Symbols:
  - `test_found_rom_roundtrip` (function, line 11) `def test_found_rom_roundtrip(tmp_path)`
  - `test_badges` (function, line 31) `def test_badges()`
- Depends on: `app/live.py`, `app/player.py`, `srcad/functional.py`, `srcad/rom.py`

## tests/test_functional.py
- Layer: testing
- Language: py
- Symbols:
  - `test_architecture_ports_inside_grid` (function, line 6) `def test_architecture_ports_inside_grid()`
  - `test_empty_seed_finds_nothing` (function, line 17) `def test_empty_seed_finds_nothing()`
- Depends on: `srcad/functional.py`

## tests/test_laws.py
- Layer: testing
- Language: py
- Symbols:
  - `_flat` (function, line 15) `def _flat(grid)`
  - `_literal` (function, line 19) `def _literal(cells)`
  - `test_empty_stays_empty` (function, line 38) `def test_empty_stays_empty()`
  - `test_block_is_still_life` (function, line 43) `def test_block_is_still_life()`
  - `test_blinker_period_two` (function, line 48) `def test_blinker_period_two()`
  - `test_nand_11` (function, line 53) `def test_nand_11()`
  - `test_nand_10` (function, line 58) `def test_nand_10()`
  - `test_xor_11` (function, line 63) `def test_xor_11()`
  - `test_parity3_odd_count` (function, line 68) `def test_parity3_odd_count()`
- Depends on: `srcad/formal.py`

## tests/test_rom.py
- Layer: testing
- Language: py
- Symbols:
  - `test_rom_roundtrip_and_replay` (function, line 8) `def test_rom_roundtrip_and_replay(tmp_path)`
  - `test_rom_integrity_detects_corruption` (function, line 53) `def test_rom_integrity_detects_corruption(tmp_path)`
- Depends on: `srcad/__init__.py`, `srcad/replay.py`, `srcad/rom.py`

## tests/test_verifier.py
- Layer: testing
- Language: py
- Symbols:
  - `test_glider_wire_selftest` (function, line 6) `def test_glider_wire_selftest()`
  - `test_decode_region_modes` (function, line 11) `def test_decode_region_modes()`
  - `test_specs_truth_tables` (function, line 20) `def test_specs_truth_tables()`
- Depends on: `srcad/__init__.py`
