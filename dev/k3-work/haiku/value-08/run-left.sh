#!/bin/sh
# run-left.sh (haiku, 28 Dec 2026; opus: an input left out at a call whose written value is no number is refused on both roads; the book texts and
# the length answer 1). One tree: the archive of main HEAD (scratch), apply_08.py (walk) and apply_08_interp.py (interpreter) on it; the rows of this
# folder copied into its tests and added to its table; then fast_check_wsl.sh with LMX_LIST=1 (the three generations and the named cases on the
# list road). WSL /tmp only. Run through room_wsl_q.sh only.
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/value-08
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled
D=/tmp/k3-haiku-left
T=$D/tree
NAME=haiku-left
F=/tmp/k3-coder-fast-$NAME
TAB=$(printf '\t')
rm -rf "$D" "$F"
mkdir -p "$T" || exit 2
tar -xf "$S/two-tree.tar" -C "$T" || { echo "unpack failed"; exit 2; }
python3 -I -B "$H/apply_08.py" "$T"; echo "walk apply exit $? (must be 0)"
python3 -I -B "$H/apply_08_interp.py" "$T"; echo "interpreter apply exit $? (must be 0)"
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
CASES=""
add() {
    cp "$H/rows/$1.lm2" "$T/lmx-dev/kernel-3/tests/$1.lm2" || { echo "copy of $1 failed"; exit 2; }
    printf '%s\t%s\t%s\t%s\t%s\n' "$1" "$1.lm2" "$2" "$3" "$4" >> "$C"
    CASES="$CASES $1"
}
while IFS= read -r line; do
    n=${line%%$TAB*}; e=${line#*$TAB}
    add "$n" 'Probe\run' "$e" 'value :int NN, 28 Dec'
done < "$H/rows/rows.tsv"
while IFS= read -r line; do
    n=${line%%$TAB*}; e=${line#*$TAB}
    if [ "$n" = field_08_text ]; then en='ValueText\run'; else en='Probe\run'; fi
    add "$n" "$en" "$e" 'the book text, 28 Dec'
done < "$H/rows/books.tsv"
while IFS= read -r line; do
    n=${line%%$TAB*}; rest=${line#*$TAB}; e=${rest%%$TAB*}; en=${rest#*$TAB}
    add "$n" "$en" "$e" 'left-out input, 28 Dec'
done < "$H/rows/left.tsv"
echo "table rows added:$(echo $CASES | wc -w)"
LMX_LIST=1 bash "$T/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$T" - $CASES
echo "fast check started: $F/log"
i=0
until grep -q 'FAST-DONE' "$F/log" 2>/dev/null; do
    i=$((i + 1))
    [ "$i" -ge 360 ] && { echo "timeout: no FAST-DONE in $F/log"; break; }
    sleep 20
done
echo "== log tail:"
tail -n 16 "$F/log" 2>/dev/null | cut -c1-240
echo "== results:"
find "$F" -name results.tsv 2>/dev/null | while read -r r; do echo "-- $r"; cut -c1-260 "$r"; done
echo "== verdict lines:"
grep -E 'kernel methods|GENERATIONS|GRAPH|verdict=' "$F/generations/verdict.txt" 2>/dev/null | cut -c1-200
echo "run-left done $(date +%H:%M:%S)"
