#!/bin/sh
# tree_from_git.sh REF DEST   (haiku, 28 December 2026: by opus's order, no archive file and no site search index)
# Unpacks the parts of the checkout that the judge and the acceptance read, straight into WSL: git archive on this side, tar in WSL.
#   sh dev/k3-work/haiku/graph-judge/tree_from_git.sh REF /tmp/k3-haiku-judge-REF/tree
# DEST is a path inside WSL. The parts: lmx-dev, tools, tests, third_party, docs/spec and the two books of the grammar and of the
# semantics; nothing else (no site search index, no LMX_blog, no docs/short).
set -eu
[ $# -eq 2 ] || { echo "usage: tree_from_git.sh REF DEST_IN_WSL" >&2; exit 2; }
REF=$1
DEST=$2
git archive "$REF" lmx-dev tools tests third_party docs/spec html/LMX_grammar.en.md html/LMX_semantics.en.md \
    | wsl.exe -d Ubuntu --exec sh -c "rm -rf '$DEST' && mkdir -p '$DEST' && tar x -C '$DEST'"
echo "tree of $(git rev-parse --short "$REF") at $DEST"
