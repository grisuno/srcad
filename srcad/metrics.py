"""Crystallization metrics over Game of Life configurations."""

from __future__ import annotations

import numpy as np


def _as_batch(grid):
    g = np.asarray(grid, dtype=bool)
    return g[None] if g.ndim == 2 else g


def alive_fraction(grid):
    return _as_batch(grid).mean(axis=(1, 2))


def change_fraction(a, b):
    a = np.asarray(a, dtype=bool)
    b = np.asarray(b, dtype=bool)
    return np.mean(a != b, axis=(-2, -1)).astype(float)


def block_entropy(grid, block: int = 8):
    g = _as_batch(grid)
    n, h, w = g.shape
    hb, wb = h // block, w // block
    if hb == 0 or wb == 0:
        return np.zeros(n)
    trimmed = g[:, : hb * block, : wb * block]
    occ = trimmed.reshape(n, hb, block, wb, block).mean(axis=(2, 4))
    occ = np.clip(occ, 0.0, 1.0)
    with np.errstate(divide="ignore", invalid="ignore"):
        ent = -(occ * np.log2(occ) + (1 - occ) * np.log2(1 - occ))
    return np.nan_to_num(ent).mean(axis=(1, 2))


def spatial_coherence(grid):
    g = _as_batch(grid).astype(np.float32)
    neigh = (
        np.roll(g, 1, axis=1) + np.roll(g, -1, axis=1)
        + np.roll(g, 1, axis=2) + np.roll(g, -1, axis=2)
    ) / 4.0
    alive = g.sum(axis=(1, 2))
    joint = (g * neigh).sum(axis=(1, 2))
    return joint / np.maximum(alive, 1.0)


def crystallization(
    alive,
    delta,
    entropy,
    coherence,
    alive_target: float = 0.15,
    alive_width: float = 0.15,
    entropy_target: float = 0.35,
    entropy_width: float = 0.3,
):
    alive = np.asarray(alive, dtype=float)
    delta = np.asarray(delta, dtype=float)
    entropy = np.asarray(entropy, dtype=float)
    coherence = np.asarray(coherence, dtype=float)
    alive_term = np.exp(-((alive - alive_target) / alive_width) ** 2)
    stability_term = np.exp(-delta / 0.02)
    entropy_term = np.exp(-((entropy - entropy_target) / entropy_width) ** 2)
    coherence_term = np.clip(coherence, 0.0, 1.0)
    return (
        0.3 * alive_term
        + 0.3 * stability_term
        + 0.2 * entropy_term
        + 0.2 * coherence_term
    )


def summarize(grid, prev=None, block: int = 8):
    g = _as_batch(grid)
    alive = alive_fraction(g)
    entropy = block_entropy(g, block)
    coherence = spatial_coherence(g)
    delta = np.zeros(len(g)) if prev is None else change_fraction(prev, g)
    score = crystallization(alive, delta, entropy, coherence)
    return {
        "alive": alive,
        "delta": delta,
        "entropy": entropy,
        "coherence": coherence,
        "score": score,
    }
