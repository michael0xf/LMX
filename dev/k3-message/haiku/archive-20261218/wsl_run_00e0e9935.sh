#!/usr/bin/env bash
# wsl_run_00e0e9935.sh TREE OUT [CASEFILE]
#
# The WSL run for the chain tip 00e0e9935 (Opus's list, 17 December). Run it from the root of a clean clone at that commit.
#   TREE  the clone root, clean; any HEAD: the commit under test is recorded in OUT/README.txt (the kernel changes after 00e0e9935).
#   OUT   the directory for every result; it is created and must lie outside the clone (and outside the clone's build/).
# Needs: bash, git, python3 with the lmx-dev service configuration (default TREE/build/lmx_dev/config.json, or
#        LMX_SERVICE_CONFIG=PATH), gcc with AddressSanitizer and UBSan. The check tool writes its own report folders under
#        the clone's build/ (generated output of the clone, which is disposable); the script copies what it needs into OUT.
#
# Parts:
#  1  the CASES of check_kernel_draft.py (all 74, or the names in the optional third argument, one per line), profile checked, target linux, data model lp64, one case per process;
#     each exit code goes to OUT/summary.tsv (part "cases").
#  2  lmx-dev/kernel-3/tests/watchdog_join.c linked with the C of ExecutorCheck\watchdog\run (the fixture's own link: -pthread and
#     the --wrap of create, join and free); it must print "watchdog join retry: PASS", which it does only with parser_joins == 1.
#  3  the two probes that are not CASES, translated by the batch route and compiled with the checked flags:
#     orphan_carry (must exit 0) and orphan_print_after_adopt (its ASan report is kept; it crashed on Windows).
#  4  the boundaries of thread.lm2 are part of the thread case: ThreadCheck\run calls boundaries() (thread.lm2:94), so part 1
#     covers them; no separate run.
CASEFILE=${3:-}
set -u
TREE=$(cd "$1" && pwd) || exit 2
OUT=$(mkdir -p "$2" && cd "$2" && pwd) || exit 2
cd "$TREE" || exit 2
HEAD_SHORT=$(git rev-parse --short=9 HEAD)
if [ -n "$(git status --porcelain)" ]; then echo "the tree is not clean" >&2; exit 2; fi
PY=${PYTHON:-python3}
CFG=${LMX_SERVICE_CONFIG:-$TREE/build/lmx_dev/config.json}
if [ ! -f "$CFG" ]; then echo "no service configuration: $CFG" >&2; exit 2; fi
DRIVER="$TREE/dev/k3-message/haiku/wsl_translate_entries.py"
CC=${CC:-gcc}
CHECKED="-std=c99 -O0 -g0 -fsanitize=address,undefined -fno-sanitize-recover=all -fno-omit-frame-pointer"
SUM="$OUT/summary.tsv"
printf 'part\tname\texit\tseconds\n' > "$SUM"
printf 'started %s\ntree %s\ncommit %s\n' "$(date -u +%FT%TZ)" "$TREE" "$HEAD_SHORT" > "$OUT/README.txt"

# 1  the 74 cases, one at a time
mkdir -p "$OUT/cases"
"$PY" -c "import sys; sys.path.insert(0, 'lmx-dev/bootstrap'); import check_kernel_draft as c; print('\n'.join(c.CASES))" > "$OUT/cases.txt" || exit 2
if [ -n "$CASEFILE" ]; then
  cp "$CASEFILE" "$OUT/cases.txt" || exit 2
  "$PY" -c "import sys; sys.path.insert(0, 'lmx-dev/bootstrap'); import check_kernel_draft as c; names=[l.strip() for l in open(sys.argv[1]) if l.strip()]; bad=[n for n in names if n not in c.CASES]; sys.exit(print('unknown case names:', bad) or 2) if bad else print(len(names), 'cases from', sys.argv[1])" "$OUT/cases.txt" || exit 2
fi
while IFS= read -r name; do
  [ -n "$name" ] || continue
  t0=$(date +%s)
  "$PY" lmx-dev/bootstrap/check_kernel_draft.py --tree-root lmx-dev/kernel-3 --config "$CFG" \
    --case "$name" --profile checked --target-os linux --data-model lp64 --timeout 900 \
    > "$OUT/cases/$name.log" 2>&1
  rc=$?
  printf 'cases\t%s\t%s\t%s\n' "$name" "$rc" "$(( $(date +%s) - t0 ))" >> "$SUM"
done < "$OUT/cases.txt"

# 2  watchdog_join.c with the emitted C of ExecutorCheck\watchdog\run
W="$OUT/watchdog"; mkdir -p "$W"
t0=$(date +%s)
"$PY" "$DRIVER" "$TREE" "$CFG" "$W" 'executor=ExecutorCheck\watchdog\run' > "$W/translate.log" 2>&1; trc=$?
if [ $trc -eq 0 ] && [ -f "$W/executor.c" ]; then
  "$CC" -std=c99 -O0 -g0 -pthread "$W/executor.c" "$TREE/lmx-dev/kernel-3/tests/watchdog_join.c" \
    -Wl,--wrap=pthread_create,--wrap=pthread_join,--wrap=free -o "$W/watchdog_join" > "$W/gcc.log" 2>&1; crc=$?
  if [ $crc -eq 0 ]; then "$W/watchdog_join" > "$W/run.out" 2>&1; rc=$?; else rc=-1; fi
else
  rc=-2
fi
printf 'watchdog\tjoin_retry_parser_joins_1\t%s\t%s\n' "$rc" "$(( $(date +%s) - t0 ))" >> "$SUM"

# 3  the two probes that are not CASES
for probe in orphan_carry:OrphanCarryCheck orphan_print_after_adopt:OrphanPrintAfterAdoptCheck; do
  name=${probe%%:*}; entry=${probe#*:}
  d="$OUT/probes/$name"; mkdir -p "$d"
  t0=$(date +%s)
  "$PY" "$DRIVER" "$TREE" "$CFG" "$d" "$name=${entry}\\run" > "$d/translate.log" 2>&1; trc=$?
  if [ $trc -eq 0 ] && [ -f "$d/$name.c" ]; then
    "$CC" $CHECKED "$d/$name.c" -o "$d/$name" > "$d/gcc.log" 2>&1; crc=$?
    if [ $crc -eq 0 ]; then "$d/$name" > "$d/run.out" 2> "$d/asan.txt"; rc=$?; else rc=-1; fi
  else
    rc=-2
  fi
  printf 'probe\t%s\t%s\t%s\n' "$name" "$rc" "$(( $(date +%s) - t0 ))" >> "$SUM"
done

echo "finished $(date -u +%FT%TZ)" >> "$OUT/README.txt"
cat "$SUM"
