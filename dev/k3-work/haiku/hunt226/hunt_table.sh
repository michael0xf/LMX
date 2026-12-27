#!/bin/sh
# hunt_table.sh TOOL [OUTNAME] (haiku, 27 Dec 2026): the rows of the acceptance table of the 226 tree through the tool /tmp/k3-haiku-hunt/TOOL/lmx, one row
# after another. The rows are root226/tools/lmx_dev/acceptance_cases.tsv (2510 rows, the comment lines skipped), or the table named by HUNT_TABLE
# (the same format: the sample of 200 rows). Writes /tmp/k3-haiku-hunt/out/OUTNAME/rows.tsv (OUTNAME defaults to TOOL): case, file, entry,
# expected (its first word), kind (refused, value, abort ...), then the hunt_row.sh fields.
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt_table.sh coll
set -u
NAME=${1:?tool name: t226f, coll or m7}
OUTNAME=${2:-$NAME}
H=/tmp/k3-haiku-hunt
CK=${HUNT_CK:-$H/root226}
TABLE=${HUNT_TABLE:-$CK/tools/lmx_dev/acceptance_cases.tsv}
HERE=$(cd "$(dirname "$0")" && pwd)
export LMX_TOOL_PATH=$H/$NAME/lmx
[ -x "$LMX_TOOL_PATH" ] || { echo "no tool $LMX_TOOL_PATH"; exit 3; }
[ -f "$TABLE" ] || { echo "no table $TABLE"; exit 3; }
OUT=$H/out/$OUTNAME
mkdir -p "$OUT/rows" || exit 2
TSV=$OUT/rows.tsv
printf 'case\tfile\tentry\texpected\tkind\ttranslate\twords\tbuild\trun\toutsha\toutbad\n' > "$TSV"
grep -v '^#' "$TABLE" | while IFS="$(printf '\t')" read -r case file entry expected note; do
  [ -n "$case" ] || continue
  exp=$(printf '%s' "$expected" | cut -d' ' -f1)
  kind=$(printf '%s' "$exp" | cut -d: -f1)
  case "$exp" in ''|*[!0-9]*) ;; *) kind=value ;; esac
  group=$(printf '%s' "$entry" | cut -d'\' -f1)
  src=$CK/lmx-dev/kernel-3/tests/$file
  if [ -f "$src" ]; then
    line=$(sh "$HERE/hunt_row.sh" "$CK" "$src" "$group" "$OUT/rows/$case")
  else
    line=$(printf 'NOFILE\t%s\t-\t-\t-' "$file")
  fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$case" "$file" "$entry" "$exp" "$kind" "$line" >> "$TSV"
done
echo "DONE $NAME $(date '+%H:%M:%S') rows $(tail -n +2 "$TSV" | wc -l)"
