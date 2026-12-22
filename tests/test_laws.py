import pytest

testme = pytest.importorskip("testme")
law = testme.law

from srcad.formal import (
    gate_nand,
    gate_xor,
    life_step2_5x5,
    life_step_5x5,
    parity3,
)


def _flat(grid):
    return [int(v) for row in grid for v in row]


def _literal(cells):
    return "[" + ", ".join(str(v) for v in cells) + "]"


EMPTY5 = _literal([0] * 25)

_BLOCK = [[0] * 5 for _ in range(5)]
for _r in (1, 2):
    for _c in (1, 2):
        _BLOCK[_r][_c] = 1
BLOCK5 = _literal(_flat(_BLOCK))

_BLINKER = [[0] * 5 for _ in range(5)]
for _c in (1, 2, 3):
    _BLINKER[2][_c] = 1
BLINKER5 = _literal(_flat(_BLINKER))


@law(requires="True", ensures=f"life_step_5x5({EMPTY5}) == {EMPTY5}", proof="rfl")
def test_empty_stays_empty() -> None:
    pass


@law(requires="True", ensures=f"life_step_5x5({BLOCK5}) == {BLOCK5}", proof="rfl")
def test_block_is_still_life() -> None:
    pass


@law(requires="True", ensures=f"life_step2_5x5({BLINKER5}) == {BLINKER5}", proof="rfl")
def test_blinker_period_two() -> None:
    pass


@law(requires="True", ensures="gate_nand(1, 1) == 0", proof="rfl")
def test_nand_11() -> None:
    pass


@law(requires="True", ensures="gate_nand(1, 0) == 1", proof="rfl")
def test_nand_10() -> None:
    pass


@law(requires="True", ensures="gate_xor(1, 1) == 0", proof="rfl")
def test_xor_11() -> None:
    pass


@law(requires="True", ensures="parity3(1, 0, 1) == 0", proof="rfl")
def test_parity3_odd_count() -> None:
    pass
