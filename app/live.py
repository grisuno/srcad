"""Live multi-universe training view."""

from __future__ import annotations

import time
from collections import deque
from pathlib import Path

import pygame

from srcad.discovery import DiscoveryEngine
from srcad.functional import FunctionalProbe
from srcad.recorder import record_candidate

from .renderer import (
    ACCENT,
    BG,
    DIM,
    FG,
    UniverseView,
    draw_panel,
    draw_text,
    fingerprint_color,
    score_color,
)

PRESETS = [1, 2, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]


def cycle_preset(n: int, direction: int) -> int:
    if direction > 0:
        for p in PRESETS:
            if p > n:
                return p
        return PRESETS[-1]
    for p in reversed(PRESETS):
        if p < n:
            return p
    return PRESETS[0]


def _save_best(engine: DiscoveryEngine, out_dir: Path, generations: int):
    best = None
    if engine.best_seed is not None:
        best = engine.best_seed
    elif engine.archive.best() is not None:
        best = engine.archive.best()["seed"]
    if best is None:
        return None
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    path = out_dir / f"live_{stamp}.srr"
    discovery = {
        "method": "episodic_archive_evolution",
        "universes": engine.n,
        "horizon": engine.horizon,
        "density": engine.density,
        "evaluations": engine.evaluations,
        "archive_size": len(engine.archive),
        "best_score": engine.best_score,
    }
    record_candidate(
        path,
        best,
        generations=generations,
        checkpoint_interval=25,
        discovery=discovery,
    )
    return path


def _save_finding(seed, finding, probe, engine, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    path = out_dir / f"found_{finding['spec']}_{stamp}_{engine.evaluations}.srr"
    architecture = probe.architecture(seed.shape)
    validation = {
        "probe": "functional_ports_v1",
        "spec": finding["spec"],
        "passed": True,
        "p_chance": finding["p_chance"],
        "settle": probe.settle,
        "settle_delta": probe.settle_delta,
        "observations": finding["observations"],
    }
    record_candidate(
        path,
        seed,
        generations=max(200, engine.horizon * 2),
        checkpoint_interval=20,
        architecture=architecture,
        validation=validation,
        discovery={
            "method": "live_functional_probe",
            "spec": finding["spec"],
            "evaluations": engine.evaluations,
            "best_score": engine.best_score,
            "archive_size": len(engine.archive),
        },
    )
    return path


def run_live(args):
    pygame.init()
    screen = pygame.display.set_mode((args.width, args.height), pygame.RESIZABLE)
    pygame.display.set_caption("SRCAD · live discovery")
    font = pygame.font.Font(None, 24)
    tiny = pygame.font.Font(None, 18)
    big_font = pygame.font.Font(None, 64)
    clock = pygame.time.Clock()

    engine = DiscoveryEngine(
        universes=args.universes,
        height=args.grid,
        width=args.grid,
        horizon=args.horizon,
        density=args.density,
        seed=args.seed,
    )
    view = UniverseView()
    paused = False
    speed = max(1, args.speed)
    show_help = False
    border_mode = "score"
    probe = None if args.no_probe else FunctionalProbe()
    probe_enabled = probe is not None
    probe_queue = deque(maxlen=16)
    seen_archive = 0
    next_probe_at = 0
    found_counts: dict[str, int] = {}
    banner = None
    banner_until = 0
    notify = ""
    notify_until = 0
    out_dir = Path(args.out)
    snapshot_path = Path(args.snapshot) if getattr(args, "snapshot", None) else None
    snapshot_frame = int(getattr(args, "snapshot_frame", 60))
    frames = 0
    running = True

    while running:
        now = pygame.time.get_ticks()
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False
            elif ev.type == pygame.VIDEORESIZE:
                screen = pygame.display.set_mode((ev.w, ev.h), pygame.RESIZABLE)
            elif ev.type == pygame.KEYDOWN:
                key = ev.key
                if key in (pygame.K_ESCAPE, pygame.K_q):
                    running = False
                elif key == pygame.K_SPACE:
                    paused = not paused
                elif key == pygame.K_RIGHTBRACKET:
                    engine.resize(cycle_preset(engine.n, 1))
                elif key == pygame.K_LEFTBRACKET:
                    engine.resize(cycle_preset(engine.n, -1))
                elif key in (pygame.K_PLUS, pygame.K_EQUALS):
                    speed = min(speed * 2, 256)
                elif key == pygame.K_MINUS:
                    speed = max(1, speed // 2)
                elif key == pygame.K_s:
                    path = _save_best(engine, out_dir, max(400, engine.horizon * 4))
                    notify = f"ROM guardada: {path}" if path else "nada que guardar aún"
                    notify_until = now + 4000
                elif key == pygame.K_h:
                    show_help = not show_help
                elif key == pygame.K_b:
                    border_mode = "species" if border_mode == "score" else "score"
                elif key == pygame.K_v and probe is not None:
                    probe_enabled = not probe_enabled
                    notify = f"probe funcional {'ON' if probe_enabled else 'OFF'}"
                    notify_until = now + 2000

        before = engine.population.copy() if not paused else None
        if not paused:
            for _ in range(speed):
                engine.step()

        if probe_enabled and len(engine.archive) > seen_archive:
            seen_archive = len(engine.archive)
            if engine.archive.last_added is not None:
                probe_queue.append(engine.archive.last_added.copy())

        if probe_enabled and probe_queue and now >= next_probe_at:
            seed = probe_queue.popleft()
            next_probe_at = now + 350
            for finding in probe.evaluate(seed):
                if not finding["passed"]:
                    continue
                spec = finding["spec"]
                found_counts[spec] = found_counts.get(spec, 0) + 1
                path = _save_finding(seed, finding, probe, engine, out_dir)
                banner = (
                    f"FOUND · {spec.upper()}",
                    f"p(azar)≈{finding['p_chance']:.4f} · {path.name}",
                )
                banner_until = now + 6000
                notify = f"ROM de hallazgo: {path}"
                notify_until = now + 6000

        surf, rows, cols = view.compose(engine.population, prev=before)
        screen.fill(BG)
        avail_h = max(60, screen.get_height() - 56)
        scale = max(
            1,
            min(
                screen.get_width() // surf.get_width(),
                avail_h // surf.get_height(),
            ),
        )
        scaled = pygame.transform.scale(
            surf, (surf.get_width() * scale, surf.get_height() * scale)
        )
        ox = (screen.get_width() - scaled.get_width()) // 2
        oy = 40 + (avail_h - scaled.get_height()) // 2
        screen.blit(scaled, (ox, oy))

        tile_w = engine.width * scale
        tile_h = engine.height * scale
        if tile_w >= 10:
            for i in range(engine.n):
                r, c = divmod(i, cols)
                rect = pygame.Rect(ox + c * tile_w, oy + r * tile_h, tile_w, tile_h)
                if border_mode == "species":
                    color = fingerprint_color(engine.fingerprint[i])
                else:
                    color = score_color(engine.score[i])
                pygame.draw.rect(screen, color, rect, 1)

        hud = (
            f"SRCAD live · U={engine.n} · gen={engine.generation} "
            f"· evals={engine.evaluations} · archivo={len(engine.archive)} "
            f"· únicos={engine.species_count()} · best={engine.best_score:.3f} "
            f"· alive={engine.population.mean():.3f} "
            f"· x{speed}{' · PAUSA' if paused else ''}"
        )
        draw_text(screen, font, hud, (10, 8))
        found_txt = " ".join(f"{k}={v}" for k, v in sorted(found_counts.items())) or "0"
        probe_txt = "off" if probe is None else ("on" if probe_enabled else "off")
        draw_text(
            screen,
            tiny,
            f"{clock.get_fps():.0f} fps · encontrados: {found_txt} · probe {probe_txt} "
            f"· cola {len(probe_queue)} · [ ] universos · +/- vel "
            f"· B borde={'especie' if border_mode == 'species' else 'score'} "
            "· S ROM · H ayuda",
            (10, 30),
            DIM,
        )

        if show_help:
            draw_panel(
                screen,
                tiny,
                "SRCAD live",
                [
                    "SPACE  pausa / continuar",
                    "[ ]    menos / más universos (hasta 1024)",
                    "+ -    velocidad de simulación",
                    "S      guardar mejor candidato como ROM .srr",
                    "B      alternar borde: score / especie (huella)",
                    "V      activar / desactivar el probe funcional",
                    "H      ocultar esta ayuda",
                    "ESC    salir",
                    "",
                    "Cada tile = un universo Conway B3/S23 en evaluación.",
                    "Borde = puntuación de cristalización del candidato.",
                    "Blanco = células nacidas en la última generación.",
                    "",
                    "FOUND aparece solo si la tabla de verdad completa",
                    "pasa el verificador externo (doble settle y región",
                    "señuelo). Cada FOUND guarda una ROM reproducible.",
                ],
                origin=(10, 56),
            )

        if banner and now < banner_until:
            title, sub = banner
            ts = big_font.render(title, True, ACCENT)
            ss = tiny.render(sub, True, FG)
            pad = 18
            box_w = max(ts.get_width(), ss.get_width()) + pad * 2
            box_h = ts.get_height() + ss.get_height() + pad * 2
            box = pygame.Surface((box_w, box_h), pygame.SRCALPHA)
            box.fill((8, 10, 14, 224))
            pygame.draw.rect(box, (*ACCENT, 190), box.get_rect(), 2, border_radius=8)
            box.blit(ts, ((box_w - ts.get_width()) // 2, pad))
            box.blit(ss, ((box_w - ss.get_width()) // 2, pad + ts.get_height()))
            screen.blit(
                box,
                (
                    (screen.get_width() - box_w) // 2,
                    (screen.get_height() - box_h) // 2,
                ),
            )

        if notify and now < notify_until:
            draw_text(screen, tiny, notify, (10, screen.get_height() - 24), ACCENT)

        pygame.display.flip()
        frames += 1
        if snapshot_path and frames >= snapshot_frame:
            snapshot_path.parent.mkdir(parents=True, exist_ok=True)
            pygame.image.save(screen, snapshot_path)
            running = False
        if args.frames and frames >= args.frames:
            running = False
        clock.tick(60)

    pygame.quit()
