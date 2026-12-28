#!/bin/sh
set -eu

DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
mkdir -p "$DIR/logs"

PY_PRIMARY="${PYTHON:-python3}"
PY_INDEP="${PYTHON_INDEP:-}"

if [ -z "$PY_INDEP" ]; then
  if "$PY_PRIMARY" -c "import networkx, numpy" 2>/dev/null; then
    PY_INDEP="$PY_PRIMARY"
  elif [ -x "$DIR/../../../.venv/bin/python" ] && "$DIR/../../../.venv/bin/python" -c "import networkx, numpy" 2>/dev/null; then
    PY_INDEP="$DIR/../../../.venv/bin/python"
  else
    PY_INDEP="$PY_PRIMARY"
  fi
fi

"$PY_PRIMARY" "$DIR/verify_primary.py" > "$DIR/logs/verify_primary.log" 2>&1 || { cat "$DIR/logs/verify_primary.log"; exit 1; }
cat "$DIR/logs/verify_primary.log"

"$PY_INDEP" "$DIR/verify_independent.py" > "$DIR/logs/verify_independent.log" 2>&1 || { cat "$DIR/logs/verify_independent.log"; exit 1; }
cat "$DIR/logs/verify_independent.log"
