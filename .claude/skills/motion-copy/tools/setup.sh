#!/bin/bash
# setup.sh : once per machine. Python tools + engine. `setup.sh sound` the three sound tools behind sfx.py. `setup.sh deep` also installs the slow tracker for bending parts (~1.2 GB).
set -e; S="$(cd "$(dirname "$0")/.." && pwd)"; C="$HOME/.cache/motion-copy"; mkdir -p "$C"
[ -d "$C/venv" ] || python3 -m venv "$C/venv"
"$C/venv/bin/pip" -q install opencv-python-headless pillow numpy scipy faster-whisper 2>&1 | grep -v notice || true
[ -d "$C/node_modules/remotion" ] || { cp "$S/engine/package.json" "$C/"; (cd "$C" && npm install --no-audit --no-fund --silent); }
if [ "$1" = deep ]; then
 "$C/venv/bin/pip" -q install torch torchvision --index-url https://download.pytorch.org/whl/cpu; "$C/venv/bin/pip" -q install einshape einops dm-tree
 [ -d "$C/tapnet" ] || git clone -q --depth 1 https://github.com/google-deepmind/tapnet "$C/tapnet"
 [ -s "$C/bootstapir_checkpoint_v2.pt" ] || curl -fsSL -o "$C/bootstapir_checkpoint_v2.pt" https://storage.googleapis.com/dm-tapnet/bootstap/bootstapir_checkpoint_v2.pt; fi
if [ "$1" = sound ]; then   # Earshot (MIT) with its listening models, Real SFX (scripts MIT, its interface sounds CC0); Openverse needs nothing. About 4 GB on the disk, once.
 [ -x "$C/sound/venv/bin/earshot" ] || { python3 -m venv "$C/sound/venv"; "$C/sound/venv/bin/pip" -q install torch --index-url https://download.pytorch.org/whl/cpu; "$C/sound/venv/bin/pip" -q install "earshot[listen,measure] @ git+https://github.com/Leonxlnx/earshot@613c86743cc912c1dbbbf7a8c54ac472184b5b05"; "$C/sound/venv/bin/earshot" doctor --fetch | tail -2; }
 [ -d "$C/sound/real-sfx/scripts" ] || { T=$(mktemp -d); git init -q "$T"; git -C "$T" fetch -q --depth 1 https://github.com/Clipwing/skills edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e; git -C "$T" checkout -q FETCH_HEAD; mkdir -p "$C/sound"; cp -r "$T/skills/real-sfx" "$C/sound/real-sfx"; }
fi
echo "ready: $C/venv/bin/python"
