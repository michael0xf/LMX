# run_places_prog.sh TREE OUT CASE [CASE ...] (in WSL, through the room queue; a CHECK BUILD only, work_plan.md 72 «б», the program): how far the places of each case's
# program graph differ between the translation and the start of its product. TREE is copied; the copy gets apply_places_prog.py and its generations run (the tool is
# generation 3's); then each case of tools/lmx_dev/acceptance_cases.tsv runs alone with LMX_PLACES_PROG and LMX_PLACES_PROG_START set, and places_prog_cmp.py
# compares the two files. The case's product run writes the second file last; where the case's product does not run, the second file is the tool's own: the counts
# then differ and say so. OUT is a new folder under /tmp; the case outputs are /tmp/k3-coder-fifth-pp-<case>.
set -u
R=${LMX_REPO:-/mnt/c/Nyasha_Planet/LMX}
TREE=$1; OUT=$2; shift 2
rm -rf "$OUT"; mkdir -p "$OUT" || exit 2
cp -a "$TREE" "$OUT/tree" || exit 2
rm -rf "$OUT/tree/.k3-work"
python3 -I "$R/dev/k3-work/fifth/static/apply_places_prog.py" "$OUT/tree" | cut -c1-100 || exit 2
T=$OUT/tree
( cd "$T" && LMX_GENERATIONS_BOUND=900 LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx timeout 2400 bash tools/lmx_dev/generations_wsl.sh "$T" "$OUT/g" > "$OUT/g.log" 2>&1 )
echo "generations: status $? $(grep -a -o 'GENERATIONS [A-Z]*' "$OUT/g.log")"
[ -x "$OUT/g/b/3/lmx" ] || { grep -a -v "part of a graph" "$OUT/g.log" | tail -12 | cut -c1-240; exit 2; }
for c in "$@"; do
    O=/tmp/k3-coder-fifth-pp-$c; rm -rf "$O"
    LMX_PLACES_PROG="$OUT/$c.translation" LMX_PLACES_PROG_START="$OUT/$c.start" LMX_KEEP=${LMX_KEEP:-0} timeout 2000 bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$OUT/g/b/3/lmx" "$O" --jobs 1 "$c" > "$OUT/$c.log" 2>&1
    echo "== $c: status $? $(cat "$O"/*/result.tsv 2>/dev/null | cut -c1-120)"
    if [ -f "$OUT/$c.translation" ] && [ -f "$OUT/$c.start" ]; then
        python3 -I "$R/dev/k3-work/fifth/static/places_prog_cmp.py" "$OUT/$c.translation" "$OUT/$c.start"
    else
        echo "    not both files: translation $(ls "$OUT/$c.translation" 2>/dev/null | wc -l), start $(ls "$OUT/$c.start" 2>/dev/null | wc -l)"
    fi
done
