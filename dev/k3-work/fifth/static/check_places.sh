# THE CHECK OF PLACES (work_plan.md, item 72.1; fifth): every record of the kernel's graph lies at the same place when the tool translates the kernel and when the
# product starts. In WSL, through the room queue:   bash check_places.sh TREE OUT [TOOL]
#   TREE  a tree with lmx-dev, tools and third_party; it is copied, not changed
#   OUT   a new folder under /tmp
#   TOOL  the standing tool that makes generation 1 (default /home/mtk/k3-tool/lmx)
# The copy gets apply_places.py (the kernel writes the places where LMX_PLACES and LMX_PLACES_START say, and nothing without them) unless the kernel has it already.
# Its generations run with LMX_PLACES, so that the translation made by b/3 is the one recorded, and b/3 then starts with LMX_PLACES_START. The second half: a method
# added in the midst of the kernel, translated by b/3 (a tool that is not the product), built by TinyCC and started.
# Exit 0: all places agree in both. 1: they differ, and the first differing record is named. 2: a build failed.
set -u
R=${LMX_REPO:-/mnt/c/Nyasha_Planet/LMX}
TREE=$1; OUT=$2; FROM=${3:-/home/mtk/k3-tool/lmx}
began=$(date +%s)
rm -rf "$OUT"; mkdir -p "$OUT/start" "$OUT/changed" || exit 2
cp -a "$TREE" "$OUT/tree" || exit 2
rm -rf "$OUT/tree/.k3-work"
T=$OUT/tree; S=$T/lmx-dev/kernel-3; G=$OUT/g
if ! grep -q LMX_PLACES "$S/kernel/tool.lm2"; then python3 -I "$R/dev/k3-work/fifth/static/apply_places.py" "$T" | cut -c1-60 || exit 2; fi

same() {  # <the translation's places> <the start's places> <what>
    n=$(wc -l < "$1"); m=$(wc -l < "$2")
    echo "$3: records: translation $n, start $m"
    [ "$n" -gt 100000 ] || { echo "$3: too few records: nothing was recorded"; return 1; }
    cmp -s "$1" "$2" && { echo "$3: all places agree"; return 0; }
    line=$(paste -d'|' "$1" "$2" | awk -F'|' '$1 != $2 { print NR; exit }')
    echo "$3: PLACES DIFFER from line $line of the record (depth index offset structure)"
    echo "    translation: $(sed -n "${line}p" "$1")"; echo "    start:       $(sed -n "${line}p" "$2")"
    return 1
}

( cd "$T" && LMX_PLACES="$OUT/places.translation" LMX_GENERATIONS_BOUND=900 LMX_GENERATIONS_FROM_BINARY="$FROM" timeout 2400 bash tools/lmx_dev/generations_wsl.sh "$T" "$G" > "$G.log" 2>&1 )
echo "generations: status $? $(grep -a -o 'GENERATIONS [A-Z]*' "$G.log")"
[ -x "$G/b/3/lmx" ] || { grep -a -v "part of a graph" "$G.log" | tail -12 | cut -c1-240; exit 2; }
cp "$G/b/3/lmx" "$G/b/3/lmx.lmx" "$OUT/start/" || exit 2
( cd "$OUT/start" && LMX_PLACES_START="$OUT/places.start" timeout 120 ./lmx > run.out 2> run.err )
same "$OUT/places.translation" "$OUT/places.start" "OWN KERNEL"; own=$?

cp -a "$T" "$OUT/tree2" || exit 2
S2=$OUT/tree2/lmx-dev/kernel-3
python3 -I - "$S2/kernel/splice.lm2" <<'P' || exit 2
import io, sys
p = sys.argv[1]
s = io.open(p, encoding='utf-8', newline='').read()
a = '        text_count_to_size_t:\n'
assert s.count(a) == 1, 'no anchor for the added method'
s = s.replace(a, '        added_probe:\n            return: int\n            nothing:\n                return: 0\n        ---\n' + a)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
P
( cd "$OUT/changed" && LMX_PLACES="$OUT/places2.translation" timeout 900 "$G/b/3/lmx" "$S2/recipe.lm2" "$S2" "$S2/tool-program.lm2" "$OUT/changed" > run.out 2> run.err ) || { echo "the changed kernel is not translated"; tail -5 "$OUT/changed/run.out" "$OUT/changed/run.err" | cut -c1-240; exit 2; }
. "$OUT/tree2/tools/lmx_dev/target_row.sh"; lmx_target "$OUT/changed/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
TC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
( cd "$OUT/changed" && timeout 900 "$TC/bin/tcc" -B"$TC/lib/x86_64-linux-gnu/tcc" $CFLAGS -o lmx lmx.c $LIBS > cc.out 2>&1 ) || { head -5 "$OUT/changed/cc.out"; exit 2; }
( cd "$OUT/changed" && LMX_PLACES_START="$OUT/places2.start" timeout 120 ./lmx > /dev/null 2>&1 )
same "$OUT/places2.translation" "$OUT/places2.start" "CHANGED KERNEL"; changed=$?
echo "the check of places: $(( $(date +%s) - began )) s"
[ "$own" = 0 ] && [ "$changed" = 0 ]
