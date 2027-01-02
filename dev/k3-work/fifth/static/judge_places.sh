# THE JUDGE OF STEP «б» (work_plan.md, 72), in WSL, through the room queue:   bash judge_places.sh TREE OUT [TOOL]
# TREE is a tree of the kernel (copied, not changed). (1) with apply_places_tool.py its generations are equal and the places agree; (2) with one record shifted on the
# start's side alone (an allocation of 16 bytes in the sealed chain before the kernel is read, only where a product starts) the step is red: PLACES DIFFER.
# Exit 0: both as said. 1: one of the two is not. 2: a build failed.
set -u
R=${LMX_REPO:-/mnt/c/Nyasha_Planet/LMX}
TREE=$1; OUT=$2; FROM=${3:-/home/mtk/k3-tool/lmx}
rm -rf "$OUT"; mkdir -p "$OUT" || exit 2
cp -a "$TREE" "$OUT/tree" || exit 2
rm -rf "$OUT/tree/.k3-work"
python3 -I "$R/dev/k3-work/fifth/static/apply_places_tool.py" "$OUT/tree" | cut -c1-80 || exit 2
cp -a "$OUT/tree" "$OUT/shifted" || exit 2
python3 -I - "$OUT/shifted/lmx-dev/kernel-3/kernel/splice.lm2" <<'P' || exit 2
import io, sys
p = sys.argv[1]
s = io.open(p, encoding='utf-8', newline='').read()
a = '                if: reserved = 0\n                    arena\\graph_base := arena\\eternal_last\\bytes\n'
assert s.count(a) == 1, 'no anchor for the shift'
s = s.replace(a, a + '                if: bound != 0\n                    spare :@byte Arena\\arena_count_alignment\\allocate(arena 16U 16U)\n')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('shifted: 16 bytes before the kernel, where a product starts')
P
bad=0
for w in tree shifted; do
    began=$(date +%s)
    ( cd "$OUT/$w" && LMX_GENERATIONS_BOUND=900 LMX_GENERATIONS_FROM_BINARY="$FROM" timeout 2400 bash tools/lmx_dev/generations_wsl.sh "$OUT/$w" "$OUT/g-$w" > "$OUT/$w.log" 2>&1 )
    code=$?
    echo "$w: status $code in $(( $(date +%s) - began )) s"
    grep -a "^=== GENERATIONS\|^=== PLACES\|^    translation:\|^    start:" "$OUT/$w.log" | cut -c1-200
    [ -f "$OUT/g-$w/b/3/lmx" ] || { grep -a -v "part of a graph" "$OUT/$w.log" | tail -12 | cut -c1-240; exit 2; }
    if [ "$w" = tree ]; then
        [ "$code" = 0 ] && grep -q "^=== PLACES AGREE" "$OUT/$w.log" || { echo "$w: expected PLACES AGREE and status 0"; bad=1; }
    else
        [ "$code" = 1 ] && grep -q "^=== PLACES DIFFER" "$OUT/$w.log" || { echo "$w: expected PLACES DIFFER and status 1"; bad=1; }
    fi
done
echo "the judge of step б: $([ $bad = 0 ] && echo PASS || echo FAIL)"
exit $bad
