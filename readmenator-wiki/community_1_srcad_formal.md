# srcad: formal

*Community 1 | 6 files | cohesion 0.71*

## Definition

This community groups 6 file(s) rooted at `tests` with dominant language py (cohesion 0.71). Central symbols: `_flat`, `_literal`, `cell5`, `gate_nand`, `gate_xor`, `life_step2_5x5`, `life_step_5x5`, `next_cell5`. Core file: `tests/test_laws.py` (9 symbols). Documented purpose: SRCAD: Self-Referential Cellular Architecture Discovery..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `srcad/__init__.py` | py | utility | 0 | yes |
| `srcad/formal.py` | py | utility | 7 | yes |
| `tests/test_conway.py` | py | testing | 5 | no |
| `tests/test_formal.py` | py | testing | 4 | no |
| `tests/test_laws.py` | py | testing | 9 | no |
| `tests/test_verifier.py` | py | testing | 3 | no |

## Key Symbols

- `gate_nand` (function, `srcad/formal.py:6`) `def gate_nand(a, b)`
- `gate_xor` (function, `srcad/formal.py:12`) `def gate_xor(a, b)`
- `parity3` (function, `srcad/formal.py:16`) `def parity3(a, b, c)`
- `cell5` (function, `srcad/formal.py:20`) `def cell5(cells, r, c)`
- `next_cell5` (function, `srcad/formal.py:26`) `def next_cell5(cells, r, c)`
- `life_step_5x5` (function, `srcad/formal.py:37`) `def life_step_5x5(cells)`
- `life_step2_5x5` (function, `srcad/formal.py:47`) `def life_step2_5x5(cells)`
- `test_block_still_life` (function, `tests/test_conway.py:6`) `def test_block_still_life()`
- `test_blinker_period_two` (function, `tests/test_conway.py:11`) `def test_blinker_period_two()`
- `test_glider_translates` (function, `tests/test_conway.py:19`) `def test_glider_translates()`
- `test_batch_matches_single` (function, `tests/test_conway.py:29`) `def test_batch_matches_single()`
- `test_wrap_boundary_shape` (function, `tests/test_conway.py:37`) `def test_wrap_boundary_shape()`
- `_flat` (function, `tests/test_formal.py:7`) `def _flat(grid)`
- `test_unrolled_life_matches_numpy_on_random_5x5` (function, `tests/test_formal.py:11`) `def test_unrolled_life_matches_numpy_on_random_5x5()`
- `test_unrolled_life_two_steps_matches_numpy` (function, `tests/test_formal.py:19`) `def test_unrolled_life_two_steps_matches_numpy()`
- `test_parity3_matches_definition` (function, `tests/test_formal.py:27`) `def test_parity3_matches_definition()`
- `_flat` (function, `tests/test_laws.py:15`) `def _flat(grid)`
- `_literal` (function, `tests/test_laws.py:19`) `def _literal(cells)`
- `test_empty_stays_empty` (function, `tests/test_laws.py:38`) `def test_empty_stays_empty()`
- `test_block_is_still_life` (function, `tests/test_laws.py:43`) `def test_block_is_still_life()`
- `test_blinker_period_two` (function, `tests/test_laws.py:48`) `def test_blinker_period_two()`
- `test_nand_11` (function, `tests/test_laws.py:53`) `def test_nand_11()`
- `test_nand_10` (function, `tests/test_laws.py:58`) `def test_nand_10()`
- `test_xor_11` (function, `tests/test_laws.py:63`) `def test_xor_11()`
- `test_parity3_odd_count` (function, `tests/test_laws.py:68`) `def test_parity3_odd_count()`
- `test_glider_wire_selftest` (function, `tests/test_verifier.py:6`) `def test_glider_wire_selftest()`
- `test_decode_region_modes` (function, `tests/test_verifier.py:11`) `def test_decode_region_modes()`
- `test_specs_truth_tables` (function, `tests/test_verifier.py:20`) `def test_specs_truth_tables()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 5
- Cross-boundary resolved imports (EXTRACTED): 2

## Connections

- [EXTRACTED] depends_on community 2 <-> 1 (strength 0.9): Extracted import edge crosses communities: tests/test_rom.py imports srcad/__init__.py.
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (language py) with no import path between community 1 (srcad: formal) and community 4 (orphans).
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: play.py reaches tests/test_laws.py in 8 hops.
- [INFERRED] bridges community 3 <-> 1 (strength 0.4): Inferred cross-community bridge: tests/test_discovery.py reaches tests/test_laws.py in 8 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: tests/test_functional.py reaches tests/test_laws.py in 8 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: app/main.py reaches tests/test_laws.py in 7 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: app/renderer.py reaches tests/test_laws.py in 7 hops.

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 4 file(s) lack file-level docs (e.g. `tests/test_conway.py`)? What purpose do they serve?
- What would break if the most connected file in srcad: formal changed?
- Should srcad: formal be split, given cohesion 0.71?

## Sources

- `srcad/__init__.py`
- `srcad/formal.py`
- `tests/test_conway.py`
- `tests/test_formal.py`
- `tests/test_laws.py`
- `tests/test_verifier.py`
