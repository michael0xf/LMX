#!/bin/sh
# cand_table.sh TOOL OUTNAME (haiku, 27 Dec 2026): the rows of the candidate acceptance table (/tmp/k3-tree-opus-j227c/tools/lmx_dev/acceptance_cases.tsv,
# the comment lines skipped) through the tool TOOL (an absolute path; its lmx.lmx sits beside it), one row after another, each row by cand_row.sh with
# the table's entry as written, and the table's own columns. Writes /tmp/k3-haiku-hunt/out/OUTNAME/rows.tsv in the format of hunt226/hunt_table.sh,
# so that hunt226/hunt_watch.py can compare two such tables (HUNT_TABLE = the candidate table). Usage in the room: see hunt227_cand_tables.sh.
set -u
TOOL=${1:?the tool path}
OUTNAME=${2:?the output name}
H=/tmp/k3-haiku-hunt
# the root of 227 (commit 7098bae00, archived by hunt227-root in scratch): its kernel, tests and programs equal the candidate tree's, and its acceptance
# table differs in two rows (bare_deref_result expects 3; writer_view_graph_text.lm2 has other names): the table of 227 is the one that runs
CK=${CANDROOT:-/tmp/k3-haiku-227/root}
TABLE=$CK/tools/lmx_dev/acceptance_cases.tsv
HERE=$(cd "$(dirname "$0")" && pwd)
[ -x "$TOOL" ] && [ -f "$(dirname "$TOOL")/lmx.lmx" ] || { echo "no tool, or no text beside it: $TOOL"; exit 3; }
[ -f "$TABLE" ] || { echo "no table $TABLE"; exit 3; }
export LMX_TOOL_PATH=$TOOL
OUT=$H/out/$OUTNAME
mkdir -p "$OUT/rows" || exit 2
TSV=$OUT/rows.tsv
printf 'case\tfile\tentry\texpected\tkind\ttranslate\twords\tbuild\trun\toutsha\toutbad\n' > "$TSV"
grep -v '^#' "$TABLE" | while IFS="$(printf '\t')" read -r case file entry expected note; do
  [ -n "$case" ] || continue
  exp=$(printf '%s' "$expected" | cut -d' ' -f1)
  kind=$(printf '%s' "$exp" | cut -d: -f1)
  case "$exp" in ''|*[!0-9]*) ;; *) kind=value ;; esac
  src=$CK/lmx-dev/kernel-3/tests/$file
  if [ -f "$src" ]; then
    line=$(sh "$HERE/cand_row.sh" "$CK" "$src" "$entry" "$OUT/rows/$case" "$note" < /dev/null)
  else
    line=$(printf 'NOFILE\t%s\t-\t-\t-\t-' "$file")
  fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$case" "$file" "$entry" "$exp" "$kind" "$line" >> "$TSV"
done
echo "DONE $OUTNAME $(date '+%H:%M:%S') rows $(tail -n +2 "$TSV" | wc -l)"
