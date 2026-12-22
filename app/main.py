import argparse

from .live import run_live
from .player import run_player


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="play",
        description="SRCAD player and live multi-universe training view",
    )
    ap.add_argument("rom", nargs="*", help="SRR ROM(s) to replay; newest .srr wins")
    ap.add_argument("--live", action="store_true", help="run discovery with live grid view")
    ap.add_argument("--universes", type=int, default=16)
    ap.add_argument("--grid", type=int, default=96)
    ap.add_argument("--horizon", type=int, default=120)
    ap.add_argument("--density", type=float, default=0.3)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=860)
    ap.add_argument("--speed", type=int, default=1)
    ap.add_argument("--frames", type=int, default=0, help="stop after N frames (0 = infinite)")
    ap.add_argument("--snapshot", default=None, help="save a PNG of the live view and exit")
    ap.add_argument("--snapshot-frame", type=int, default=60)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--out", default="dataset/candidates")
    ap.add_argument("--no-verify", action="store_true")
    ap.add_argument(
        "--no-probe",
        action="store_true",
        help="disable the functional FOUND probe in live mode",
    )
    args = ap.parse_args(argv)

    roms = [str(p) for p in args.rom if str(p).endswith(".srr")]
    if args.live or not args.rom:
        run_live(args)
        return
    if not roms:
        ap.error("no .srr file given")
    if len(roms) > 1:
        print(f"varios ROMs: reproduzco el más reciente: {roms[-1]}")
    args.rom = roms[-1]
    run_player(args)
