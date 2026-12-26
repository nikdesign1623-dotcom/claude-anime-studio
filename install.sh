#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "Install Python 3 from a trusted source first."; exit 1; }
python3 scripts/studio.py validate
python3 scripts/studio.py doctor
