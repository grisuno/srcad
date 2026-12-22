#!/bin/bash
set -e
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install testme_lean
echo "listo: source .venv/bin/activate"
