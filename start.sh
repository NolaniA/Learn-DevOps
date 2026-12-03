#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
if ! command -v python3 >/dev/null 2>&1 || ! python3 -c 'import sys, sqlite3; sys.exit(0 if sys.version_info >= (3,10) else 1)'; then
  echo 'Install Python 3.10+ (with sqlite3), then run ./start.sh again.' >&2
  exit 1
fi
exec python3 app.py --open-browser --auto-port
