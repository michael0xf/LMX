#!/bin/sh
# jk232-batches.sh MODE [CASE …] (helper, 29 December 2026; opus's last tool of 232, the batches after the translation check of jk232-check.sh).
# The families of the 232 table: letter, thread, merge and instance, collect. One case at a time (--jobs 1) by the acceptance harness of the jk232 tree.
# MODE quarantine: the quarantined tool of generation b/3 with LMX_QUARANTINE=1 in the environment (the harness does not clear it);
# MODE plain: the plain tool of the same generation. With CASE arguments, only those cases run, in one folder (a smoke test).
# The end-of-program family (root_ends_before_children) has no row in the 232 table nor in the tree of jk232: it is not run here.
# The harness takes its output folder under /tmp/k3-coder-* only and runs each tool under ulimit -v 1212 MiB (its own rule).
# Each family writes OUT/results.tsv; the lists of cases are kept beside this script (cases-<family>.txt).
set -u
# 29 December (opus): the 151 cases are NOT run on jk232 (jk232 will not be released; they are for 232L only). The script runs only when
# JK232_BATCHES=yes is set in the environment, so the queued chain stops after the slice 1a rows.
[ "${JK232_BATCHES:-}" = yes ] || { echo "jk232 batches not run: the 151 cases are for 232L only (opus, 29 December)"; exit 0; }
MODE=${1:-quarantine}
shift
case "$MODE" in quarantine|plain) ;; *) echo "MODE is quarantine or plain" >&2; exit 2 ;; esac
T=/tmp/k3-tree-opus-jk232
TABLE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/opus/base232/acceptance_cases-232.tsv
HARN=$T/tools/lmx_dev/acceptance_by_tool_wsl.sh
LIST=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/jk232
if [ "$MODE" = quarantine ]; then
  TOOLDIR=/tmp/k3-helper-jk232-check/q/run
  export LMX_QUARANTINE=1
else
  TOOLDIR=/tmp/k3-helper-jk232-check/plain/run
  unset LMX_QUARANTINE
fi
[ -x "$TOOLDIR/tool" ] && [ -f "$TOOLDIR/tool.lmx" ] || { echo "no tool in $TOOLDIR" >&2; exit 2; }
STAMP=$(date +%H%M)

if [ $# -gt 0 ]; then
  out=/tmp/k3-coder-helper-jk232-$MODE-smoke-$STAMP
  [ -e "$out" ] && { echo "out exists: $out" >&2; exit 2; }
  bash "$HARN" "$T" "$TOOLDIR/tool" "$out" --jobs 1 --table "$TABLE" "$@"
  code=$?
  echo "== smoke ($MODE): exit $code, out $out"
  exit $code
fi

# 29 December (opus): jk232 is not the released tree (two mends come, the tree becomes 232L). Now: merge, instance, thread, collect, and 60 of the
# letters (the first 60 in the table's order); the other letters wait for 232L.
# A case whose name matches two families belongs to the first one in this order (merge, instance, thread, collect, letter): the names taken so far are kept in claimed.
claimed="$LIST/cases-claimed.txt"
: > "$claimed"
for fam in merge instance thread collect letter; do
  awk -F'\t' '!/^#/ && NF > 1 && tolower($1) ~ /'"$fam"'/ {print $1}' "$TABLE" | grep -vxF -f "$claimed" > "$LIST/cases-$fam.all.txt"
  if [ "$fam" = letter ]; then head -n 60 "$LIST/cases-$fam.all.txt" > "$LIST/cases-$fam.txt"; else cp "$LIST/cases-$fam.all.txt" "$LIST/cases-$fam.txt"; fi
  cat "$LIST/cases-$fam.all.txt" >> "$claimed"
  n=$(grep -c . "$LIST/cases-$fam.txt")
  out=/tmp/k3-coder-helper-jk232-$MODE-$fam-$STAMP
  if [ "$n" -eq 0 ]; then echo "== $fam: no cases in the table"; continue; fi
  [ -e "$out" ] && { echo "== $fam: out exists, not run: $out"; continue; }
  echo "== $fam ($MODE): $n cases, out $out"
  # shellcheck disable=SC2046
  bash "$HARN" "$T" "$TOOLDIR/tool" "$out" --jobs 1 --table "$TABLE" $(cat "$LIST/cases-$fam.txt")
  echo "== $fam ($MODE): harness exit $?"
done
echo "== batches ($MODE) done; end-of-program family: 0 rows in the table, not run"
