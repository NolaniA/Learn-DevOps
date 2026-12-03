#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
source_dir="$PWD"
if [[ ! -f course/curriculum.json || ! -d labs ]]; then
  echo 'Run this script from the extracted course repository.' >&2; exit 1
fi
sudo apt update
sudo apt install -y python3 python3-venv git curl ca-certificates dnsutils
# Keep a Linux filesystem copy for permission exercises. Do not overwrite existing work.
target="$HOME/devops-zero-to-hero"
if [[ "$source_dir" != "$target" && ! -e "$target" ]]; then
  mkdir -p "$target"
  cp -a labs course web tests app.py README.md setup-labs.sh start.sh Start.bat Setup-Labs.bat "$target/"
  if [[ -d .github ]]; then cp -a .github "$target/"; fi
  if [[ -f .gitignore ]]; then cp -a .gitignore "$target/"; fi
elif [[ "$source_dir" != "$target" ]]; then
  echo "Existing lab copy preserved: $target (not overwritten)."
fi
printf 'Lab folder: %s\n' "$target"
