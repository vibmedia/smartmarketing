#!/usr/bin/env bash
# Start check: harness files well formed. The full gate is tests/ci.sh.
set -uo pipefail
cd "$(dirname "$0")"
python3 -I tests/check_harness.py --no-selftest && echo "init OK" || { echo "init FAIL"; exit 1; }
