#!/bin/bash
# probe_pair_j231a_own.sh (haiku, 28 December 2026): the pair test with the j231a tool on the j231a source tree of Opus's run
# (/tmp/k3-tree-opus-j231a, copied here so that nothing is written into it): the kernel of j231a, the corpus of 230 (identical to graph1's).
set -u
SRC=/tmp/k3-tree-opus-j231a
DST=/tmp/k3-haiku-j231a-tree
rm -rf "$DST" && cp -a "$SRC" "$DST" || exit 2
exec bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/row-run/row_run.sh "$DST" /tmp/k3-coder-fast-j231a/generations/b/3/lmx pair.lm2 'Pair\run' /tmp/k3-coder-haiku-pair-j231a-own
