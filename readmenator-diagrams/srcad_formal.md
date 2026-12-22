# srcad: formal

srcad: formal groups 6 files (py) around gate_nand, gate_xor, parity3, cell5, next_cell5. SRCAD: Self-Referential Cellular Architecture Discovery.

```mermaid
graph LR
    srcad["srcad"]
    tests["tests"]
    tests -- "depends on" --> srcad
```

## srcad (2.1)

srcad groups 2 files (py) around gate_nand, gate_xor, parity3, cell5, next_cell5. SRCAD: Self-Referential Cellular Architecture Discovery.

## tests (2.2)

tests groups 4 files (py) around test_block_still_life, test_blinker_period_two, test_glider_translates, test_batch_matches_single, test_wrap_boundary_shape.

**Files**:

- srcad/__init__.py
- srcad/formal.py
- tests/test_conway.py
- tests/test_formal.py
- tests/test_laws.py
- tests/test_verifier.py
