#!/bin/bash
# coder, 4 December 2026. Verify an overlay tests directory against the stage it will be laid on.
#   bash verify_overlay_vs_stage.sh OVERLAY_DIR STAGE_TEST_DIR
# For every file of OVERLAY_DIR: SAME as the stage's file; ANCHOR-ONLY (differs from the stage's file only by lines
# that start with `# Migration (`); REWRITTEN (a text that differs otherwise; the first differing line is shown);
# NEW (the stage has no such file). Prints the counts and every REWRITTEN / NEW name. Exit 1 when a file is
# REWRITTEN or NEW. A file on purpose: no `$var` or `$(...)` inline in wsl.exe.
set -u
O=$1
S=$2
same=0
anchor=0
rewritten=0
new=0
for f in "$O"/*; do
  [ -f "$f" ] || continue
  n=$(basename "$f")
  if [ ! -f "$S/$n" ]; then
    new=$((new + 1))
    echo "NEW        $n"
    continue
  fi
  if cmp -s "$f" "$S/$n"; then
    same=$((same + 1))
    continue
  fi
  if diff <(grep -v '^#' "$f") <(grep -v '^#' "$S/$n") > /dev/null; then
    anchor=$((anchor + 1))
    continue
  fi
  rewritten=$((rewritten + 1))
  echo "REWRITTEN  $n :: $(diff "$S/$n" "$f" | sed -n '3,4p' | tr '\n' ' ' | cut -c1-200)"
done
echo "files in the overlay: $(ls "$O" | wc -l) | SAME $same | ANCHOR-ONLY $anchor | REWRITTEN $rewritten | NEW $new"
[ "$rewritten" = 0 ] && [ "$new" = 0 ]
