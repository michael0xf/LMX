#!/bin/sh
# short_table.sh (mac-haiku, 23 December 2026, by mac-opus's order): the short form of the table of the rows with expected exit 0, run after
# every share of the interpreter. It runs the rows that answered «same» or «different» in the last whole table, the «different» rows first
# (the case of prefix_address_path comes first), on a kernel commit with the interpreter of mac-sonnet's kernel-3 folder: given as a commit,
# or as the folder as it is on disk (wt). Each step is a window job of its own: the pin (no window job); generation 3 by mac-sonnet's
# interpreter_generations.sh in the pin; the acceptance wrapper by build_wrapper.sh from the main checkout; the rows by run_cases.py in the
# pin, two processes. Then the wrong values (rows that are «different») are counted and named, and the table carries the counts beside the
# last whole table. Run from the root of the checkout:
#   sh dev/k3-work/mac-haiku/acceptance/short_table.sh <kernel commit> <wt | interpreter commit> <last whole table> <out table>
# The last line printed is `short table done`, or the step that failed.
set -u
K=${1:?kernel commit}
I=${2:?wt or the interpreter commit}
LAST=${3:?the last whole table}
OUT=${4:?the table to write}
R=$(pwd)
# the table is written by run_cases.py from the pin's folder: a relative path would land there, so the path is made absolute here
case "$OUT" in /*) ;; *) OUT="$R/$OUT" ;; esac
S=/private/tmp/claude-501/s/431164140249/scratchpad
TAG=$(printf '%s-%s' "$K" "$I" | tr -c 'A-Za-z0-9-' '_')
P=$S/pin-short-$TAG
G=$S/gen-short-$TAG
WR=$S/wrap-short-$TAG
RUNS=$S/acc-runs-short-$TAG
CASES=$S/acc-cases-short-$TAG
ROWS=$S/short-rows-$TAG.tsv
W=$R/dev/k3-work/texts/window/window.py
rm -rf "$P" "$G" "$WR" "$RUNS" "$CASES" || exit 2
mkdir -p "$P" || exit 2
git archive "$K" | tar -x -C "$P" || { echo "no pin of $K"; exit 3; }
# SEED=<commit>: the pin's seed/linux is taken from that commit, when the kernel's own seed is an older one (mac-haiku, 24 December 2026, by mac-opus's
# rule: the seed of the refresh commit of this kernel tree; 858bd2719 for 9839ae8fe, whose lmx-dev/kernel-3 is 2e15fd470's)
if [ -n "${SEED:-}" ]; then
    rm -rf "$P/seed" && git archive "$SEED" seed | tar -x -C "$P" || { echo "no seed of $SEED"; exit 3; }
    echo "seed: $SEED (the pin's seed/linux)"
fi
if [ "$I" = wt ]; then
    rm -rf "$P/dev/k3-work/mac-sonnet" || exit 3
    cp -R "$R/dev/k3-work/mac-sonnet" "$P/dev/k3-work/mac-sonnet" || exit 3
elif [ "$I" = none ]; then
    # no interpreter: the kernel commit as it is. Its folder keeps the generations script and loses its kernel-3, so nothing is laid over main's kernel
    [ -f "$P/dev/k3-work/mac-sonnet/interpreter_generations.sh" ] || { echo "no generations script at $K"; exit 3; }
    rm -rf "$P/dev/k3-work/mac-sonnet/kernel-3" || exit 3
else
    rm -rf "$P/dev/k3-work/mac-sonnet" || exit 3
    git archive "$I" dev/k3-work/mac-sonnet | tar -x -C "$P" || { echo "no mac-sonnet folder at $I"; exit 3; }
fi
if [ "$I" = none ]; then
    SUM=none
else
    SUM=$(cd "$P/dev/k3-work/mac-sonnet" && find . -type f | sort | xargs shasum -a 256 | shasum -a 256 | cut -c1-16)
fi
echo "interpreter: $I, folder checksum $SUM, pin $P"
# the rows: the first line of the commit's table (run_cases.py checks it), then the rows of the last whole table that said same or
# different, the different ones first, each with its line of the commit's table
python3 -B - "$LAST" "$P/tools/lmx_dev/acceptance_cases.tsv" "$ROWS" <<'PY' || exit 4
import re, sys
last, tsv, out = sys.argv[1:4]
row = re.compile(r"^\| ([a-z0-9_]+) \| .* \| (same|different) \| ")
seen = []
verdict = {}
for line in open(last, encoding="utf-8"):
    m = row.match(line)
    if m and m.group(1) not in verdict:
        verdict[m.group(1)] = m.group(2)
        seen.append(m.group(1))
names = [n for n in seen if verdict[n] == "different"] + [n for n in seen if verdict[n] == "same"]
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
print(f"rows {len(names)}: different {sum(1 for n in names if verdict[n] == 'different')}, same {sum(1 for n in names if verdict[n] == 'same')}")
PY
python3 -B "$W" run --jobs 1 --minutes 90 --mib 800 "mac-haiku: generations of $K with the interpreter folder $I (short table)" -- \
    sh -c "cd '$P' && sh dev/k3-work/mac-sonnet/interpreter_generations.sh '$G'" > "$S/gen-short-$TAG.log" 2>&1
rc=$?
echo "generations exit $rc $(date '+%H:%M:%S')"
[ "$rc" = 0 ] && [ -x "$G/3/lmx" ] || { echo "no generation 3: see $S/gen-short-$TAG.log"; exit 5; }
python3 -B "$W" run --jobs 1 --minutes 30 --mib 800 "mac-haiku: the acceptance wrapper for the short table ($TAG)" -- \
    sh -c "cd '$R' && sh dev/k3-work/mac-haiku/acceptance/build_wrapper.sh '$G' '$WR'" > "$S/wrap-short-$TAG.log" 2>&1
rc=$?
echo "wrapper exit $rc $(date '+%H:%M:%S')"
[ "$rc" = 0 ] && [ -x "$WR/product/acceptance-run" ] || { echo "no wrapper: see $S/wrap-short-$TAG.log"; exit 6; }
python3 -B "$W" run --jobs 1 --minutes 60 --mib 800 "mac-haiku: the short table of mac-sonnet's folder ($TAG), two processes" -- \
    sh -c "cd '$P' && python3 -B '$R/dev/k3-work/mac-haiku/acceptance/run_cases.py' '$WR/product/acceptance-run' '$RUNS' '$OUT' --all --tsv '$ROWS' --gen-sources '$G/sources' --cases '$CASES' --kernel '$K' --preparer tools/lmx_dev/prepare_case.sh" > "$S/table-short-$TAG.log" 2>&1
rc=$?
echo "table exit $rc $(date '+%H:%M:%S')"
[ -f "$OUT" ] || { echo "no table: see $S/table-short-$TAG.log"; exit 7; }
python3 -B - "$OUT" "$LAST" "$SUM" "$I" "$K" <<'PY' || exit 8
import os, re, sys
out, last, summ, interp, kernel = sys.argv[1:6]
row = re.compile(r"^\| ([a-z0-9_]+) \| .* \| (same|different|note|crash|hang|not-run) \| (.*) \|\s*$")
def read(path):
    res = {}
    for line in open(path, encoding="utf-8"):
        m = row.match(line.rstrip("\n"))
        if m and m.group(1) not in res:
            res[m.group(1)] = (m.group(2), m.group(3))
    return res
new, old = read(out), read(last)
cats = ["same", "note", "different", "crash", "hang", "not-run"]
count_new = {c: 0 for c in cats}
count_old = {c: 0 for c in cats}
for name, (verdict, _) in new.items():
    count_new[verdict] = count_new.get(verdict, 0) + 1
    if name in old:
        count_old[old[name][0]] = count_old.get(old[name][0], 0) + 1
wrong = [(n, v[1]) for n, v in new.items() if v[0] == "different"]
with open(out, "a", encoding="utf-8") as f:
    f.write(f"\n## Wrong values in this run: {len(wrong)}\n\n")
    seednote = f" The seed/linux is that of {os.environ['SEED']}." if os.environ.get("SEED") else ""
    # SKIP_MAIN=1 is set only by mac-opus's rule for this folder: the main check differs by one line, (arena->system_end) = N; the table says so
    skipnote = " main отличается строкой system_end, задумано; счёт с SKIP_MAIN=1." if os.environ.get("SKIP_MAIN") else ""
    if summ == "none":
        f.write(f"Kernel: the commit {kernel}. Interpreter: none; the kernel commit as it is, no folder of mac-sonnet laid over it.{seednote}{skipnote}\n\n")
    else:
        f.write(f"Kernel: the commit {kernel}. Interpreter: {interp}, mac-sonnet's kernel-3 folder with the checksum {summ}.{seednote}{skipnote}\n\n")
    for n, note in wrong:
        f.write(f"- {n}: {note}\n")
    if not wrong:
        f.write("none\n")
    f.write("\n## Counts beside the last whole table\n\n| outcome | this run | last whole table, the same rows |\n|---|---|---|\n")
    for c in cats:
        f.write(f"| {c} | {count_new.get(c, 0)} | {count_old.get(c, 0)} |\n")
print(f"wrong values (different) in this run: {len(wrong)}" + (": " + ", ".join(n for n, _ in wrong) if wrong else "") + f"; rows {len(new)}")
PY
# once the table is written, the pin, the generation and the wrapper are not needed: they go now (mac-haiku, 23 December 2026: a pin is about 2 GB;
# the process outputs in RUNS stay, small, for a replay)
for d in "$P" "$G" "$WR"; do
    case "$d" in "$S"/*) [ -d "$d" ] && rm -rf -- "$d" ;; esac
done
echo "short table done $(date '+%a %b %d %H:%M:%S %Y') $TAG"
