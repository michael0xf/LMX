#!/bin/sh
# commander_linux.sh (haiku, 24 December 2026; mac-sonnet's check of the LMX Commander example over the http package, the Linux part).
# The commands are mac-sonnet's, run from the root of the checkout in WSL (the tool of this machine, the pinned TinyCC for Linux); the build's
# folder /tmp/commander-linux is new. Exit: the build's exit, then the check's exit.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 2
OUT=/tmp/commander-linux
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 2; }
CC="$HOME/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc -B$HOME/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc" \
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 \
MODULES="docs/com.mtk.map/lmx_commander/document.lm2 docs/com.mtk.map/lmx_commander/list.lm2 docs/com.mtk.map/lmx_commander/examples/article.lm2 docs/com.mtk.map/lmx_commander/examples/service.lm2 docs/com.mtk.map/lmx_commander/examples/demo.lm2" \
PROGRAM=docs/com.mtk.map/lmx_commander/examples/program.lm2 \
sh docs/com.mtk.map/http/app/check/build.sh /home/mtk/k3-tool/lmx "$OUT" > /tmp/commander-linux.build.log 2>&1
BUILD=$?
echo "linux build exit $BUILD"
tail -n 4 /tmp/commander-linux.build.log | cut -c1-240
[ "$BUILD" = 0 ] || exit "$BUILD"
python3 -B docs/com.mtk.map/validation/temporary/commander_help.py "$OUT/product/lmx" > /tmp/commander-linux.check.log 2>&1
CHECK=$?
echo "linux check exit $CHECK"
tail -n 12 /tmp/commander-linux.check.log | cut -c1-240
exit "$CHECK"
