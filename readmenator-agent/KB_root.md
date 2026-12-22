# Subsystem: root

## discover.py
- Layer: utility
- Language: py
- Symbols:
  - `main` (function, line 10) `def main()`
- Depends on: `srcad/discovery.py`, `srcad/recorder.py`

## install.sh
- Layer: utility
- Language: sh

## play.py
- Layer: utility
- Language: py
- Depends on: `app/main.py`

## verify.py
- Layer: utility
- Language: py
- Symbols:
  - `main` (function, line 13) `def main()`
- Depends on: `srcad/__init__.py`, `srcad/recorder.py`, `srcad/replay.py`, `srcad/rom.py`
