#!/bin/sh
# helper, 25 December 2026: runs the removal components on kernel 214 in WSL, one at a time.
# Each component's apply.py is run on a copy of the tree accepted so far; the generations are
# checked through the room queue; the copy is kept only when the generations are equal.
# A component whose removal changes the generations, or whose apply.py stops, is dropped and
# logged. Run in WSL:  sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/uncalled/run_components.sh
set -u
BASE=/tmp/k3-helper-uncalled
DIR=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/uncalled
LOG=$BASE/run.log
export ROOM_WHO=helper
mkdir -p "$BASE/out"
: > "$LOG"
rm -rf "$BASE/cur" && cp -r "$BASE/tree" "$BASE/cur"
for component in $(ls "$DIR/components"); do
  name=$(echo "$component" | tr -c 'A-Za-z0-9_\n' '_')
  try="$BASE/try"
  rm -rf "$try" && cp -r "$BASE/cur" "$try"
  if ! python3 "$DIR/components/$component/apply.py" "$try" > "$BASE/out/$name.apply" 2>&1; then
    echo "$component APPLY-FAILED" >> "$LOG"
    continue
  fi
  mkdir -p "/tmp/k3-coder-fast-u_$name"
  bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh env FAST_GO=1 bash "$try/tools/lmx_dev/fast_check_wsl.sh" "u_$name" "$try" - > "$BASE/out/$name.room" 2>&1
  code=$?
  if grep -q "GENERATIONS EQUAL" "$BASE/out/$name.room"; then
    rm -rf "$BASE/cur" && mv "$try" "$BASE/cur"
    echo "$component EQUAL" >> "$LOG"
  else
    echo "$component NOT-EQUAL code=$code" >> "$LOG"
  fi
  rm -rf "$try"
done
cd "$BASE" && diff -ruN tree cur | sed -e 's#^--- tree/#--- a/#' -e 's#^+++ cur/#+++ b/#' > "$BASE/kernel-216.patch"
echo "DONE patch=$(wc -l < "$BASE/kernel-216.patch") lines" >> "$LOG"
