#!/bin/sh
# The measures of the 222 set over the true base (join221 of 8b3d2dcbf3 with aimed-last of 6772080dcb; the after product adds the 222 script):
# wait for both generations (join_full.sh), then, for each product, the R10 rows and the two meters (check_r10.sh), the leak blocks and the
# peak memory of the two meters (measure222.sh); then the fifty neighbours of the after product (neighbours222.sh). Each run goes through the
# memory window. Logs go to stdout; run it from the root of the checkout, in the background:
#   sh dev/k3-work/mac-haiku/leak222/chain222.sh > build/mac-haiku/join221a/chain.out 2>&1 &
set -u
B=build/mac-haiku/join221a
D=dev/k3-work/mac-haiku/leak222
log() { echo "$(date '+%H:%M:%S') $*"; }
n=0
until grep -q 'generations exit' "$B-plain.out" 2>/dev/null && grep -q 'generations exit' "$B-after.out" 2>/dev/null; do
    n=$((n + 1))
    [ "$n" -gt 1200 ] && { log "the generations are still running after 20 hours: stop"; exit 3; }
    sleep 60
done
log "both generations finished"
for p in plain after; do
    grep -q 'GENERATIONS EQUAL' "$B/$p/gen/verdict.txt" 2>/dev/null || { log "the generations of $p are not equal (or failed): stop"; cat "$B/$p/gen/verdict.txt" 2>/dev/null | tail -n 3; exit 2; }
    log "generations of $p: equal"
done
for p in plain after; do
    K="$B/$p/root/lmx-dev/kernel-3"
    T="$B/$p/gen/b/3/lmx"
    log "R10 rows of $p"
    sh "$D/check_r10.sh" "$K" "$T" "$B/$p-r10"
    for m in 200 2000; do
        log "leaks and peak of the meter $m, $p"
        sh "$D/measure222.sh" "$B/$p-r10-meter$m/o/lmx" "$B/$p-meter$m"
    done
done
log "the fifty neighbours of the after product"
sh "$D/neighbours222.sh" "$B/after" "$B/after-acc"
log "neighbours exit: $?"
log "chain done"
