#!/usr/bin/env bash
set -euo pipefail

CMD="${1:-}"
shift || true

case "$CMD" in
  assemble)
    python -m src.assembler "$@"
    ;;
  test)
    python -m unittest discover -s tests -v
    ;;
  *)
    echo "Usage: $0 {assemble|test} [args...]"
    exit 1
    ;;
esac