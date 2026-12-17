#!/usr/bin/env bash
# wsl_run_tcc.sh TREE OUT [CASEFILE]
#
# The WSL run of the H chain (rewritten onto main 9cf30a89a) with the pinned TinyCC 0.9.27 (Jammy, LP64). No gcc, no ASan:
# every native is built with TinyCC, as the author ruled on 17 December.
#   TREE  the clone root, clean; the commit under test is recorded in OUT/README.txt.
#   OUT   the directory for every result; created outside the clone (and outside the clone's build/).
#   CASEFILE  optional: the case names, one per line (default: all CASES of check_kernel_draft.py).
# Needs: bash, git, python3 (PYTHON), the lmx-dev configuration (default TREE/build/lmx_dev/acceptance-source-config.json, or CFG=PATH),
#        the pinned TinyCC at TCC below.
#
# Parts:
#  1  the CASES of check_kernel_draft.py in ONE process (one analysis, one C program per case), profile fast (the default and the only profile TinyCC accepts);
#     each exit code goes to OUT/summary.tsv (part "cases").
#  2  NOT RUN: watchdog_join links with GNU ld --wrap, which TinyCC does not support (the checker refuses such a case with gnu-ld).
#  3  the two probes that are not CASES, orphan_carry and orphan_print_after_adopt (both must exit 0): translated by the batch
#     route, built with TinyCC using the checker's flags (-std=c99, the pthread TLS and libatomic defines, the atomic library at link).
CASEFILE=${3:-}
set -u
TREE=$(cd "$1" && pwd) || exit 2
OUT=$(mkdir -p "$2" && cd "$2" && pwd) || exit 2
cd "$TREE" || exit 2
HEAD_SHORT=$(git rev-parse --short=9 HEAD)
if [ -n "$(git status --porcelain)" ]; then echo "the tree is not clean" >&2; exit 2; fi
PY=${PYTHON:-python3}
CFG=${CFG:-$TREE/build/lmx_dev/acceptance-source-config.json}
if [ ! -f "$CFG" ]; then echo "no configuration: $CFG" >&2; exit 2; fi
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_SHA=fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89
TCCLIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
ATOMIC_SHA=d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36
DRIVER="$TREE/dev/k3-message/haiku/wsl_translate_entries.py"
TCC_VERSION=$("$TCC" -v 2>&1 | head -n 1)
case "$TCC_VERSION" in *0.9.27*) ;; *) echo "pinned TinyCC 0.9.27 expected, got: $TCC_VERSION" >&2; exit 2 ;; esac
SUM="$OUT/summary.tsv"
printf 'part\tname\texit\tseconds\n' > "$SUM"
printf 'started %s\ntree %s\ncommit %s\ncompiler %s\nnot run: watchdog_join (GNU ld --wrap is not supported by TinyCC)\n' \
  "$(date -u +%FT%TZ)" "$TREE" "$HEAD_SHORT" "$TCC_VERSION" > "$OUT/README.txt"

# 1  the cases in ONE checker process: one analysis of the tree, one C program per case (the batch route, --translation batch)
mkdir -p "$OUT/cases"
"$PY" -c "import sys; sys.path.insert(0, 'lmx-dev/bootstrap'); import check_kernel_draft as c; print('\n'.join(c.CASES))" > "$OUT/cases.txt" || exit 2
CASE_OPTS=--all-cases
if [ -n "$CASEFILE" ]; then
  cp "$CASEFILE" "$OUT/cases.txt" || exit 2
  "$PY" -c "import sys; sys.path.insert(0, 'lmx-dev/bootstrap'); import check_kernel_draft as c; names=[l.strip() for l in open(sys.argv[1]) if l.strip()]; bad=[n for n in names if n not in c.CASES]; sys.exit(print('unknown case names:', bad) or 2) if bad else print(len(names), 'cases from', sys.argv[1])" "$OUT/cases.txt" || exit 2
  CASE_OPTS=""
  while IFS= read -r name; do
    [ -n "$name" ] && CASE_OPTS="$CASE_OPTS --case $name"
  done < "$OUT/cases.txt"
fi
t0=$(date +%s)
"$PY" lmx-dev/bootstrap/check_kernel_draft.py --tree-root lmx-dev/kernel-3 --config "$CFG" $CASE_OPTS \
  --profile fast --require-compiler-family tcc --target-os linux --data-model lp64 \
  --cc "$TCC" --compiler-sha256 "$TCC_SHA" --compiler-arg=-B"$TCCLIB" \
  --atomic-library "$ATOMIC" --atomic-library-sha256 "$ATOMIC_SHA" \
  --cflag=-DLMX_USE_PTHREAD_TLS=1 --ldflag=-pthread --timeout 900 \
  > "$OUT/cases.log" 2>&1
rc=$?
printf 'cases\tone-process\t%s\t%s\n' "$rc" "$(( $(date +%s) - t0 ))" >> "$SUM"
REPORT=$(grep '^Report: ' "$OUT/cases.log" | tail -n 1 | sed 's/^Report: //')
if [ -n "$REPORT" ] && [ -f "$REPORT" ]; then
  cp "$REPORT" "$OUT/report.json"
  "$PY" - "$REPORT" "$SUM" <<'PYEOF' || echo "could not read the report of the cases" >&2
import json, sys
report = json.load(open(sys.argv[1], encoding="utf-8"))
with open(sys.argv[2], "a", encoding="utf-8") as out:
    for case in report.get("cases", []):
        out.write("cases\t%s\t%s\t-\n" % (case.get("case"), case.get("result")))
PYEOF
else
  echo "no report named in $OUT/cases.log" >&2
fi

# 3  the two probes that are not CASES
for probe in orphan_carry:OrphanCarryCheck orphan_print_after_adopt:OrphanPrintAfterAdoptCheck; do
  name=${probe%%:*}; entry=${probe#*:}
  d="$OUT/probes/$name"; mkdir -p "$d"
  t0=$(date +%s)
  "$PY" "$DRIVER" "$TREE" "$CFG" "$d" "$name=${entry}\\run" > "$d/translate.log" 2>&1; trc=$?
  if [ $trc -eq 0 ] && [ -f "$d/$name.c" ]; then
    "$TCC" -B"$TCCLIB" -std=c99 -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 "$d/$name.c" -o "$d/$name" -pthread "$ATOMIC" > "$d/tcc.log" 2>&1; crc=$?
    if [ $crc -eq 0 ]; then "$d/$name" > "$d/run.out" 2>&1; rc=$?; else rc=-1; fi
  else
    rc=-2
  fi
  printf 'probe\t%s\t%s\t%s\n' "$name" "$rc" "$(( $(date +%s) - t0 ))" >> "$SUM"
done

echo "finished $(date -u +%FT%TZ)" >> "$OUT/README.txt"
cat "$SUM"
