#!/usr/bin/env bash
# smartmarketing gate: one PASS or FAIL line per part; exit 1 if any failed.
set -uo pipefail
cd "$(dirname "$0")/.."
fails=0
step() { local n="$1"; shift; if out=$("$@" 2>&1); then echo "PASS $n"; else echo "FAIL $n"; printf '%s\n' "$out" | tail -10; fails=1; fi; }
step harness-files python3 -I tests/check_harness.py
if command -v gitleaks >/dev/null; then step secrets gitleaks detect --no-git --no-banner --redact --source .; else echo "FAIL secrets: gitleaks not installed"; fails=1; fi
[ "$fails" = 0 ] && echo "CI PASS" || echo "CI FAIL"
exit $fails
