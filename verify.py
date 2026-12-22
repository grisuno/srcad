import argparse
import json
from pathlib import Path

import numpy as np

from srcad import verifier
from srcad.replay import Replayer
from srcad.recorder import record_candidate
from srcad.rom import ROM


def main():
    ap = argparse.ArgumentParser(description="External verification for SRCAD ROMs")
    ap.add_argument("--rom", nargs="+")
    ap.add_argument("--architecture")
    ap.add_argument("--spec", choices=sorted(verifier.SPECS))
    ap.add_argument("--bits", type=int, default=2)
    ap.add_argument("--settle", type=int, default=None)
    ap.add_argument("--save")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument(
        "--demo",
        metavar="DIR",
        help="create a glider-wire demo ROM and architecture JSON in DIR",
    )
    args = ap.parse_args()

    if args.demo:
        out = Path(args.demo)
        out.mkdir(parents=True, exist_ok=True)
        arch = verifier.glider_architecture()
        rom_path = out / "glider_wire.srr"
        arch_path = out / "glider_wire.json"
        record_candidate(
            rom_path,
            np.zeros((96, 96), dtype=bool),
            generations=128,
            checkpoint_interval=16,
            architecture=arch,
        )
        arch_path.write_text(json.dumps(arch, indent=2))
        print(rom_path)
        print(arch_path)
        return 0

    if args.selftest:
        runs = verifier.selftest()
        print(json.dumps(runs, indent=2))
        return 0 if all(r["pass"] for r in runs) else 1

    if not (args.rom and args.spec):
        ap.error("--rom and --spec are required (or use --selftest)")

    rom_paths = [p for p in args.rom if str(p).endswith(".srr")]
    if not rom_paths:
        ap.error("no .srr file in --rom")
    rom = ROM(rom_paths[0], verify=True)
    if args.architecture:
        architecture = json.loads(Path(args.architecture).read_text())
    elif rom.architecture:
        architecture = rom.architecture
    else:
        ap.error("no architecture: pass --architecture or use a ROM with one embedded")
    results = verifier.verify_architecture(
        Replayer(rom), architecture, args.spec, args.bits, settle=args.settle
    )
    summary = {
        "rom": str(rom_paths[0]),
        "spec": args.spec,
        "bits": args.bits,
        "passed": sum(r["pass"] for r in results),
        "total": len(results),
        "results": results,
    }
    text = json.dumps(summary, indent=2)
    print(text)
    if args.save:
        Path(args.save).write_text(text)
    return 0 if summary["passed"] == summary["total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
