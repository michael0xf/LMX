#!/bin/sh
# run-08-tree.sh (haiku, 28 Dec 2026; opus: `value :int 08` in a field that nobody reads must stop the build with the words). The archive of
# main HEAD unpacked into a WSL-local tree; apply_08.py on it (walk.lm2: a left-out input refused whether it is read or not); the four field
# rows (field_08, field_019 refused; field_010, field_0 controls at 7) copied into its tests and added to its table; then fast_check_wsl.sh with
# LMX_LIST=1 (the three generations and the named cases on the list road). Work in /tmp only. Run through room_wsl_q.sh only.
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/value-08
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled
D=/tmp/k3-haiku-08t
T=$D/tree
NAME=haiku-08
F=/tmp/k3-coder-fast-$NAME
rm -rf "$D" "$F"
mkdir -p "$T" || exit 2
tar -xf "$S/two-tree.tar" -C "$T" || { echo "unpack failed"; exit 2; }
python3 -I -B "$H/apply_08.py" "$T"; echo "apply exit $? (must be 0)"
while read -r name exp; do
    cp "$H/rows/$name.lm2" "$T/lmx-dev/kernel-3/tests/$name.lm2" || { echo "copy of $name failed"; exit 2; }
done < "$H/rows/rows.tsv"
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
while read -r name exp; do
    printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$name.lm2" 'Probe\run' "$exp" 'value :int NN, 28 Dec' >> "$C"
done < "$H/rows/rows.tsv"
echo "table rows added: $(tail -n 4 "$C" | wc -l)"
LMX_LIST=1 bash "$T/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$T" - field_08 field_019 field_010 field_0
echo "fast check started: $F/log"
i=0
until grep -q 'FAST-DONE' "$F/log" 2>/dev/null; do
    i=$((i + 1))
    [ "$i" -ge 360 ] && { echo "timeout: no FAST-DONE in $F/log"; break; }
    sleep 20
done
echo "== log tail:"
tail -n 14 "$F/log" 2>/dev/null | cut -c1-240
echo "== results:"
find "$F" -name results.tsv 2>/dev/null | while read -r r; do echo "-- $r"; cut -c1-260 "$r"; done
echo "== verdict lines:"
grep -E 'kernel methods|GENERATIONS|GRAPH|verdict=' "$F/generations/verdict.txt" 2>/dev/null | cut -c1-200
echo "run-08-tree done $(date +%H:%M:%S)"
