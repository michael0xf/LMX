#!/bin/sh
# helper, 26 December 2026: one trial case, built and run the way tools/lmx_dev/acceptance_by_tool_wsl.sh (one.sh) builds and runs
# a case: prepare_case.sh, the tool (coder's generation-2 binary, read only: it is run, never written), the pinned TinyCC, then the
# product. The out folder is /tmp/share-trial-helper/cases/NAME: the acceptance driver refuses any out folder but /tmp/k3-coder-*.
# Usage (in WSL, through room_wsl.sh):  sh build_case.sh NAME SOURCE.lm2 ENTRY PACKAGES
#   ENTRY writes @ for the backslash (Probe0@run is Probe0\run); PACKAGES is a list of names, or - for none.
# The packages are the folders of PKGDIR (/tmp/share-trial-helper/libs: symlinks to dev/k3-work/helper/process and share).
set -u
NAME=$1; SRC=$2; ENTRY=$(printf '%s' "$3" | tr '@' '\\'); PKGS=$4
[ "$PKGS" = - ] && PKGS=
# The tool and its kernel: coder's generation-2 binary and tree (E) when they stand; else K3_TOOL and K3_KERNEL name another pair
# (helper, 26 December: /tmp/k3-coder-ew was gone; the pair is /home/mtk/k3-tool/lmx at commit 18faae8e5, its kernel-3 by git archive).
E=/tmp/k3-coder-ew
TOOL=${K3_TOOL:-$E/gens/b/3/lmx}
KERNEL3=${K3_KERNEL:-$E/tree/lmx-dev/kernel-3}
HERE=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
PKGDIR=/tmp/share-trial-helper/libs
W=/tmp/share-trial-helper/cases/$NAME
for f in "$TOOL" "$TCC" "$ATOMIC" "$SRC"; do [ -e "$f" ] || { echo "missing: $f"; exit 2; }; done
mkdir -p "$PKGDIR" || exit 2
[ -e "$PKGDIR/process" ] || ln -s /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/process "$PKGDIR/process" || exit 2
[ -e "$PKGDIR/share" ] || ln -s /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/share "$PKGDIR/share" || exit 2
rm -rf "$W" && mkdir -p "$W/product" || exit 2
echo "=== case $NAME: tool sha256 $(sha256sum "$TOOL" | cut -c1-16), entry $ENTRY, packages [$PKGS], source $SRC"

LMX_PACKAGES=$PKGDIR LMX_CASE_PACKAGES="$PKGS" sh "$HERE/prepare_case.sh" "$KERNEL3" "$W/sources" "$SRC" "$ENTRY" > "$W/prepare.out" 2>&1
pc=$?
echo "prepare exit $pc"; head -n 6 "$W/prepare.out" | cut -c1-240
[ "$pc" = 0 ] || exit 2

cd "$W" && ( ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err" )
tc=$?
echo "tool exit $tc"
cat "$W/tool.out" "$W/tool.err" 2>/dev/null | grep -v '^[[:space:]]*$' | head -n 12 | cut -c1-300
[ "$tc" = 0 ] && [ -f "$W/product/lmx.c" ] || { echo "REFUSED by the tool: exit $tc"; exit 3; }

. "$HERE/target_row.sh"
. "$HERE/packages.sh"
lmx_target "$W/product/lmx.build" "$ATOMIC"
packages_apply "$W/sources.packages"
( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$W/product/lmx" "$W/product/lmx.c" $LMX_CSOURCES $LIBS > "$W/compile.out" 2>&1 )
bc=$?
echo "compile exit $bc (warnings: $(grep -c -i warning "$W/compile.out" 2>/dev/null))"
[ "$bc" = 0 ] || { head -n 12 "$W/compile.out" | cut -c1-300; echo "REFUSED by TinyCC"; exit 4; }

mkdir -p "$W/run" && cd "$W/run" && ( ulimit -v $((1212 * 1024)) && exec timeout 120 "$W/product/lmx" > "$W/run.out" 2> "$W/run.err" )
rc=$?
echo "run exit $rc"
echo "--- run.out"; head -n 40 "$W/run.out" | cut -c1-300
echo "--- run.err"; head -n 20 "$W/run.err" | cut -c1-300
exit 0
