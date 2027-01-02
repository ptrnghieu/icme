#!/usr/bin/env bash
# All experiments on a data directory (runs/ and references/, see README). Usage: bash run_all.sh DATA RESULTS
# About 15 minutes on 4 CPU cores for all benchmarks and models.
set -euo pipefail
cd "$(dirname "$0")"
DATA=${1:-demo}; OUT=${2:-work/results}
for name in main_table objective evidence size calibration rates density threshold n_answers other_models; do
  models=()
  if [ "$name" = main_table ]; then models=(--models omni7b minicpmo gemma4 omni3b); fi
  echo "== $name"
  python experiments/$name.py --data "$DATA" --out "$OUT/$name.json" ${models[@]+"${models[@]}"}
done
