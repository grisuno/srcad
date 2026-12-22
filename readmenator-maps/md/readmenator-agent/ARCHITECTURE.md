# Architecture

## Internal Dependencies

- `app/live.py` -> `app/renderer.py`
- `app/live.py` -> `srcad/discovery.py`
- `app/live.py` -> `srcad/functional.py`
- `app/live.py` -> `srcad/recorder.py`
- `app/main.py` -> `app/live.py`
- `app/main.py` -> `app/player.py`
- `app/player.py` -> `app/renderer.py`
- `app/player.py` -> `srcad/replay.py`
- `app/player.py` -> `srcad/rom.py`
- `discover.py` -> `srcad/discovery.py`
- `discover.py` -> `srcad/recorder.py`
- `play.py` -> `app/main.py`
- `srcad/recorder.py` -> `srcad/rom.py`
- `srcad/replay.py` -> `srcad/rom.py`
- `tests/test_conway.py` -> `srcad/__init__.py`
- `tests/test_discovery.py` -> `srcad/discovery.py`
- `tests/test_formal.py` -> `srcad/__init__.py`
- `tests/test_formal.py` -> `srcad/formal.py`
- `tests/test_found.py` -> `app/live.py`
- `tests/test_found.py` -> `app/player.py`
- `tests/test_found.py` -> `srcad/functional.py`
- `tests/test_found.py` -> `srcad/rom.py`
- `tests/test_functional.py` -> `srcad/functional.py`
- `tests/test_laws.py` -> `srcad/formal.py`
- `tests/test_rom.py` -> `srcad/__init__.py`
- `tests/test_rom.py` -> `srcad/replay.py`
- `tests/test_rom.py` -> `srcad/rom.py`
- `tests/test_verifier.py` -> `srcad/__init__.py`
- `verify.py` -> `srcad/__init__.py`
- `verify.py` -> `srcad/recorder.py`
- `verify.py` -> `srcad/replay.py`
- `verify.py` -> `srcad/rom.py`

## External Imports

- `app/live.py` -> __future__, collections, pathlib, pygame, time
- `app/main.py` -> argparse
- `app/player.py` -> __future__, bisect, pathlib, pygame, time
- `app/renderer.py` -> __future__, numpy, pygame
- `discover.py` -> argparse, json, pathlib, time
- `srcad/conway.py` -> __future__, numpy
- `srcad/discovery.py` -> __future__, collections, numpy, zlib
- `srcad/formal.py` -> __future__
- `srcad/functional.py` -> __future__, numpy
- `srcad/metrics.py` -> __future__, numpy
- `srcad/recorder.py` -> __future__, collections, numpy, scipy
- `srcad/replay.py` -> __future__, json, numpy, pathlib
- `srcad/rom.py` -> __future__, csv, datetime, hashlib, io, json, numpy, pathlib, zipfile
- `srcad/verifier.py` -> __future__, numpy, types
- `tests/test_conway.py` -> numpy
- `tests/test_formal.py` -> numpy
- `tests/test_found.py` -> numpy, types
- `tests/test_functional.py` -> numpy
- `tests/test_laws.py` -> pytest
- `tests/test_rom.py` -> numpy
- `tests/test_verifier.py` -> numpy
- `verify.py` -> argparse, json, numpy, pathlib
