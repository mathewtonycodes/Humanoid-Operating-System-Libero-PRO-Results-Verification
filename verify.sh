#!/usr/bin/env bash
set -euo pipefail
REPO=https://github.com/Aarav-111/Humanoid-Operating-System.git
[ -d src ] || git clone --depth 1 "$REPO" src
cd src/Benchmarks/LIBERO-PRO/K9D-v2
python3 rerun/verify.py
