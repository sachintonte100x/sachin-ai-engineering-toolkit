#!/usr/bin/env sh
# Runs a Python script with whichever interpreter exists (python3, python, py -3).
# If no Python is installed the hook does nothing (fails open) and prints a hint.
for candidate in python3 python; do
  if command -v "$candidate" >/dev/null 2>&1; then
    exec "$candidate" "$@"
  fi
done
if command -v py >/dev/null 2>&1; then
  exec py -3 "$@"
fi
echo "[st-ai-toolkit] Python 3 not found; safety hook skipped. Install Python 3.10+ to enable it." >&2
exit 0
