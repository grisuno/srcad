import numpy as np

from srcad import conway


def test_block_still_life():
    g = conway.BLOCK.copy()
    assert np.array_equal(conway.step(g), g)


def test_blinker_period_two():
    g = np.zeros((5, 5), dtype=bool)
    g[2, 1:4] = True
    nxt = conway.step(g)
    assert not np.array_equal(nxt, g)
    assert np.array_equal(conway.step(nxt), g)


def test_glider_translates():
    g = np.zeros((12, 12), dtype=bool)
    g[2:5, 2:5] = conway.GLIDER
    out = conway.evolve(g, 4)
    assert out.sum() == 5
    r0, c0 = np.argwhere(g).min(axis=0)
    r1, c1 = np.argwhere(out).min(axis=0)
    assert (r1 - r0, c1 - c0) == (1, 1)


def test_batch_matches_single():
    rng = np.random.default_rng(0)
    batch = conway.batch_random(4, 16, 16, 0.3, rng)
    stepped = conway.step(batch)
    for i in range(4):
        assert np.array_equal(stepped[i], conway.step(batch[i]))


def test_wrap_boundary_shape():
    rng = np.random.default_rng(3)
    g = conway.random_seed(10, 14, 0.4, rng)
    out = conway.step(g, wrap=True)
    assert out.shape == g.shape
