#!/bin/sh
# hunt_table.sh NAME (haiku, 27 Dec 2026): the whole acceptance table of the 226 tree (root226/tools/lmx_dev/acceptance_cases.tsv, 2515 rows, the
# comment lines skipped) through the tool /tmp/k3-haiku-hunt/NAME/lmx, one row after another. Writes
# /tmp/k3-haiku-hunt/out/NAME/rows.tsv: case, file, entry, expected (its first word), kind (refused, value, abort ...), then the hunt_row.sh fields.
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt_table.sh plain
set -u
NAME=${1:?tool name: plain, zero, t226f or coll}
H=/tmp/k3-haiku-hunt
CK=$H/root226
HERE=$(cd "$(dirname "$0")" && pwd)
export LMX_TOOL_PATH=$H/$NAME/lmx
[ -x "$LMX_TOOL_PATH" ] || { echo "no tool $LMX_TOOL_PATH"; exit 3; }
OUT=$H/out/$NAME
mkdir -p "$OUT/rows" || exit 2
TSV=$OUT/rows.tsv
printf 'case\tfile\tentry\texpected\tkind\ttranslate\twords\tbuild\trun\toutsha\n' > "$TSV"
grep -v '^#' "$CK/tools/lmx_dev/acceptance_cases.tsv" | while IFS="$(printf '\t')" read -r case file entry expected note; do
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
