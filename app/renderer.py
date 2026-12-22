"""Shared pygame rendering helpers."""

from __future__ import annotations

import numpy as np
import pygame

ALIVE = np.array([96, 232, 180], dtype=np.uint8)
DEAD = np.array([10, 14, 20], dtype=np.uint8)
BIRTH = np.array([235, 245, 255], dtype=np.uint8)

BG = (8, 10, 14)
PANEL = (16, 20, 27)
FG = (210, 220, 230)
DIM = (120, 132, 148)
ACCENT = (250, 210, 90)
INPUT = (235, 110, 110)
OUTPUT = (110, 220, 140)
MEMORY = (110, 160, 240)
EVENT_COLORS = {
    "crystallized": OUTPUT,
    "periodic": MEMORY,
    "extinct": INPUT,
}


def layout(n: int):
    n = max(1, int(n))
    cols = int(np.ceil(np.sqrt(n)))
    rows = int(np.ceil(n / cols))
    return rows, cols


def score_color(score: float):
    s = float(np.clip(score, 0.0, 1.0))
    if s < 0.5:
        t = s / 0.5
        a, b = np.array([50, 90, 210]), np.array([70, 220, 150])
    else:
        t = (s - 0.5) / 0.5
        a, b = np.array([70, 220, 150]), np.array([250, 205, 80])
    return tuple(int(v) for v in (a * (1 - t) + b * t))


def fingerprint_color(fp):
    h = int(fp)
    return (
        70 + (h & 0x7F),
        70 + ((h >> 9) & 0x7F),
        70 + ((h >> 18) & 0x7F),
    )


def _rgb(grid, prev=None):
    g = np.asarray(grid, dtype=bool)
    img = np.empty(g.shape + (3,), dtype=np.uint8)
    img[...] = DEAD
    img[g] = ALIVE
    if prev is not None:
        p = np.asarray(prev, dtype=bool)
        if p.shape == g.shape:
            img[g & ~p] = BIRTH
    return img


def grid_surface(grid, prev=None):
    img = _rgb(grid, prev)
    return pygame.surfarray.make_surface(img.transpose(1, 0, 2))


class UniverseView:
    def compose(self, grids, prev=None):
        g = np.asarray(grids, dtype=bool)
        if g.ndim == 2:
            g = g[None]
        n, h, w = g.shape
        rows, cols = layout(n)
        padded = np.zeros((rows * cols, h, w), dtype=bool)
        padded[:n] = g
        mosaic = (
            padded.reshape(rows, cols, h, w)
            .transpose(0, 2, 1, 3)
            .reshape(rows * h, cols * w)
        )
        img = np.empty(mosaic.shape + (3,), dtype=np.uint8)
        img[...] = DEAD
        img[mosaic] = ALIVE
        if prev is not None:
            p = np.asarray(prev, dtype=bool)
            if p.ndim == 2:
                p = p[None]
            pp = np.zeros_like(padded)
            m = min(len(p), rows * cols)
            pp[:m] = p[:m]
            pm = (
                pp.reshape(rows, cols, h, w)
                .transpose(0, 2, 1, 3)
                .reshape(rows * h, cols * w)
            )
            img[mosaic & ~pm] = BIRTH
        surf = pygame.surfarray.make_surface(img.transpose(1, 0, 2))
        return surf, rows, cols


def draw_text(screen, font, text, pos, color=FG):
    surface = font.render(text, True, color)
    screen.blit(surface, pos)
    return surface.get_height()


def draw_panel(screen, font, title, lines, origin=(16, 16)):
    x, y = origin
    pad = 12
    rendered = [font.render(line, True, FG) for line in lines]
    width = max([font.size(title)[0]] + [r.get_width() for r in rendered]) + pad * 2
    height = 28 + sum(r.get_height() + 4 for r in rendered) + pad
    panel = pygame.Surface((width, height), pygame.SRCALPHA)
    panel.fill((*PANEL, 232))
    pygame.draw.rect(panel, (*DIM, 90), panel.get_rect(), 1, border_radius=6)
    screen.blit(panel, (x, y))
    draw_text(screen, font, title, (x + pad, y + 8), ACCENT)
    cy = y + 30
    for r in rendered:
        screen.blit(r, (x + pad, cy))
        cy += r.get_height() + 4
    return pygame.Rect(x, y, width, height)
