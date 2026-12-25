#!/bin/sh
# run-many.sh CASE NAME... (helper, 25 December 2026): runs run.sh for each probe NAME in turn, inside ONE room run, so the probes take one
# place of the room together (each probe is still its own runner process, with its own outputs beside its text).
C=${1:?the case folder, under /tmp}
shift
[ $# -ge 1 ] || { echo "usage: run-many.sh CASE NAME..." >&2; exit 2; }
for n in "$@"; do
    echo "===== probe $n ====="
    sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first/probes/b/run.sh "$C" "$n"
done
