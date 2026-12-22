import numpy as np

from srcad import conway
from srcad.formal import life_step2_5x5, life_step_5x5, parity3


def _flat(grid):
    return [int(v) for row in grid for v in row]


def test_unrolled_life_matches_numpy_on_random_5x5():
    rng = np.random.default_rng(42)
    for _ in range(25):
        grid = conway.random_seed(5, 5, 0.35, rng)
        expected = conway.step(grid).reshape(-1).astype(int).tolist()
        assert life_step_5x5(_flat(grid)) == expected


def test_unrolled_life_two_steps_matches_numpy():
    rng = np.random.default_rng(7)
    for _ in range(10):
        grid = conway.random_seed(5, 5, 0.3, rng)
        expected = conway.evolve(grid, 2).reshape(-1).astype(int).tolist()
        assert life_step2_5x5(_flat(grid)) == expected


def test_parity3_matches_definition():
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                assert parity3(a, b, c) == (a + b + c) % 2
