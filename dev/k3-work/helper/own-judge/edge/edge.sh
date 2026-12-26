#!/bin/sh
# helper, 25 December 2026: the edge cases of the own judge against the shell, each a small folder in /tmp/oj-edge, run by the harness
# own_judge_check.sh. The expected outcomes are written before the run: phantom FAIL (the shell's unmatched glob), unreadable FAIL (the shell counts
# an unreadable product as own), numeric FAIL (awk compares 01 and 1 as numbers), emptyres OK, longwords OK (a words text of 600 bytes).
P=/tmp/lm3-tools/own/lmx
R=/mnt/c/Nyasha_Planet/LMX
E=/tmp/oj-edge
O=/tmp/oj-edge-out
rm -rf "$E" "$O"
mkdir -p "$E" "$O"
echo "uid: $(id -u)"
# 1 phantom: results, and no product directory at all
mkdir -p "$E/phantom"
printf 'x\tPASS\t0\n' > "$E/phantom/results.tsv"
printf '# only a comment\n' > "$E/phantom.cases.tsv"
# 2 an unreadable product file (chmod 000; skipped when the user is root)
mkdir -p "$E/unreadable/unr/product"
: > "$E/unreadable/unr/product/lmx.c"
chmod 000 "$E/unreadable/unr/product/lmx.c"
printf 'unr\tPASS\t0\n' > "$E/unreadable/results.tsv"
printf 'unr\tunr.lm2\tU\\run\t0\town:\n' > "$E/unreadable.cases.tsv"
# 3 a numeric-looking name: the folder 01 and a row named 1
mkdir -p "$E/numeric/01/product"
: > "$E/numeric/01/product/lmx.c"
printf '1\tPASS\t0\n' > "$E/numeric/results.tsv"
printf '01\t01.lm2\tN\\run\t0\town:\n' > "$E/numeric.cases.tsv"
# 4 an empty results.tsv with one product
mkdir -p "$E/emptyres/one/product"
: > "$E/emptyres/one/product/lmx.c"
: > "$E/emptyres/results.tsv"
printf 'one\tone.lm2\tO\\run\t0\town:\n' > "$E/emptyres.cases.tsv"
# 5 a words text of 600 bytes (the shell has no limit)
W=$(awk 'BEGIN { for (i = 0; i < 600; i++) printf "A" }')
mkdir -p "$E/longwords/w/product"
: > "$E/longwords/w/product/lmx.c"
printf '%s\n' "$W" > "$E/longwords/w/run.err"
printf 'w\tPASS\t0\n' > "$E/longwords/results.tsv"
printf 'w\tw.lm2\tW\\run\t0\town: says=%s\n' "$W" > "$E/longwords.cases.tsv"
for c in phantom unreadable numeric emptyres longwords; do
    sh "$R/tools/lm3/own_judge_check.sh" "$P" "$E/$c" "$E/$c.cases.tsv" "$O/$c" > "$O/$c.txt" 2>&1
    echo "$c: harness exit $?" >> "$O/$c.txt"
done
# the unreadable file is restored so that the folder can be removed later
chmod 644 "$E/unreadable/unr/product/lmx.c" 2>/dev/null
echo "edge done" > "$O/done.txt"
