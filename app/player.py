"""Pygame ROM player: timeline, zoom, overlays, branching-free replay."""

from __future__ import annotations

import bisect
import time
from pathlib import Path

import pygame

from srcad.replay import Replayer
from srcad.rom import ROM

from .renderer import (
    ACCENT,
    BG,
    DIM,
    EVENT_COLORS,
    FG,
    INPUT,
    MEMORY,
    OUTPUT,
    draw_panel,
    draw_text,
    grid_surface,
)

SPEEDS = [0.25, 0.5, 1.0, 2.0, 10.0, 100.0]
BASE_RATE = 30.0
TOP_H = 58
TIMELINE_H = 46


def _port_color(name: str):
    if name.startswith("in"):
        return INPUT
    if name.startswith("out"):
        return OUTPUT
    return MEMORY


def _validation_badge(validation):
    if not validation:
        return None
    passed = validation.get("passed", validation.get("pass"))
    if not passed:
        return None
    if str(validation.get("level", "")).upper() == "CPU":
        model = validation.get("cpu")
        return f"FOUND · CPU {model}" if model else "FOUND · CPU"
    spec = validation.get("spec")
    if spec:
        return f"FOUND · {str(spec).upper()}"
    return "FOUND"


def run_player(args):
    pygame.init()
    screen = pygame.display.set_mode((args.width, args.height), pygame.RESIZABLE)
    rom = ROM(args.rom, verify=not args.no_verify)
    pygame.display.set_caption(f"SRCAD · {Path(args.rom).name}")
    font = pygame.font.Font(None, 24)
    tiny = pygame.font.Font(None, 18)
    clock = pygame.time.Clock()
    replayer = Replayer(rom)
    total = rom.total_generations
    metric_gens = sorted(rom.metrics_by_gen)
    event_gens = [int(e["gen"]) for e in rom.events]
    checkpoint_gens = rom.checkpoint_gens()

    gen = max(0, min(args.start, total))
    playing = False
    speed_idx = 2
    accum = 0.0
    show_overlay = True
    show_help = False
    notify = ""
    notify_until = 0
    frames = 0
    running = True
    drag = None
    scrub = False
    offset = [0.0, 0.0]
    zoom = 1.0
    fitted = False
    cache = {"gen": None, "zoom": None, "surf": None}

    while running:
        now = pygame.time.get_ticks()
        width, height = screen.get_size()
        viewport = pygame.Rect(0, TOP_H, width, max(40, height - TOP_H - TIMELINE_H))
        timeline = pygame.Rect(0, height - TIMELINE_H, width, TIMELINE_H)

        def fit_zoom():
            return max(
                0.25,
                min(
                    viewport.width / max(1, rom.width),
                    viewport.height / max(1, rom.height),
                ),
            )

        def center():
            offset[0] = (viewport.width - rom.width * zoom) / 2
            offset[1] = (viewport.height - rom.height * zoom) / 2

        if not fitted:
            zoom = fit_zoom()
            center()
            fitted = True

        def gen_to_x(g):
            margin = 18
            span = max(1, timeline.width - 2 * margin)
            return int(margin + (g / max(1, total)) * span)

        def x_to_gen(x):
            margin = 18
            span = max(1, timeline.width - 2 * margin)
            frac = (x - timeline.x - margin) / span
            return int(round(max(0.0, min(1.0, frac)) * total))

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False
            elif ev.type == pygame.VIDEORESIZE:
                screen = pygame.display.set_mode((ev.w, ev.h), pygame.RESIZABLE)
                fitted = False
            elif ev.type == pygame.KEYDOWN:
                key = ev.key
                mods = pygame.key.get_mods()
                step = 10 if mods & pygame.KMOD_SHIFT else 1
                if key in (pygame.K_ESCAPE, pygame.K_q):
                    running = False
                elif key == pygame.K_SPACE:
                    playing = not playing
                elif key == pygame.K_LEFT:
                    gen = max(0, gen - step)
                    playing = False
                elif key == pygame.K_RIGHT:
                    gen = min(total, gen + step)
                    playing = False
                elif key == pygame.K_HOME:
                    gen = 0
                elif key == pygame.K_END:
                    gen = total
                elif key == pygame.K_n:
                    gen = next((g for g in event_gens if g > gen), total)
                elif key == pygame.K_p:
                    gen = next((g for g in reversed(event_gens) if g < gen), 0)
                elif key == pygame.K_c:
                    gen = next((g for g in checkpoint_gens if g > gen), total)
                elif key in (pygame.K_COMMA, pygame.K_PERIOD):
                    d = 1 if key == pygame.K_PERIOD else -1
                    speed_idx = max(0, min(len(SPEEDS) - 1, speed_idx + d))
                elif key == pygame.K_o:
                    show_overlay = not show_overlay
                elif key == pygame.K_h:
                    show_help = not show_help
                elif key == pygame.K_f:
                    zoom = fit_zoom()
                    center()
                elif key == pygame.K_r:
                    zoom = fit_zoom()
                    center()
                    gen = 0
                elif key == pygame.K_s:
                    out = Path("experiments/screenshots")
                    out.mkdir(parents=True, exist_ok=True)
                    path = out / f"srcad_{time.strftime('%Y%m%d_%H%M%S')}.png"
                    pygame.image.save(screen, path)
                    notify = f"captura: {path}"
                    notify_until = now + 3500
            elif ev.type == pygame.MOUSEWHEEL:
                mouse = pygame.mouse.get_pos()
                if viewport.collidepoint(mouse):
                    wx = (mouse[0] - viewport.x - offset[0]) / zoom
                    wy = (mouse[1] - viewport.y - offset[1]) / zoom
                    zoom = max(0.25, min(zoom * (1.2 ** ev.y), 64.0))
                    offset[0] = mouse[0] - viewport.x - wx * zoom
                    offset[1] = mouse[1] - viewport.y - wy * zoom
            elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                if timeline.collidepoint(ev.pos):
                    scrub = True
                    gen = x_to_gen(ev.pos[0])
                    playing = False
                elif viewport.collidepoint(ev.pos):
                    drag = (ev.pos, list(offset))
            elif ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                drag = None
                scrub = False
            elif ev.type == pygame.MOUSEMOTION:
                if drag is not None:
                    start, base = drag
                    offset[0] = base[0] + (ev.pos[0] - start[0])
                    offset[1] = base[1] + (ev.pos[1] - start[1])
                elif scrub:
                    gen = x_to_gen(ev.pos[0])

        dt = clock.tick(60) / 1000.0
        if playing and total:
            accum += dt * BASE_RATE * SPEEDS[speed_idx]
            steps = int(accum)
            accum -= steps
            if steps:
                gen = min(total, gen + steps)
                if gen >= total:
                    playing = False

        screen.fill(BG)

        if cache["gen"] != gen or cache["zoom"] != zoom:
            grid = replayer.grid_at(gen)
            base = grid_surface(grid)
            target = (
                max(1, int(rom.width * zoom)),
                max(1, int(rom.height * zoom)),
            )
            cache["surf"] = pygame.transform.scale(base, target)
            cache["gen"] = gen
            cache["zoom"] = zoom

        old_clip = screen.get_clip()
        screen.set_clip(viewport)
        screen.blit(cache["surf"], (int(viewport.x + offset[0]), int(viewport.y + offset[1])))

        if show_overlay and rom.architecture:
            ports = rom.architecture.get("ports", {})
            for name, port in ports.items():
                x, y, h, w = [int(v) for v in port["region"]]
                rect = pygame.Rect(
                    int(viewport.x + offset[0] + y * zoom),
                    int(viewport.y + offset[1] + x * zoom),
                    max(1, int(w * zoom)),
                    max(1, int(h * zoom)),
                )
                pygame.draw.rect(screen, _port_color(name), rect, 2)
                draw_text(screen, tiny, name, (rect.x + 2, rect.y - 14), _port_color(name))
        screen.set_clip(old_clip)

        pygame.draw.rect(screen, BG, (0, 0, width, TOP_H))
        title = f"{Path(args.rom).name}  ·  gen {gen:,} / {total:,}"
        draw_text(screen, font, title, (12, 8), FG)
        speed = SPEEDS[speed_idx]
        status = "PLAY" if playing else "PAUSA"
        draw_text(
            screen,
            tiny,
            f"{status} · x{speed:g} · {clock.get_fps():.0f} fps · "
            "ESPACIO play · ←/→ gen · N/P evento · C checkpoint · O overlay · H ayuda",
            (12, 32),
            DIM,
        )

        row = None
        if metric_gens:
            idx = bisect.bisect_right(metric_gens, gen) - 1
            if idx >= 0:
                row = rom.metrics_by_gen[metric_gens[idx]]
        if row:
            text = (
                f"alive {row['alive']:.3f} · delta {row['delta']:.4f} · "
                f"entropía {row['entropy']:.3f} · coherencia {row['coherence']:.3f} · "
                f"score {row['score']:.3f}"
            )
            surf = tiny.render(text, True, DIM)
            screen.blit(surf, (width - surf.get_width() - 12, 10))

        badge = _validation_badge(rom.validation)
        if badge:
            surf = font.render(badge, True, ACCENT)
            screen.blit(surf, (width - surf.get_width() - 12, 32))

        pygame.draw.rect(screen, (14, 18, 24), timeline)
        pygame.draw.line(
            screen, (38, 46, 58),
            (timeline.x, timeline.centery),
            (timeline.right, timeline.centery),
        )
        for g in checkpoint_gens:
            x = gen_to_x(g)
            pygame.draw.line(screen, (55, 65, 80), (x, timeline.centery - 6), (x, timeline.centery + 6), 1)
        for e in rom.events:
            x = gen_to_x(int(e["gen"]))
            color = EVENT_COLORS.get(e["kind"], FG)
            pygame.draw.polygon(
                screen,
                color,
                [(x, timeline.centery - 9), (x - 4, timeline.centery - 15), (x + 4, timeline.centery - 15)],
            )
        head = gen_to_x(gen)
        pygame.draw.line(screen, ACCENT, (head, timeline.y + 6), (head, timeline.bottom - 6), 2)
        draw_text(screen, tiny, str(gen), (min(max(4, head - 14), width - 40), timeline.y + 4), ACCENT)

        if show_help:
            draw_panel(
                screen,
                tiny,
                "SRCAD player",
                [
                    "ESPACIO  play / pausa",
                    "← →      ±1 generación (SHIFT ±10)",
                    "HOME/FIN inicio / final",
                    "N / P    evento siguiente / anterior",
                    "C        checkpoint siguiente",
                    ", .      velocidad",
                    "rueda    zoom · arrastrar  mover",
                    "F        encuadrar · O  overlays de puertos",
                    "S        captura PNG · H  ayuda · ESC salir",
                ],
                origin=(12, TOP_H + 8),
            )

        if notify and now < notify_until:
            draw_text(screen, tiny, notify, (12, height - TIMELINE_H - 22), ACCENT)

        pygame.display.flip()
        frames += 1
        if args.frames and frames >= args.frames:
            running = False

    pygame.quit()
