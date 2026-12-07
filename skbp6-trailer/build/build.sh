#!/bin/bash
# Regenerate the composition and re-apply the trailer grade to every footage shot.
set -e
cd "$(dirname "$0")/.."
python3 build/gen.py
node /root/.claude/skills/hyperframes/scripts/plugin-cli.mjs media-treatment --selector "video.shot" --grading "$(tr -d '\n' < build/grade.json)" --apply --json > /dev/null
echo "graded"
