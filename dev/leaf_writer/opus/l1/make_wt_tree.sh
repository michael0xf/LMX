#!/bin/bash
# coder, 2026-12-04: the overlay tree of a WORKING-TREE candidate -- the tree-laying part of start_pf_s5.sh for
# sources that are not committed yet (a patch under test), from one checkout, with the same layers in the same order:
#   bash make_wt_tree.sh OUT_TREE [SOURCE_ROOT]
# SOURCE_ROOT defaults to the checkout this script sits in. Pass another checkout when the working copy lives on
# another host (on WSL: /mnt/c/Nyasha_Planet/LMX for the Windows working copy). The layers: tree1c, l1_3 of the three
# executors, pointer_forms of the three and their s5 folders, the same layers on both hosts (17.6: the Astra delivery
# merged into tree1c and the s5 layer; LW_EXTRA_OVERLAY stays as the escape hatch).
# start_pf_s5.sh itself takes only committed HEAD; a candidate of uncommitted files had to be laid by hand, and on
# 4 December 2026 three launches of the strings candidate stopped before the build: once without a fix (the file was
# copied into the tree, its manifest line was not), once without the Linux delivery (seven VERIFY-FAIL).
# Refuses an existing OUT_TREE. Exit: 2 usage, 3 a layer is missing, 4 the overlay, 5 the dedent check. Prints the
# digest of every layer's root files and of the files the Linux delivery shadows.
set -u
. "$(dirname "${BASH_SOURCE[0]}")/host.sh"   # R, LW_HOST, PYBIN
D=$R/dev/leaf_writer/opus/l1
OUT=${1:-}
SRC=${2:-$R}
[ -n "$OUT" ] && [ $# -le 2 ] || { echo "usage: bash make_wt_tree.sh OUT_TREE [SOURCE_ROOT]" >&2; exit 2; }
[ -e "$OUT" ] && { echo "the output tree exists: $OUT" >&2; exit 2; }
[ -f "$SRC/dev/leaf_writer/opus/l1/tree1c/inputs.sha256" ] || { echo "not a checkout: $SRC" >&2; exit 3; }
layers=("$SRC/dev/leaf_writer/opus/l1/tree1c" "$SRC/dev/leaf_writer/sonnet/l1_3" "$SRC/dev/leaf_writer/helper/l1_3" "$SRC/dev/leaf_writer/haiku/l1_3")
# pointer_forms of an executor holds working folders of its own beside src and tools; start_pf_s5.sh takes the two by
# git archive of committed HEAD. From a working copy they are copied into a private staging directory (overlay_tree.py
# refuses a file that is not in the manifest, and the working folders hold thousands).
STAGE=$(mktemp -d) || exit 3
trap 'rm -rf "$STAGE"' EXIT
for e in sonnet helper haiku; do
  if [ -d "$SRC/dev/pointer_forms/$e/src" ] || [ -d "$SRC/dev/pointer_forms/$e/tools" ]; then
    mkdir -p "$STAGE/pf-$e" || exit 3
    for part in src tools; do
      [ -d "$SRC/dev/pointer_forms/$e/$part" ] && cp -r "$SRC/dev/pointer_forms/$e/$part" "$STAGE/pf-$e/" || exit 3
    done
    layers+=("$STAGE/pf-$e")
  fi
done
for e in sonnet helper haiku; do
  [ -d "$SRC/dev/pointer_forms/$e/s5" ] && layers+=("$SRC/dev/pointer_forms/$e/s5")
done
# 17.6 (5 Dec 2026): the Astra delivery merged into the line (tree1c + the s5 layer), astra_port
# removed from the overlays; LW_EXTRA_OVERLAY stays as the escape hatch, empty by default.
for d in ${LW_EXTRA_OVERLAY:-}; do
  [ -d "$SRC/$d" ] || { echo "missing extra overlay: $SRC/$d" >&2; exit 3; }
  layers+=("$SRC/$d")
done
for layer in "${layers[@]}"; do
  [ -d "$layer" ] || { echo "missing layer: $layer" >&2; exit 3; }
  echo "layer $layer"
done
"$PYBIN" -I "$D/overlay_tree.py" "$SRC" "$SRC/dev/leaf_writer/opus/l1/tree1c" "$OUT" "${layers[@]:1}" || exit 4
"$PYBIN" -I "$D/check_dedent.py" --former-p0 $(find "$OUT" -name "*.lm2") || exit 5
echo "OVERLAY OK $OUT"
for f in src/l2src/lmx_graph.lm2 src/l2src/lmx_graph_run.lm2 src/l2src/lmx_walk_values.lm2 src/l2src/l2_graph_tool.lm2 \
         src/l2src/lmx_clock.lm2 src/l2src/lmx_manager_running.lm2 src/l2src/lmx_process_deadline.lm2 \
         src/l2src/lmx_platform.lm2 tools/build.lm2 tools/suite.lm2; do
  [ -f "$OUT/$f" ] && echo "$f $(sha256sum < "$OUT/$f" | cut -c1-16)"
done
