#!/bin/sh
# mix_checks6.sh (haiku, 29 December 2026; opus's order, one process): the four Mix checks on two trees, with the compiler wrapper and the atomic library opus set.
# before = HEAD (mix2.tar: docs/com.mtk.map, lmx-dev/libraries, tools/lmx_dev); after = the same with every source of names-below/moved4 copied over (reports left out).
# First check_text alone on before: it must exit 0 (about seven seconds); only then the other seven. Tool /home/mtk/k3-tool/lmx.
set -u
export CC=/tmp/k3-opus-m8k/tcc
export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
TOOL=/home/mtk/k3-tool/lmx
ARCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/mixchk/mix2.tar
MOVED=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/names-below/moved4
W=/tmp/k3-haiku-mix6
[ -e "$W" ] && { echo "exists: $W"; exit 3; }
[ -x "$CC" ] || { echo "no compiler wrapper: $CC"; exit 4; }
[ -f "$ATOMIC" ] || { echo "no atomic library: $ATOMIC"; exit 4; }
mkdir -p "$W/before" "$W/after" || exit 3
tar -xf "$ARCH" -C "$W/before" || exit 5
tar -xf "$ARCH" -C "$W/after" || exit 5
cd "$MOVED" || exit 5
find docs -type f ! -name '*.report.tsv' > "$W/moved-list.txt"
while read f; do
    cp "$f" "$W/after/$f" || { echo "copy failed $f"; exit 5; }
done < "$W/moved-list.txt"
echo "copied $(wc -l < "$W/moved-list.txt") files into the after tree"
run() {
    side=$1
    c=$2
    s=$(date +%s)
    (cd "$W/$side" && sh docs/com.mtk.map/validation/native/$c.sh "$TOOL" > "$W/$side.$c.raw" 2>&1; echo "exit $?" >> "$W/$side.$c.raw")
    e=$(date +%s)
    sed "s#$W/$side#SIDE#g; s#$W/#W/#g" "$W/$side.$c.raw" > "$W/$side.$c.out"
    echo "$side $c: $(tail -n 1 "$W/$side.$c.out") seconds $((e - s))"
}
run before check_text
if ! tail -n 1 "$W/before.check_text.out" | grep -q '^exit 0$'; then
    echo "STOP: before check_text is not exit 0; the other seven are not run"
    tail -n 12 "$W/before.check_text.out" | cut -c1-220
    echo "mix_checks6 end"
    exit 6
fi
for side in before after; do
    for c in check_text check_forms check_storage check_pages; do
        if [ "$side" = before ] && [ "$c" = check_text ]; then
            continue
        fi
        run "$side" "$c"
    done
done
for c in check_text check_forms check_storage check_pages; do
    if cmp -s "$W/before.$c.out" "$W/after.$c.out"; then
        echo "SAME $c"
    else
        echo "DIFFER $c"
        diff "$W/before.$c.out" "$W/after.$c.out" | head -n 24 | cut -c1-220
    fi
done
echo "mix_checks6 end"
