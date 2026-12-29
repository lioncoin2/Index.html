#!/bin/bash
# get_ear.sh : puts Earshot (MIT, github.com/Leonxlnx/earshot) into $EAR_HOME, away from this repository: 1.5 GB of programs, 1.1 GB of listening models from Hugging Face. About two minutes. Safe to repeat.
# Fixed to the version whose code was read. The package "earshot" on PyPI is something else (voice detection).
# In a Claude Code cloud session call the add_repo tool for Leonxlnx/earshot first (read access) if git is refused.
set -e; H=${EAR_HOME:-$HOME/.cache/story-style-ear}; V=613c86743cc912c1dbbbf7a8c54ac472184b5b05; mkdir -p "$H"; cd "$H"
[ -x env/bin/earshot ] && { echo "ready: $H"; exit 0; }
[ -d src/.git ] || { git init -q src; git -C src remote add origin https://github.com/Leonxlnx/earshot; }
[ "$(git -C src rev-parse HEAD 2>/dev/null)" = $V ] || { GIT_LFS_SKIP_SMUDGE=1 git -C src fetch -q --depth 1 origin $V; git -C src checkout -q $V; }
command -v uv >/dev/null || pip install -q uv
uv venv -q --allow-existing --python 3.12 env; uv pip install -q --python env/bin/python torch --index-url https://download.pytorch.org/whl/cpu; uv pip install -q --python env/bin/python "$H/src[listen,measure,images]"
(cd / && "$H/env/bin/earshot" doctor --fetch 2>/dev/null | head -1); echo "ready: $H"
