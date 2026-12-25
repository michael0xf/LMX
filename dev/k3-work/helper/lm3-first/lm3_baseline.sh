#!/bin/sh
# The Python baseline for the LM3 trial: the outputs of the four runs kept, the byte change of fix, and the time of the
# interpreter's start apart from the whole run. Files are only written, nothing is removed.
set -u
B=/tmp/k3-helper-lm3-183036
R=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first
mkdir -p "$R/baseline" || exit 1
cp "$B/out/python-clean.out" "$B/out/python-stale.out" "$B/out/python-fix.out" "$B/out/python-after-fix.out" "$R/baseline/" || exit 1
diff -u "$B/stale/docs/spec/ARCHIVE_MANIFEST.json" "$B/stale-py-fixed/docs/spec/ARCHIVE_MANIFEST.json" > "$R/baseline/fix.diff"
echo "fix.diff: $(wc -l < "$R/baseline/fix.diff") lines"
for i in 1 2 3 4 5; do
  s=$(date +%s%N); python3 -B -c pass; e=$(date +%s%N)
  echo "start $i: $(( (e - s) / 1000000 )) ms"
done
for i in 1 2 3; do
  s=$(date +%s%N); python3 -B "$R/reference_python.py" "$B/clean" > /dev/null; e=$(date +%s%N)
  echo "whole run on the clean tree $i: $(( (e - s) / 1000000 )) ms"
done
