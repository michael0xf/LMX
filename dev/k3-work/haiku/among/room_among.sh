#!/bin/bash
# room_among.sh (haiku, 24 December 2026): the check of the among change (dev/k3-work/haiku/among). Two trees: base (the join195 kernel as it is now) and
# variant (the same, with the seven files of among/kernel-3). Each: its generations. Then the acceptance of a sample (every tenth case of the table, and
# the four of the first batch) by the tool of each generation; then compare_outputs.py case by case. New folders only; nothing is removed.
set -u
A=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/among
SNAP=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/j195-snap3/lmx-dev/kernel-3
R=/tmp/k3-haiku-base195
B=/tmp/k3-haiku-among-base2
V=/tmp/k3-haiku-among-var2
if [ ! -f "$B/lmx-dev/kernel-3/kernel/walk.lm2" ]; then
  mkdir -p "$B/lmx-dev" || exit 2
  for d in .k3-work docs seed third_party tools; do cp -a "$R/$d" "$B/" || exit 2; done
  cp -a "$SNAP" "$B/lmx-dev/kernel-3" || exit 2
  echo "base tree: kernel $(ls "$B/lmx-dev/kernel-3/kernel" | wc -l) files, tests $(ls "$B/lmx-dev/kernel-3/tests" | wc -l) files"
fi
if [ ! -f "$V/lmx-dev/kernel-3/kernel/walk.lm2" ]; then
  cp -a "$B" "$V" || exit 2
  for f in kernel/builder.lm2 kernel/interpreter_post.lm2 kernel/operations.lm2 kernel/unit.lm2 kernel/unit_declarations.lm2 kernel/walk.lm2 tests/walk_check.lm2; do
    cp "$A/kernel-3/$f" "$V/lmx-dev/kernel-3/$f" || exit 2
  done
  echo "variant tree: files that differ from base: $(diff -rq "$B/lmx-dev/kernel-3" "$V/lmx-dev/kernel-3" | wc -l)"
fi
G1=/tmp/k3-haiku-gen-among-base2
G2=/tmp/k3-haiku-gen-among-var2
if [ ! -d "$G1" ]; then sh "$B/tools/lmx_dev/generations_wsl.sh" "$B" "$G1"; rc=$?; echo "BASE-GEN-END $(date +%H:%M:%S) exit $rc"; fi
if [ ! -d "$G2" ]; then sh "$V/tools/lmx_dev/generations_wsl.sh" "$V" "$G2"; rc=$?; echo "VAR-GEN-END $(date +%H:%M:%S) exit $rc"; fi
TABLE="$B/tools/lmx_dev/acceptance_cases.tsv"
awk -F'\t' '$1 !~ /^#/ && NF >= 4 {n++; if (n % 10 == 1) print $1}' "$TABLE" > "$A/sample-cases.txt"
for c in walk_check physical parser_set pair; do grep -qx "$c" "$A/sample-cases.txt" || echo "$c" >> "$A/sample-cases.txt"; done
echo "sample: $(wc -l < "$A/sample-cases.txt") cases"
CASES=$(cat "$A/sample-cases.txt")
OB=/tmp/k3-haiku-among-acc-base
OV=/tmp/k3-haiku-among-acc-var
if [ ! -d "$OB" ]; then bash "$B/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$B" "$G1/b/3/lmx" "$OB" --jobs 3 $CASES > /tmp/k3-haiku-among-acc-base.log 2>&1; rc=$?; echo "ACC-BASE-END $(date +%H:%M:%S) exit $rc"; fi
if [ ! -d "$OV" ]; then bash "$V/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$V" "$G2/b/3/lmx" "$OV" --jobs 3 $CASES > /tmp/k3-haiku-among-acc-var.log 2>&1; rc=$?; echo "ACC-VAR-END $(date +%H:%M:%S) exit $rc"; fi
python3 -I -B "$A/compare_outputs.py" "$OB" "$OV" "$A/RESULTS-sample.tsv"
echo "AMONG-END $(date +%H:%M:%S)"
