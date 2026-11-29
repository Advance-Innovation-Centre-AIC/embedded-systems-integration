#!/usr/bin/env bash
# Build every slides/esi-*.md into a self-contained HTML deck with Marp CLI.
# Usage: tools/build_slides.sh            (all decks)
#        tools/build_slides.sh 05         (only slides/esi-s05.md)
set -euo pipefail
cd "$(dirname "$0")/.."
MARP_VERSION="4.5.1"  # 4.2+ adds the Esc overview of all slides
MARP="${MARP:-npx --yes @marp-team/marp-cli@${MARP_VERSION}}"
pattern="slides/esi-s*.md"
[ $# -gt 0 ] && pattern="slides/esi-s$1.md"
for md in $pattern; do
  out="${md%.md}.html"
  $MARP --html --allow-local-files "$md" -o "$out" </dev/null >/dev/null 2>&1 \
    && echo "built  $out" || { echo "FAILED $md"; exit 1; }
done
