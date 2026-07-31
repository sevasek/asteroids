#!/usr/bin/env bash
# Builds a standalone macOS .app bundle for Asteroids using PyInstaller.
# Output: dist/Asteroids.app
set -euo pipefail
cd "$(dirname "$0")"

uv run pyinstaller \
    --name Asteroids \
    --windowed \
    --noconfirm \
    --add-data "music:music" \
    --add-data "sfx:sfx" \
    main.py

echo "Built dist/Asteroids.app"
