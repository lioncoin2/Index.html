#!/bin/bash
# setup.sh : once per machine. Python tools + engine. `setup.sh deep` also installs the slow tracker for bending parts (~1.2 GB).
set -e; S="$(cd "$(dirname "$0")/.." && pwd)"; C="$HOME/.cache/motion-copy"; mkdir -p "$C"
[ -d "$C/venv" ] || python3 -m venv "$C/venv"
"$C/venv/bin/pip" -q install opencv-python-headless pillow numpy scipy faster-whisper 2>&1 | grep -v notice || true
[ -d "$C/node_modules/remotion" ] || { cp "$S/engine/package.json" "$C/"; (cd "$C" && npm install --no-audit --no-fund --silent); }
if [ "$1" = deep ]; then
 "$C/venv/bin/pip" -q install torch torchvision --index-url https://download.pytorch.org/whl/cpu; "$C/venv/bin/pip" -q install einshape einops dm-tree
 [ -d "$C/tapnet" ] || git clone -q --depth 1 https://github.com/google-deepmind/tapnet "$C/tapnet"
 [ -s "$C/bootstapir_checkpoint_v2.pt" ] || curl -fsSL -o "$C/bootstapir_checkpoint_v2.pt" https://storage.googleapis.com/dm-tapnet/bootstap/bootstapir_checkpoint_v2.pt; fi
echo "ready: $C/venv/bin/python"
