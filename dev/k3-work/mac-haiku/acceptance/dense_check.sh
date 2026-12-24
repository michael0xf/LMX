#!/bin/sh
# dense_check.sh (mac-haiku, 24 December 2026; for mac, who asked for the translate and the run of the two new cases on the current main): the cases of
# dev/k3-work/mac/dense (programs/ and rows.tsv, all expecting 0) on the last published kernel c3282ae20 with its seed 6ffb43f3e: the baseline
# generations (no overlay), the acceptance wrapper of generation 3, and the rows run through that wrapper. The programs are copied into the pin only,
# never into the repository; the table goes to dev/k3-work/mac-haiku/acceptance and nothing is shared to main from here.
# Run from the root of the checkout: sh dev/k3-work/mac-haiku/acceptance/dense_check.sh
set -u
R=$(pwd)
K=c3282ae20
SEEDC=6ffb43f3e
TAG=dense-$K
S=/private/tmp/claude-501/s/431164140249/scratchpad
P=$S/pin-$TAG
G=$S/gen-$TAG
WR=$S/wrap-$TAG
RUNS=$S/acc-runs-$TAG
CASES=$S/acc-cases-$TAG
ROWS=$R/dev/k3-work/mac/dense/rows.tsv
TABLE=$R/dev/k3-work/mac-haiku/acceptance/TABLE-dense-$K.md
W=$R/dev/k3-work/texts/window/window.py
rm -rf "$P" "$G" "$WR" "$RUNS" "$CASES" || exit 2
mkdir -p "$P" || exit 2
git archive "$K" | tar -x -C "$P" || { echo "no pin of $K"; exit 3; }
rm -rf "$P/seed" && git archive "$SEEDC" seed | tar -x -C "$P" || { echo "no seed of $SEEDC"; exit 3; }
mkdir -p "$P/dense-base" "$P/lmx-dev/kernel-3/programs" || exit 2
cp "$R/dev/k3-work/mac/mac_shim.h" "$P/dense-base/" || exit 3
cp "$R/dev/k3-work/mac/dense/programs/"*.lm2 "$P/lmx-dev/kernel-3/programs/" || exit 3
cp "$R/dev/k3-work/mac-haiku/generations_head.sh" "$P/gen.sh" || exit 3
echo "pin $P: kernel $K, seed $SEEDC, programs: $(ls "$P/lmx-dev/kernel-3/programs" | wc -l | tr -d ' ')"
python3 -B "$W" run --jobs 1 --minutes 90 --mib 800 "mac-haiku: dense cases for mac: generations of $K, no overlay" -- \
    sh -c "cd '$P' && MINE=dense-base sh gen.sh '$G'" > "$S/gen-$TAG.log" 2>&1
rc=$?
echo "generations exit $rc $(date '+%H:%M:%S')"
[ "$rc" = 0 ] && [ -x "$G/3/lmx" ] || { echo "no generation 3: see $S/gen-$TAG.log"; exit 5; }
python3 -B "$W" run --jobs 1 --minutes 30 --mib 800 "mac-haiku: dense cases: the acceptance wrapper of $K" -- \
    sh -c "cd '$R' && sh dev/k3-work/mac-haiku/acceptance/build_wrapper.sh '$G' '$WR'" > "$S/wrap-$TAG.log" 2>&1
rc=$?
echo "wrapper exit $rc $(date '+%H:%M:%S')"
[ "$rc" = 0 ] && [ -x "$WR/product/acceptance-run" ] || { echo "no wrapper: see $S/wrap-$TAG.log"; exit 6; }
python3 -B "$W" run --jobs 1 --minutes 30 --mib 800 "mac-haiku: dense cases: the rows through the wrapper of $K" -- \
    sh -c "cd '$P' && python3 -B '$R/dev/k3-work/mac-haiku/acceptance/run_cases.py' '$WR/product/acceptance-run' '$RUNS' '$TABLE' --all --tsv '$ROWS' --gen-sources '$G/sources' --cases '$CASES' --kernel '$K' --preparer tools/lmx_dev/prepare_case.sh" > "$S/rows-$TAG.log" 2>&1
rc=$?
echo "rows exit $rc $(date '+%H:%M:%S')"
echo "dense check done $(date '+%H:%M:%S')"
