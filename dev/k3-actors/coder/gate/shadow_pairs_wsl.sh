#!/bin/sh
# The walk before and after a change, on the SAME small list of modules: the shadow's program compiled from the C of the
# translation before the change and from the C after it, run on one list, and the two outputs compared whole (the values
# the lines B print for places included). Then the after-binary once more on the list with the two modules that are new in
# the tree after the change, to show that those values move when the tree grows and the walk does not.
# Usage (inside the VM):
#   sh shadow_pairs_wsl.sh <before output.c> <after output.c> <test root> <out folder> [<new modules, `;`-joined>]
set -u
if [ $# -lt 4 ]; then
    echo "usage: shadow_pairs_wsl.sh <before.c> <after.c> <test root> <out folder> [<new modules>]" >&2
    exit 2
fi
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
LIST="lmx-dev/kernel-3/kernel/admission.lm2;lmx-dev/kernel-3/kernel/arena.lm2;lmx-dev/kernel-3/kernel/arrays.lm2"
B="$4/before.bin"
A="$4/after.bin"
mkdir -p "$4"
cd /tmp
for side in before after; do
    if [ $side = before ]; then SRC="$1"; OUT="$B"; else SRC="$2"; OUT="$A"; fi
    ulimit -v 2097152
    timeout 300 "$TCC" -o "$OUT" "$SRC" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -pthread "$ATOMIC" 2> "$4/$side.cc.log"
    echo "compile $side exit $?"
done
run() {
    ulimit -v 2097152
    LMX_KERNEL_TEST_ROOT="$3" LMX_KERNEL_TEST_MODULES="$2" timeout 300 "$1" > "$4" 2>&1
    echo "run exit $? ($(wc -l < "$4") lines)"
}
run "$B" "$LIST" "$3" "$4/before.out"
run "$A" "$LIST" "$3" "$4/after.out"
if cmp -s "$4/before.out" "$4/after.out"; then
    echo "the SAME list, before and after: IDENTICAL line for line"
else
    echo "the SAME list, before and after: DIFFERENT"
    diff "$4/before.out" "$4/after.out" | head -6 | cut -c1-220
fi
if [ -n "${5:-}" ]; then
    run "$A" "$LIST;$5" "$3" "$4/after-more.out"
    echo "with the new modules in the tree, the after-binary against itself on the small list: $(diff "$4/after.out" "$4/after-more.out" | grep -c '^[<>]') lines of difference"
    diff "$4/after.out" "$4/after-more.out" | head -4 | cut -c1-220
fi
