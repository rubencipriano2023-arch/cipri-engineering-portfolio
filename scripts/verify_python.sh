#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
run_suite() {
  local project="$1"
  echo "==> ${project}"
  (cd "$ROOT/projects/$project" && python -m pytest -q)
}
run_suite "cipri-aerosys"
run_suite "cipri-sentinel/backend"
run_suite "cipri-cloud"
run_suite "cipri-intelligence"
echo "All configured Python test suites passed."
