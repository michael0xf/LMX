#!/bin/sh
# rebase.sh (speed, 23 December 2026), in the checkout:  sh dev/k3-work/speed/rebase.sh
# Lays each file of my folder onto HEAD by a three-way merge from BASE; a file equal to main's leaves the folder; BASE becomes HEAD.
set -u
H=$(git rev-parse HEAD)
B=$(cat dev/k3-work/speed/BASE)
T=$(mktemp -d)
for f in $(cd dev/k3-work/speed && find kernel-3 -type f); do
    m=lmx-dev/$f
    git show $B:$m > $T/base 2>/dev/null || : > $T/base
    git show $H:$m > $T/theirs
    cp dev/k3-work/speed/$f $T/ours
    git merge-file -q $T/ours $T/base $T/theirs
    c=$?
    if [ $c -ge 128 ]; then echo "$f: the merge failed ($c), left as it is"; continue; fi
    cp $T/ours dev/k3-work/speed/$f
    over=$(diff $T/theirs $T/ours | grep -c '^[<>]')
    echo "$f: conflicts $c, over main $over lines"
    [ $over = 0 ] && rm dev/k3-work/speed/$f && echo "  as main: removed"
done
echo $H > dev/k3-work/speed/BASE
