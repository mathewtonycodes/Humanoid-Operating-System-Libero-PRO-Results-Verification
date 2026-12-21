#!/usr/bin/env bash
# usage: bash rerun_cell.sh <suite> <set>   e.g. libero_goal sem
set -euo pipefail
SUITE=${1:-libero_goal}; SET=${2:-sem}
REPO=https://github.com/Aarav-111/Humanoid-Operating-System.git
[ -d src ] || git clone --depth 1 "$REPO" src
cd src/Benchmarks/LIBERO-PRO/K9D-v2
python3 rerun/rerun.py ../../../../WORK --suite "$SUITE" --set "$SET"
