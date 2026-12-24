#!/bin/sh
# sim (helper, 24 December 2026): section 3 of the mended daily_wsl.sh, taken from the file and run with stand-ins for the layout
# (exit 0, lays nothing), the translator (fake_tool.sh) and the C compiler (fake_cc.sh). The stand-ins write the daily's own C
# copies, so the comparisons are the real ones. Nothing is compiled or translated. Cases: green (product 3 = product 2) and
# red (product 3 has one changed line, 1000).
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/daily-fp
S=$F/work/sim
E=$F/evidence
MEND=$F/tools/lmx_dev/daily_wsl.sh
DAILY=/tmp/k3-coder-daily.OAcKIA
export F S E
mkdir -p "$E/flat-product2" || exit 2
cp "$DAILY/gens/b/3/lmx.c" "$E/flat-product2/lmx.c" || exit 2
echo "flat product 2 C (the daily's gens/b/3/lmx.c) sha256: $(sha256sum < "$E/flat-product2/lmx.c" | cut -c1-64)"
sed -n '/^    # 3\. the self-build/,/^    # 4\. the form gate/p' "$MEND" | sed '$d' > "$S/block3.sh" || exit 2
echo "section 3 taken from the mended file: $(wc -l < "$S/block3.sh") lines"
sed '1000s/$/ x/' "$E/laid2/lmx.c" > "$S/red-lmx.c" || exit 2

run_case() {
    SCEN=$1
    export SCEN
    W=$S/case-$1
    run=$W/run
    rm -rf "$W"
    mkdir -p "$W/gens/b/3" "$W/tree/tools/lmx_dev" "$run" "$W/src" || exit 2
    cp "$E/target_row.sh" "$W/tree/tools/lmx_dev/target_row.sh" || exit 2
    printf '#!/bin/sh\nexit 0\n' > "$W/tree/tools/layout_src.sh"
    cp "$E/flat-product2/lmx.c" "$W/gens/b/3/lmx.c" || exit 2
    printf '#!/bin/sh\nexec sh "%s/fake_tool.sh" 0 "$@"\n' "$S" > "$W/gens/b/3/lmx" && chmod +x "$W/gens/b/3/lmx" || exit 2
    page=$run/page.md
    : > "$page"
    green=1
    code=0
    ready=0
    tool=
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
    CC="sh $S/fake_cc.sh"
    say() { echo "$*" | tee -a "$page"; }
    red() { green=0; say "- **RED** $*"; }
    echo "===== case $SCEN"
    . "$S/block3.sh"
    echo "===== case $SCEN: ready=$ready green=$green"
    echo "----- page (section 3 only)"
    cut -c1-300 "$page"
    echo "----- laid folders"
    ls "$W/laid1" "$W/laid2" "$W/laid3" 2>&1
    if [ -f "$run/laid2-laid3.diff" ]; then echo "----- laid2-laid3.diff (head)"; head -n 6 "$run/laid2-laid3.diff" | cut -c1-200; fi
    mkdir -p "$E/sim-$SCEN" && cp "$page" "$E/sim-$SCEN/page.md"
    for f in "$run"/*.diff; do [ -f "$f" ] && cp "$f" "$E/sim-$SCEN/"; done
    echo "----- wrote $E/sim-$SCEN"
}
run_case green
run_case red
echo "== sim done"
