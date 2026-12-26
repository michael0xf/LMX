#!/bin/sh
# The measures of the rebuilt after product (the one script of 222, with the free of the asked-calls table in its one cleaning): wait for its
# generations (join_full.sh log in build/mac-haiku/join221a/after2.out), then the R10 rows and the two meters (check_r10.sh), the leak blocks and
# the peak memory of the two meters (measure222.sh), then the fifty neighbours (neighbours222.sh). Each run goes through the memory window.
#   sh dev/k3-work/mac-haiku/leak222/chain-after2.sh > build/mac-haiku/join221a/chain2.out 2>&1 &
set -u
B=build/mac-haiku/join221a
D=dev/k3-work/mac-haiku/leak222
log() { echo "$(date '+%H:%M:%S') $*"; }
n=0
until grep -q 'generations exit' "$B/after2.out" 2>/dev/null; do
    n=$((n + 1))
    [ "$n" -gt 1200 ] && { log "the generations are still running after 20 hours: stop"; exit 3; }
    sleep 60
done
log "generations of the rebuilt after product finished: $(grep 'generations exit' "$B/after2.out")"
grep -q 'GENERATIONS EQUAL' "$B/after/gen/verdict.txt" 2>/dev/null || { log "the generations are not equal (or failed): stop"; tail -n 3 "$B/after/gen/verdict.txt" 2>/dev/null; exit 2; }
log "generations: equal"
K="$B/after/root/lmx-dev/kernel-3"
T="$B/after/gen/b/3/lmx"
log "R10 rows of the rebuilt after product"
sh "$D/check_r10.sh" "$K" "$T" "$B/after2-r10"
for m in 200 2000; do
    log "leaks and peak of the meter $m, rebuilt after"
    sh "$D/measure222.sh" "$B/after2-r10-meter$m/o/lmx" "$B/after2-meter$m"
done
log "the fifty neighbours of the rebuilt after product"
sh "$D/neighbours222.sh" "$B/after" "$B/after2-acc"
log "neighbours exit: $?"
log "chain done"
