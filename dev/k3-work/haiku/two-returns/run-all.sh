#!/bin/sh
# run-all.sh (haiku, 27 Dec 2026; opus: «all in one script, a letter with the results»). The archive of main HEAD unpacked into a WSL-local tree;
# apply.py (walk, two-returns v2) and apply_interp.py (interpreter) on it; the rows of rows/ (four walk rows and the interpreter row) copied into
# its tests and added to its table; then fast_check_wsl.sh with LMX_LIST=1 (the three generations and the named cases on the list road).
# Work in /tmp only. Run through room_wsl_q.sh only.
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/two-returns
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled
D=/tmp/k3-haiku-all
T=$D/tree
NAME=haiku-all
F=/tmp/k3-coder-fast-$NAME
rm -rf "$D" "$F"
mkdir -p "$T" || exit 2
tar -xf "$S/two-tree.tar" -C "$T" || { echo "unpack failed"; exit 2; }
python3 -I -B "$H/apply.py" "$T"; echo "walk apply exit $? (must be 0)"
python3 -I -B "$H/apply_interp.py" "$T"; echo "interpreter apply exit $? (must be 0)"
for n in two_returns_same two_returns_differ two_returns_control two_returns_nested; do
    cp "$H/rows/$n.lm2" "$T/lmx-dev/kernel-3/tests/$n.lm2" || { echo "copy of $n failed"; exit 2; }
done
cp "$H/rows/two_returns_interp.lm2" "$T/lmx-dev/kernel-3/tests/two_returns_interp.lm2" || { echo "copy of the interpreter row failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
while IFS='	' read -r name exp; do
    printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$name.lm2" 'Probe\run' "$exp" 'two-returns v2, 27 Dec' >> "$C"
done < "$H/rows/rows.tsv"
printf '%s\t%s\t%s\t%s\t%s\n' two_returns_interp two_returns_interp.lm2 'TwoReturnsInterp\run' 77 'two-returns interpreter, 27 Dec' >> "$C"
echo "table rows added: $(tail -n 5 "$C" | wc -l)"
LMX_LIST=1 bash "$T/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$T" - root_own_local package_file_root required_supplied required_missing required_caught required_named required_before required_strange two_returns_same two_returns_differ two_returns_control two_returns_nested two_returns_interp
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
echo "run-all done $(date +%H:%M:%S)"
