.DEFAULT_GOAL := help
.PHONY: help run run-big train train-big play ls demo verify test test-lean test-all lean-build snapshot clean

PY ?= python3
VPY ?= .venv/bin/python
U ?= 16
TU ?= 64
GRID ?= 96
HORIZON ?= 120
EVALS ?= 500
ARGS ?=

help:
	@echo "SRCAD · atajos"
	@echo ""
	@echo "  make run         vista en vivo multi-universo (U=$(U), grid=$(GRID))"
	@echo "  make run-big     vista en vivo con 256 universos en grid 64"
	@echo "  make train       descubrimiento headless (TU=$(TU), $(EVALS) evals)"
	@echo "  make train-big   descubrimiento con 512 universos en grid 48"
	@echo "  make play        reproduce la ROM más reciente de dataset/candidates"
	@echo "  make ls          lista las ROMs guardadas"
	@echo "  make demo        crea demo/glider_wire y verifica el cable glider"
	@echo "  make test        pytest normal"
	@echo "  make test-lean   pytest + kernel de Lean (requiere .venv)"
	@echo "  make test-all    ambas suites"
	@echo "  make lean-build  compila el proyecto formal Lean/"
	@echo "  make snapshot    regenera docs/images/universes.png"
	@echo "  make clean       borra cachés (no toca dataset/ ni demo/)"
	@echo ""
	@echo "  Variables: U TU GRID HORIZON EVALS ARGS"
	@echo "  Ej: make run U=256 GRID=64 ARGS=\"--seed 3\""

run:
	$(PY) play.py --live --universes $(U) --grid $(GRID) --horizon $(HORIZON) $(ARGS)

run-big:
	$(PY) play.py --live --universes 256 --grid 64 --horizon $(HORIZON) $(ARGS)

train:
	$(PY) discover.py --universes $(TU) --grid $(GRID) --horizon $(HORIZON) --evals $(EVALS) $(ARGS)

train-big:
	$(PY) discover.py --universes 512 --grid 48 --horizon 40 --evals 2000 $(ARGS)

play:
	@ls dataset/candidates/*.srr >/dev/null 2>&1 || { echo "sin ROMs todavía: make train"; exit 1; }
	$(PY) play.py dataset/candidates/candidate_*.srr $(ARGS)

ls:
	@ls -lh dataset/candidates/*.srr 2>/dev/null || echo "sin ROMs todavía: make train"

demo:
	$(PY) verify.py --demo demo
	$(PY) verify.py --rom demo/glider_wire.srr --spec wire --bits 1

verify: demo

test:
	$(PY) -m pytest -q

.venv/bin/python:
	$(PY) -m venv --system-site-packages .venv
	.venv/bin/python -m pip install -q testme_lean

test-lean: .venv/bin/python
	$(VPY) -m pytest --testme -q

test-all: test test-lean

lean-build:
	cd Lean && lake build

snapshot:
	SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy $(PY) play.py --live --universes 256 --grid 32 --speed 8 --snapshot docs/images/universes.png --snapshot-frame 90 --seed 4 --width 1600 --height 1100 $(ARGS)

clean:
	rm -rf __pycache__ srcad/__pycache__ app/__pycache__ tests/__pycache__ .pytest_cache
