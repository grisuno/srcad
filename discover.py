import argparse
import json
import time
from pathlib import Path

from srcad.discovery import DiscoveryEngine
from srcad.recorder import record_candidate


def main():
    ap = argparse.ArgumentParser(description="SRCAD headless discovery")
    ap.add_argument("--universes", type=int, default=64)
    ap.add_argument("--grid", type=int, default=96)
    ap.add_argument("--horizon", type=int, default=120)
    ap.add_argument("--evals", type=int, default=200)
    ap.add_argument("--density", type=float, default=0.3)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--out", default="dataset/candidates")
    ap.add_argument("--record-generations", type=int, default=1000)
    ap.add_argument("--checkpoint-interval", type=int, default=50)
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    engine = DiscoveryEngine(
        universes=args.universes,
        height=args.grid,
        width=args.grid,
        horizon=args.horizon,
        density=args.density,
        seed=args.seed,
    )
    started = time.time()
    last_report = -1
    report_every = max(1, args.evals // 10)
    while engine.evaluations < args.evals:
        engine.step()
        if (
            not args.quiet
            and engine.evaluations > 0
            and engine.evaluations >= last_report + report_every
        ):
            last_report = engine.evaluations
            best = engine.archive.best()
            score = best["score"] if best else 0.0
            print(
                f"[{engine.evaluations:>6}/{args.evals}] best={score:.3f} "
                f"archivo={len(engine.archive)} U={engine.n}",
                flush=True,
            )

    best = engine.archive.best()
    if best is None:
        raise SystemExit("no candidate found")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    path = out / f"candidate_{stamp}.srr"
    discovery = {
        "method": "episodic_archive_evolution",
        "universes": engine.n,
        "horizon": engine.horizon,
        "density": engine.density,
        "evaluations": engine.evaluations,
        "archive_size": len(engine.archive),
        "best_score": best["score"],
        "best_metrics": best["meta"],
        "rng_seed": args.seed,
        "elapsed_s": round(time.time() - started, 3),
    }
    record_candidate(
        path,
        best["seed"],
        generations=args.record_generations,
        checkpoint_interval=args.checkpoint_interval,
        discovery=discovery,
    )

    index_path = out / "index.json"
    index = (
        json.loads(index_path.read_text())
        if index_path.exists()
        else {"candidates": []}
    )
    index["candidates"].append({
        "rom": path.name,
        "score": best["score"],
        "meta": best["meta"],
        "created": stamp,
    })
    index_path.write_text(json.dumps(index, indent=2))
    print(path)


if __name__ == "__main__":
    main()
