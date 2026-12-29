#!/bin/sh
# build_checkers.sh (haiku, 28 December 2026; Opus's order of 28 December: the released reader is the service's pinned checker, rebuilt
# from the seed at 11:13 on 28 December, whose reader is that of be5e0b91d; only the patched checker is built here).
# The native kernel-3 syntax checker (SyntaxCheck\run, lmx-dev/kernel-3/tests/syntax_check.lm2) is built by the service's own shell phase
# (tools/lmx_dev/syntax_build_wsl.sh: the tool translates, the pinned TinyCC builds) from the tree with the fence patch
# (/tmp/k3-haiku-fence-gen2/tree, the corrected patch). Then the 158 sample files named in paths.txt are read by both checkers, one start
# each: the service's pinned binary (its SHA-256 as the pin records it) and the patched one. Results: released.out and patched.out.
# Run through the WSL room: ROOM_WHO=haiku bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/haiku/samples/build_checkers.sh
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/samples
CASES=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/samples/cases
PINNED=/opt/apps/lmx-syntax/syntax_check_kernel3
PINNED_SHA=33489f70aee16e028cf2497d8ae90b90d6e16c31419a9284aa7956db8cad885b
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
SRC=/tmp/k3-haiku-fence-gen4/tree/lmx-dev/kernel-3
D=/tmp/k3-haiku-syntax/patched
rm -rf "$D"
mkdir -p "$D/req" || exit 2
test -f "$SRC/tests/syntax_check.lm2" || { echo "no syntax_check.lm2 in $SRC"; exit 2; }
{
    echo "request_id=$(cat /proc/sys/kernel/random/uuid | tr -d '-')"
    echo "source_commit=patched"
    echo "binary=$D/syntax_check_kernel3"
    echo "sources=$SRC"
    echo "seed="
    echo "tool=/home/mtk/k3-tool/lmx"
    echo "tcc=$TCC"
    echo "tcc_sha256=fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89"
    echo "tcc_libdir=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc"
    echo "libatomic=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0"
    echo "libatomic_sha256=d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36"
    echo "cflags=-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
    echo "ldflags=-pthread"
} > "$D/req/request.env"
sh /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/syntax_build_wsl.sh "$D/req" > "$D/build.log" 2>&1
echo "patched: build exit $?; binary: $(ls -l "$D/syntax_check_kernel3" 2>/dev/null | cut -c1-80)"
tail -n 2 "$D/build.log" 2>/dev/null | cut -c1-200
sh "$HERE/run_cases.sh" "$PINNED" "$CASES/paths.txt" "$CASES/released.out" "$PINNED_SHA"
if test -x "$D/syntax_check_kernel3"; then
    sh "$HERE/run_cases.sh" "$D/syntax_check_kernel3" "$CASES/paths.txt" "$CASES/patched.out" "$(sha256sum "$D/syntax_check_kernel3" | cut -d' ' -f1)"
fi
echo "runs done"
