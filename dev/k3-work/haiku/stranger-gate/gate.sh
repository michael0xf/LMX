#!/bin/sh
# gate.sh TREE TOOLDIR OUT (haiku, 27 Dec 2026): the stranger gate. Run in WSL, through room_wsl_q.sh. OUT lies under /tmp/k3-coder-* (the runner's rule).
# 1. stranger.py (mac-opus) copies the tool's files and changes one digit of the writer's line in lmx.c: a tool that does not know its own kernel.
# 2. that C is compiled with the flags of TOOLDIR/lmx.build into OUT/stranger/lmx; lmx.lmx goes beside it.
# 3. the rows of rows.txt (beside this script) run by the ordinary tool and by the copy, each through acceptance_by_tool_wsl.sh --jobs 3.
# 4. the result line of each row is compared. Equal for every row: exit 0. A row that differs, or is absent from the table, is named: exit 1.
TREE=$1; TOOLDIR=$2; OUT=$3
[ -n "$TREE" ] && [ -n "$TOOLDIR" ] && [ -n "$OUT" ] || { echo "usage: gate.sh TREE TOOLDIR OUT"; exit 2; }
case "$OUT" in /tmp/k3-coder-*) ;; *) echo "OUT must lie under /tmp/k3-coder-*"; exit 2;; esac
ROWS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/stranger-gate/rows.txt
STR=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/texts/alias-typedef/stranger.py
rm -rf "$OUT"; mkdir -p "$OUT/stranger-src" "$OUT/stranger" || exit 2
python3 -I -B "$STR" "$TOOLDIR" "$OUT/stranger-src" || { echo "stranger.py failed"; exit 2; }
SW=$(sed -n 's/^default.switches=//p' "$TOOLDIR/lmx.build")
LB=$(sed -n 's/^default.libraries=//p' "$TOOLDIR/lmx.build" | sed 's/\([^ ]*\)/-l\1/g')
cc $SW -o "$OUT/stranger/lmx" "$OUT/stranger-src/lmx.c" $LB || { echo "the copy does not compile"; exit 2; }
cp "$OUT/stranger-src/lmx.lmx" "$OUT/stranger/lmx.lmx" || exit 2
echo "copy built: $(sha256sum "$OUT/stranger/lmx" | cut -c1-16) (ordinary: $(sha256sum "$TOOLDIR/lmx" | cut -c1-16))"
ROWLIST=$(cat "$ROWS")
sh "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" "$TOOLDIR/lmx" "$OUT/ordinary" --jobs 3 $ROWLIST > "$OUT/ordinary.log" 2>&1
sh "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" "$OUT/stranger/lmx" "$OUT/stranger-run" --jobs 3 $ROWLIST > "$OUT/stranger.log" 2>&1
bad=0; ok=0
TAB=$(printf '\t')
for r in $ROWLIST; do
  a=$(find "$OUT/ordinary" -name result.tsv -exec grep -h "^$r$TAB" {} \; 2>/dev/null | head -n 1)
  b=$(find "$OUT/stranger-run" -name result.tsv -exec grep -h "^$r$TAB" {} \; 2>/dev/null | head -n 1)
  if [ -z "$a" ]; then echo "DIFFER $r: absent from the table (no result for the ordinary tool)"; bad=$((bad+1));
  elif [ "$a" != "$b" ]; then echo "DIFFER $r: ordinary [$a] copy [$b]"; bad=$((bad+1));
  else ok=$((ok+1)); fi
done
echo "gate: $ok equal, $bad differing or absent"
[ "$bad" = 0 ] && exit 0
exit 1
