#!/bin/sh
# books-five.sh (haiku, 28 Dec 2026; opus: for each book program of rank 7 of the finder's not-written list: the words after `interpreter:` (the LM3
# product built from main, an interpreter road) and what the compiled road answers (the tool /home/mtk/k3-tool/lmx by the acceptance runner on a
# WSL-local tree, the list road, one program per call). One after another, timeout 60 each. The translations take seconds: no room. WSL /tmp only.
B=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-web/books
LM3=/tmp/k3-haiku-main/OUT3
T=/tmp/k3-haiku-08t/tree
TOOL=/home/mtk/k3-tool/lmx
OUT=/tmp/k3-coder-books5
rm -rf "$OUT"
mkdir -p "$OUT" || exit 2
test -x "$LM3" || { echo "no LM3 product at $LM3"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree at $T"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
for p in s1516/02b s1950/01b s2092/02b s2113/03b s2148/01b s2433/03b; do
    n=b5_$(echo "$p" | tr '/' '_')
    cp "$B/$p.lm2" "$T/lmx-dev/kernel-3/tests/$n.lm2" || { echo "copy of $p failed"; exit 2; }
    printf '%s\t%s\t%s\t%s\t%s\n' "$n" "$n.lm2" 'Probe\run' 0 "$p, 28 Dec" >> "$C"
done
for p in s1516/02b s1950/01b s2092/02b s2113/03b s2148/01b s2433/03b; do
    n=b5_$(echo "$p" | tr '/' '_')
    echo "===== $p"
    echo "-- interpreter road (LM3 product from main):"
    printf '%s\n' "$B/$p.lm2" | timeout 60 "$LM3" > "$OUT/$n.lm3" 2>&1
    echo "   exit $?"
    head -n 4 "$OUT/$n.lm3" | tr -d '\r' | cut -c1-240
    echo "-- compiled road (tool 227 by the acceptance runner, list road, one program):"
    LMX_LIST=1 LMX_CASE_WAY=long timeout 60 sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT/$n.acc" --jobs 1 --list "$n" > "$OUT/$n.log" 2>&1
    echo "   runner exit $?"
    find "$OUT/$n.acc" -name results.tsv -exec cut -c1-240 {} \; 2>/dev/null
    grep -h "refused\|REFUSED\|FAIL\|PASS" "$OUT/$n.log" 2>/dev/null | head -n 3 | cut -c1-240
done
echo "books-five done"
