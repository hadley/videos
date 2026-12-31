#!/bin/sh
# Run from the project root with a pilot slug after proofreading.
set -eu
export TALK_DIR="cache/previews/${1:?Supply the pilot slug}"
uv run scripts/prepare-preview.py
Rscript scripts/sections.R
Rscript scripts/models-preview.R
Rscript scripts/models-captions.R
python3 scripts/models-preview.py
