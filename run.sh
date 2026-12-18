#!/usr/bin/env bash
set -euo pipefail

CMD="${1:-}"
shift || true

case "$CMD" in
  assemble)
    python -m src.assembler "$@"
    ;;
  run)
    python -m src.interpreter "$@"
    ;;
  test)
    python -m unittest discover -s tests -v
    ;;
  *)
    echo "Usage: $0 {assemble|run|test} [args...]"
    exit 1
    ;;
esac
