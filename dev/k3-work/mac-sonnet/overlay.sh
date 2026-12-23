#!/bin/sh
# Lays build/mac-sonnet/overlay: the checkout's tools/ and lmx-dev/kernel-3 as symbolic links, with the files of this folder over them, so that the service's code and the
# calls producer run before they are merged. Run from the root of the checkout; remove the overlay when its output is read:  rm -rf build/mac-sonnet/overlay
set -eu
R=$(pwd)
M=$R/dev/k3-work/mac-sonnet
O=$R/build/mac-sonnet/overlay
[ -d "$R/lmx-dev/kernel-3" ] && [ ! -e "$O" ] || { echo "run from the root of the checkout, with no overlay there" >&2; exit 2; }
mkdir -p "$O/tools/lmx_dev" "$O/lmx-dev/kernel-3/kernel" "$O/lmx-dev/kernel-3/tests" "$O/build/lmx_dev"
ln -s "$R/seed" "$O/seed"
for f in "$R"/tools/*; do [ "${f##*/}" = lmx_dev ] || ln -s "$f" "$O/tools/"; done
for f in "$R"/tools/lmx_dev/*; do ln -s "$f" "$O/tools/lmx_dev/"; done
for n in catalogue graph_tools server; do ln -sfn "$M/tools/lmx_dev/$n.py" "$O/tools/lmx_dev/$n.py"; done
for f in "$R"/lmx-dev/kernel-3/kernel/*.lm2; do ln -s "$f" "$O/lmx-dev/kernel-3/kernel/"; done
for f in "$M"/kernel-3/kernel/*.lm2; do [ ! -e "$f" ] || ln -sfn "$f" "$O/lmx-dev/kernel-3/kernel/${f##*/}"; done
ln -s "$R/lmx-dev/kernel-3/recipe.lm2" "$R/lmx-dev/kernel-3/tool-program.lm2" "$O/lmx-dev/kernel-3/"
ln -s "$R/lmx-dev/kernel-3/tests/catalogue_rows.lm2" "$O/lmx-dev/kernel-3/tests/"
# a real file: a scope of catalogue_build must lie inside the root it is asked in
cp "$M/kernel-3/tests/catalogue_calls.lm2" "$O/lmx-dev/kernel-3/tests/"
