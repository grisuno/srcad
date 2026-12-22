"""Pure-Python reference semantics, translatable to Lean by TestMe."""

from __future__ import annotations


def gate_nand(a: int, b: int) -> int:
    if a == 1 and b == 1:
        return 0
    return 1


def gate_xor(a: int, b: int) -> int:
    return (a + b) % 2


def parity3(a: int, b: int, c: int) -> int:
    return (a + b + c) % 2


def cell5(cells: list[int], r: int, c: int) -> int:
    if r >= 0 and r < 5 and c >= 0 and c < 5:
        return cells[r * 5 + c]
    return 0


def next_cell5(cells: list[int], r: int, c: int) -> int:
    n = (
        cell5(cells, r - 1, c - 1) + cell5(cells, r - 1, c) + cell5(cells, r - 1, c + 1)
        + cell5(cells, r, c - 1) + cell5(cells, r, c + 1)
        + cell5(cells, r + 1, c - 1) + cell5(cells, r + 1, c) + cell5(cells, r + 1, c + 1)
    )
    if n == 3 or (cells[r * 5 + c] == 1 and n == 2):
        return 1
    return 0


def life_step_5x5(cells: list[int]) -> list[int]:
    return [
        next_cell5(cells, 0, 0), next_cell5(cells, 0, 1), next_cell5(cells, 0, 2), next_cell5(cells, 0, 3), next_cell5(cells, 0, 4),
        next_cell5(cells, 1, 0), next_cell5(cells, 1, 1), next_cell5(cells, 1, 2), next_cell5(cells, 1, 3), next_cell5(cells, 1, 4),
        next_cell5(cells, 2, 0), next_cell5(cells, 2, 1), next_cell5(cells, 2, 2), next_cell5(cells, 2, 3), next_cell5(cells, 2, 4),
        next_cell5(cells, 3, 0), next_cell5(cells, 3, 1), next_cell5(cells, 3, 2), next_cell5(cells, 3, 3), next_cell5(cells, 3, 4),
        next_cell5(cells, 4, 0), next_cell5(cells, 4, 1), next_cell5(cells, 4, 2), next_cell5(cells, 4, 3), next_cell5(cells, 4, 4),
    ]


def life_step2_5x5(cells: list[int]) -> list[int]:
    return life_step_5x5(life_step_5x5(cells))
