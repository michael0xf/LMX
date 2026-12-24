#!/bin/sh
# item16_proof.sh (mac-haiku, 24 December 2026; item 16 by mac-opus's order, now on the last published kernel c3282ae20 with the seed 6ffb43f3e, the
# commit refreshed from it): the proof of the removal of four methods: Clock\start\read (clock.lm2), Thread\item_to_ref_lmx\first, the group
# Thread\arena_item_graph_mail_schedule with its bind and Thread\returned (thread.lm2). The kept ones are named in the report, not removed here.
#   1. the baseline: generations of the kernel as it is (no overlay);
#   2. the changed: the same generations with dev/k3-work/mac-haiku/kernel-3 (thread.lm2, clock.lm2) laid over;
#   3. generations 3 and 4 equal in both; the product C of generation 3 is compared (ready C removed: lines and bytes);
#   4. the acceptance wrapper of the changed generation, and the rows of the neighbours, physical and walk_check.
# Run from the root of the checkout: sh dev/k3-work/mac-haiku/acceptance/item16_proof.sh
set -u
R=$(pwd)
K=c3282ae20
SEEDC=6ffb43f3e
TAG=item16-$K
S=/private/tmp/claude-501/s/431164140249/scratchpad
P=$S/pin-$TAG
G0=$S/gen-$TAG-base
G1=$S/gen-$TAG-mine
WR=$S/wrap-$TAG
ROWS=$S/rows-$TAG.tsv
RUNS=$S/acc-runs-$TAG
CASES=$S/acc-cases-$TAG
TABLE=$R/dev/k3-work/mac-haiku/acceptance/TABLE-item16-$K-rows.md
W=$R/dev/k3-work/texts/window/window.py
rm -rf "$P" "$G0" "$G1" "$WR" "$RUNS" "$CASES" || exit 2
mkdir -p "$P" || exit 2
git archive "$K" | tar -x -C "$P" || { echo "no pin of $K"; exit 3; }
rm -rf "$P/seed" && git archive "$SEEDC" seed | tar -x -C "$P" || { echo "no seed of $SEEDC"; exit 3; }
mkdir -p "$P/item16-base" "$P/item16-mine/kernel-3/kernel" || exit 2
cp "$R/dev/k3-work/mac/mac_shim.h" "$P/item16-base/" && cp "$R/dev/k3-work/mac/mac_shim.h" "$P/item16-mine/" || exit 3
cp "$R/dev/k3-work/mac-haiku/kernel-3/kernel/thread.lm2" "$R/dev/k3-work/mac-haiku/kernel-3/kernel/clock.lm2" "$P/item16-mine/kernel-3/kernel/" || exit 3
cp "$R/dev/k3-work/mac-haiku/generations_head.sh" "$P/gen.sh" || exit 3
echo "pin $P: kernel $K, seed $SEEDC, laid over: $(ls "$P/item16-mine/kernel-3/kernel" | tr '\n' ' ')"

python3 -B "$W" run --jobs 1 --minutes 90 --mib 800 "mac-haiku: item 16 baseline: generations of $K, no overlay" -- \
    sh -c "cd '$P' && MINE=item16-base sh gen.sh '$G0'" > "$S/gen-$TAG-base.log" 2>&1
rc=$?
echo "baseline generations exit $rc $(date '+%H:%M:%S')"
[ "$rc" = 0 ] && [ -x "$G0/3/lmx" ] || { echo "no baseline generation 3: see $S/gen-$TAG-base.log"; exit 5; }

python3 -B "$W" run --jobs 1 --minutes 90 --mib 800 "mac-haiku: item 16 changed: generations of $K with thread and clock laid over" -- \
    sh -c "cd '$P' && MINE=item16-mine sh gen.sh '$G1'" > "$S/gen-$TAG-mine.log" 2>&1
rc=$?
echo "changed generations exit $rc $(date '+%H:%M:%S')"
[ "$rc" = 0 ] && [ -x "$G1/3/lmx" ] || { echo "no changed generation 3: see $S/gen-$TAG-mine.log"; exit 5; }

cmp -s "$G0/3/lmx.c" "$G0/4/lmx.c" && echo "baseline: generations 3 and 4 equal" || echo "baseline: generations 3 and 4 DIFFER"
cmp -s "$G1/3/lmx.c" "$G1/4/lmx.c" && echo "changed: generations 3 and 4 equal" || echo "changed: generations 3 and 4 DIFFER"
# the rule of mac-opus (dev/k3-work/texts/prove.sh; the same sed as mac-sonnet's interpreter_generations.sh): the second line of the C ends with the sign
# of the kernel that wrote it, and carries the text's size and hashes. The count leaves that line out; it is printed apart.
for G in "$G0" "$G1"; do
    LC_ALL=C sed '2s/ [0-9a-f]* \*\/$/ *\//' "$G/3/lmx.c" > "$G/3/lmx.c.unsigned" || exit 2
    sed '2d' "$G/3/lmx.c.unsigned" > "$G/3/body.c" || exit 2
done
echo "header line of the baseline C (signature left out): $(sed -n '2p' "$G0/3/lmx.c.unsigned" | cut -c1-140)"
echo "header line of the changed C (signature left out):  $(sed -n '2p' "$G1/3/lmx.c.unsigned" | cut -c1-140)"
# the macOS diff has no --old-line-format: the unified diff is counted instead (the two header lines of diff -u are left out; the bytes of a line
# with its newline are its length with the sign, see the check of the counting on two small files)
diff -u "$G0/3/body.c" "$G1/3/body.c" > "$S/proof-diff-$TAG.u"
echo "product C without its header line: baseline $(wc -l < "$G0/3/body.c" | tr -d ' ') lines; ready C removed and added: $(LC_ALL=C awk 'NR<=2 {next} /^-/ {n++; b+=length($0)} /^\+/ {a++; c+=length($0)} END {printf "%d lines, %d bytes removed; %d lines, %d bytes added", n, b, a, c}' "$S/proof-diff-$TAG.u")"
echo "the unified diff of the product C is in $S/proof-diff-$TAG.u"

python3 -B "$W" run --jobs 1 --minutes 30 --mib 800 "mac-haiku: item 16: the acceptance wrapper on the changed generation" -- \
    sh -c "cd '$R' && sh dev/k3-work/mac-haiku/acceptance/build_wrapper.sh '$G1' '$WR'" > "$S/wrap-$TAG.log" 2>&1
rc=$?
echo "wrapper exit $rc $(date '+%H:%M:%S')"
[ "$rc" = 0 ] && [ -x "$WR/product/acceptance-run" ] || { echo "no wrapper: see $S/wrap-$TAG.log"; exit 6; }

python3 -B - "$P/tools/lmx_dev/acceptance_cases.tsv" "$ROWS" <<'PY' || exit 4
import sys
# the neighbours of thread.lm2, clock.lm2, arrays.lm2 and translator.lm2 (the rows that run their Thread, Clock, Arrays and Translator code), then physical and walk_check
names = ["physical", "walk_check", "thread_stack", "running", "running_answer", "running_continue", "running_endless",
         "running_nested", "running_operation", "arrays", "arrays_family", "translate_asked"]
tsv, out = sys.argv[1:3]
lines = open(tsv, encoding="utf-8").read().splitlines(keepends=True)
header = lines[0]
data = {}
for line in lines[1:]:
    if line.startswith("#"):
        continue
    f = line.rstrip("\n").split("\t")
    if len(f) >= 4 and f[0]:
        data[f[0]] = line
missing = [n for n in names if n not in data]
if missing:
    sys.exit(f"not in the commit's table: {missing}")
with open(out, "w", encoding="utf-8") as o:
    o.write(header)
    for n in names:
        o.write(data[n])
print(f"rows {len(names)}")
PY

python3 -B "$W" run --jobs 1 --minutes 60 --mib 800 "mac-haiku: item 16: rows of the neighbours, physical and walk_check on the changed kernel" -- \
    sh -c "cd '$P' && python3 -B '$R/dev/k3-work/mac-haiku/acceptance/run_cases.py' '$WR/product/acceptance-run' '$RUNS' '$TABLE' --all --tsv '$ROWS' --gen-sources '$G1/sources' --cases '$CASES' --kernel '$K' --preparer tools/lmx_dev/prepare_case.sh" > "$S/rows-$TAG.log" 2>&1
rc=$?
echo "rows exit $rc $(date '+%H:%M:%S')"
WRB=$S/wrap-$TAG-base
CASESB=$S/acc-cases-$TAG-base
RUNSB=$S/acc-runs-$TAG-base
TABLEB=$R/dev/k3-work/mac-haiku/acceptance/TABLE-item16-$K-rows-base.md
# the same twelve rows on the unchanged kernel: the outcomes of the two runs must be the same
python3 -B "$W" run --jobs 1 --minutes 30 --mib 800 "mac-haiku: item 16 baseline: the acceptance wrapper on the unchanged generation" -- \
    sh -c "cd '$R' && sh dev/k3-work/mac-haiku/acceptance/build_wrapper.sh '$G0' '$WRB'" > "$S/wrap-$TAG-base.log" 2>&1
rc=$?
echo "baseline wrapper exit $rc $(date '+%H:%M:%S')"
[ "$rc" = 0 ] && [ -x "$WRB/product/acceptance-run" ] || { echo "no baseline wrapper: see $S/wrap-$TAG-base.log"; exit 6; }
python3 -B "$W" run --jobs 1 --minutes 60 --mib 800 "mac-haiku: item 16 baseline: the same twelve rows on the unchanged kernel" -- \
    sh -c "cd '$P' && python3 -B '$R/dev/k3-work/mac-haiku/acceptance/run_cases.py' '$WRB/product/acceptance-run' '$RUNSB' '$TABLEB' --all --tsv '$ROWS' --gen-sources '$G0/sources' --cases '$CASESB' --kernel '$K' --preparer tools/lmx_dev/prepare_case.sh" > "$S/rows-$TAG-base.log" 2>&1
rc=$?
echo "baseline rows exit $rc $(date '+%H:%M:%S')"
python3 -B - "$TABLE" "$TABLEB" <<'PY'
import sys
def rows(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        if not line.startswith("| ") or line.startswith("| case") or line.startswith("| ---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4:
            out[cells[0]] = (cells[2], cells[3])
    return out
a, b = rows(sys.argv[1]), rows(sys.argv[2])
same = [n for n in a if n in b and a[n] == b[n]]
print(f"rows: the changed kernel equals the unchanged one (outcome and words) in {len(same)} of {len(a)}")
for n in a:
    if n not in b or a[n] != b[n]:
        print("  differs:", n, "| changed:", a.get(n), "| unchanged:", b.get(n))
PY
echo "item 16 proof done $(date '+%H:%M:%S')"
