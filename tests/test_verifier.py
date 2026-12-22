import numpy as np

from srcad import verifier


def test_glider_wire_selftest():
    runs = verifier.selftest()
    assert all(r["pass"] for r in runs), runs


def test_decode_region_modes():
    g = np.zeros((10, 10), dtype=bool)
    g[2, 2] = True
    assert verifier.decode_region(g, [0, 0, 5, 5], "parity") == 1
    assert verifier.decode_region(g, [0, 0, 5, 5], "any") == 1
    assert verifier.decode_region(g, [0, 0, 5, 5], "count") == 1
    assert verifier.decode_region(g, [6, 6, 2, 2], "any") == 0


def test_specs_truth_tables():
    assert verifier.SPECS["nand"]([1, 1]) == 0
    assert verifier.SPECS["nand"]([1, 0]) == 1
    assert verifier.SPECS["xor"]([1, 1]) == 0
    assert verifier.SPECS["xor"]([1, 0]) == 1
