"""Batched Conway's Game of Life engine (B3/S23) on numpy arrays."""

from __future__ import annotations

import numpy as np


def step(grid, wrap: bool = False):
    """Advance one generation. Accepts (H, W) or (N, H, W) boolean arrays."""
    g = np.asarray(grid, dtype=bool)
    single = g.ndim == 2
    if single:
        g = g[None]
    mode = "wrap" if wrap else "constant"
    p = np.pad(g.astype(np.uint8), ((0, 0), (1, 1), (1, 1)), mode=mode)
    n = (
        p[:, :-2, :-2] + p[:, :-2, 1:-1] + p[:, :-2, 2:]
        + p[:, 1:-1, :-2] + p[:, 1:-1, 2:]
        + p[:, 2:, :-2] + p[:, 2:, 1:-1] + p[:, 2:, 2:]
    )
    out = (n == 3) | (g & (n == 2))
    return out[0] if single else out


def evolve(grid, generations: int, wrap: bool = False):
    g = np.asarray(grid, dtype=bool)
    for _ in range(int(generations)):
        g = step(g, wrap=wrap)
    return g


def random_seed(height: int, width: int, density: float = 0.3, rng=None):
    rng = np.random.default_rng() if rng is None else rng
    return rng.random((height, width)) < density


def batch_random(n: int, height: int, width: int, density: float = 0.3, rng=None):
    rng = np.random.default_rng() if rng is None else rng
    return rng.random((n, height, width)) < density


def stamp(grid, pattern, x: int, y: int):
    """OR a 2D pattern into a grid at (x, y), clipped to bounds. Works batched."""
    g = np.asarray(grid, dtype=bool)
    p = np.asarray(pattern, dtype=bool)
    h, w = p.shape
    gh, gw = g.shape[-2:]
    x0, y0 = max(int(x), 0), max(int(y), 0)
    x1, y1 = min(int(x) + h, gh), min(int(y) + w, gw)
    if x1 <= x0 or y1 <= y0:
        return g
    g[..., x0:x1, y0:y1] |= p[x0 - x:x1 - x, y0 - y:y1 - y]
    return g


def extract(grid, x: int, y: int, h: int, w: int):
    g = np.asarray(grid, dtype=bool)
    return g[..., x:x + h, y:y + w].copy()


GLIDER = np.array([[0, 1, 0], [0, 0, 1], [1, 1, 1]], dtype=bool)
BLINKER = np.array([[1, 1, 1]], dtype=bool)
BLOCK = np.array([[1, 1], [1, 1]], dtype=bool)
