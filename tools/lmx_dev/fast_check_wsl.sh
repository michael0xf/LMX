#!/bin/bash
# tools/lmx_dev/fast_check_wsl.sh — the quick proof of a change of the kernel, without the bootstrap: a generation 2 that stands already (TOOL, the folder
# that holds lmx and its text lmx.lmx) translates the changed sources (product 1), product 1 translates them (product 2), product 2 once more (product 3).
# The fixed point is product 2 = product 3, the C and the text. Product 1 = product 2 too where the change does not alter what the translator writes.
# Then, where cases are named, or `all`, the acceptance by product 2 (acceptance_by_tool_wsl.sh). About two minutes and 200 MiB without cases.
# It is for the daily loop; the lead's check before a publication is the full one.
# It runs INSIDE WSL Ubuntu, detached; one line `started`, then the log.
# Usage: bash fast_check_wsl.sh NAME CHECKOUT [TOOL] [all | <case> …]     TOOL: /home/mtk/k3-tool where it is not named or is `-`
# Out: /tmp/k3-coder-fast-NAME (new; delete it when it is read); the log is /tmp/k3-coder-fast-NAME/log, its last line FAST-DONE.
NAME="${1:-}"; T="${2:-}"; TOOL="${3:-}"; [ -z "$TOOL" ] || [ "$TOOL" = - ] && TOOL=/home/mtk/k3-tool; F=/tmp/k3-coder-fast-$NAME; K=$T/lmx-dev/kernel-3
[ -n "$NAME" ] && [ -d "$K/kernel" ] && [ -x "$TOOL/lmx" ] && [ -f "$TOOL/lmx.lmx" ] || { sed -n '9,10p' "$0"; exit 2; }
if [ "${FAST_GO:-}" != 1 ]; then
    free=$(free -m | awk 'NR == 2 { print $7 }'); [ "$free" -ge 900 ] || { echo "not started: $free MiB available, 900 are needed"; exit 2; }
    mkdir "$F" "$F/p0" "$F/p1" "$F/p2" "$F/p3" || exit 2
    cp "$TOOL/lmx" "$TOOL/lmx.lmx" "$F/p0/" || exit 2
    FAST_GO=1 setsid nohup bash "$0" "$@" > "$F/log" 2>&1 < /dev/null &
    sleep 0.3; echo "started: $F/log"; exit 0
fi
[ "$#" -gt 3 ] && shift 3 || set --
TC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr; ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; start=$(date +%s)
stop() { echo "$1"; echo FAST-DONE; exit 1; }
for i in 1 2 3; do
    p=$((i - 1))
    [ "$i" = 1 ] || "$TC/bin/tcc" -B"$TC/lib/x86_64-linux-gnu/tcc" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$F/p$p/lmx" "$F/p$p/lmx.c" "$ATOMIC" -pthread || stop "product $p is not compiled"
    ( ulimit -v 4000000; /usr/bin/time -f "product $i: %e s %M KB" timeout 900 "$F/p$p/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$F/p$i" ) || stop "product $i is not written (above: what the tool said)"
done
cmp "$F/p2/lmx.c" "$F/p3/lmx.c" && cmp "$F/p2/lmx.lmx" "$F/p3/lmx.lmx" || stop "NO FIXED POINT: products 2 and 3 differ"
echo "FIXED POINT: C $(sha256sum < "$F/p2/lmx.c" | cut -c1-12), text $(sha256sum < "$F/p2/lmx.lmx" | cut -c1-12)"
cmp -s "$F/p1/lmx.c" "$F/p2/lmx.c" && echo "product 1 = product 2" || echo "product 1 differs from product 2: the change alters what the translator writes"
echo "the products: $(($(date +%s) - start)) s"
if [ "$#" -gt 0 ]; then
    [ "$1" = all ] && shift
    bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$F/p2/lmx" "$F/acceptance" --jobs 3 "$@" 2>&1 | cut -c1-240
    echo "all of it: $(($(date +%s) - start)) s"
fi
echo FAST-DONE
