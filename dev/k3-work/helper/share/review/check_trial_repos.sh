#!/bin/sh
# Reviewer's read-only look at the trial's own remotes and checkouts (no change is made): which files main holds after a
# situation, and whether a committed binary is byte-equal to the disk file. Only git cat-file, ls-tree and cmp are run.
set -u
W=/tmp/share-trial-helper/final
for id in S02-F S07-P S10-P1 S10-P2 S21-P S17-P; do
  echo "== $id: main files"
  git -c core.quotePath=false --git-dir="$W/runs/$id/remote.git" ls-tree -r --name-only main | grep -v '^tools/' | tr '\n' ' '
  echo
done
for id in S20-F S20-P; do
  f=dev/k3-work/testa/data.bin
  if git --git-dir="$W/runs/$id/remote.git" cat-file blob "main:$f" > /tmp/share-trial-review/blob-$id.bin 2>/dev/null \
     && cmp -s /tmp/share-trial-review/blob-$id.bin "$W/runs/$id/a/$f"; then
    echo "== $id: main's blob is byte-equal to the disk file ($(wc -c < "$W/runs/$id/a/$f") bytes)"
  else
    echo "== $id: NOT byte-equal or missing"
  fi
done
