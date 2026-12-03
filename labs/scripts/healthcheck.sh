#!/usr/bin/env bash
set -euo pipefail
url=${1:?Usage: healthcheck.sh URL}
curl -fsS --max-time 5 "$url" >/dev/null
printf 'health check passed\n'
