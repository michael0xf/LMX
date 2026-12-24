#!/bin/sh
# helper, 24 December 2026: the walk change (the word of a step is the input of state_step_modified_to_int, not asked again) checked by
# translation. The stand tool (generation 1, /home/mtk/k3-tool/lmx) translates the kernel of two trees from the same base commit
# (e4e8f102, its kernel-3 folder): base (as is) and mod (walk.lm2 from dev/k3-work/helper/ask-word). The mod product is built by TinyCC with the
# generations' flags, and the two products' C are compared by definitions (cmp_defs2.py).
set -u
R=/tmp/k3-helper-askword
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
STAND=/home/mtk/k3-tool/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
CMP=/tmp/k3-helper-final/cmp_defs2.py
RES=$R/result.txt
rm -rf "$R/base" "$R/mod" "$R/out-base" "$R/out-mod"
rm -f "$RES"
mkdir -p "$R/base" "$R/mod"
tar -x -f "$H/run/ask-word/main-e4e8.tar" -C "$R/base" || exit 2
cp -r "$R/base/lmx-dev" "$R/mod/"
cp "$H/ask-word/kernel-3/kernel/walk.lm2" "$R/mod/lmx-dev/kernel-3/kernel/walk.lm2" || exit 2
for T in base mod; do
    mkdir -p "$R/out-$T"
    K=$R/$T/lmx-dev/kernel-3
    "$STAND" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$R/out-$T" > "$R/out-$T/translate.out" 2>&1
    echo "$T: translate exit $?; C $(wc -c < "$R/out-$T/lmx.c" 2>/dev/null) bytes; writer line: $(sed -n 2p "$R/out-$T/lmx.c" 2>/dev/null | cut -c1-70)" >> "$RES"
done
if [ -f "$R/out-mod/lmx.c" ]; then
    "$TCC" -B"$TCC_LIBDIR" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 \
        -o "$R/out-mod/lmx" "$R/out-mod/lmx.c" "$ATOMIC" -lm > "$R/out-mod/compile.out" 2>&1
    echo "mod product built by TinyCC: exit $? (warnings $(grep -c warning "$R/out-mod/compile.out"))" >> "$RES"
fi
if [ -f "$R/out-base/lmx.c" ] && [ -f "$R/out-mod/lmx.c" ]; then
    echo "== base against mod, definitions:" >> "$RES"
    python3 -B "$CMP" "$R/out-base/lmx.c" "$R/out-mod/lmx.c" >> "$RES" 2>&1
fi
echo "askword-check done" >> "$RES"
