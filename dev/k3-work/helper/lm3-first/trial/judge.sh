#!/bin/sh
# trial/judge.sh (helper, 25 December 2026; Opus's judge): tools/docs_spec_manifest.py against trial/docs_spec_manifest.lm3 on the same trees.
# Trees: clean (docs/spec of the export of commit 05ae3c39d2, kernel 218) and stale (a copy in which ARRAY_EXPRESSIONS.en.md has one line more).
# It checks: (1) check mode on both trees, the line printed and the value (the Python exit code; the LM3 value is the runner's last line);
# (2) fix mode on a copy of the stale tree, the manifest written by each, byte for byte (cmp); (3) the time of each run. Run inside WSL, through room_wsl.sh.
# Usage: PRODUCT=<the product of lm3-trial> sh judge.sh <output folder>
PRODUCT=${PRODUCT:?the product of the trial runner}
OUTDIR=${1:?the output folder}
REPO=/mnt/c/Nyasha_Planet/LMX
MINE=$REPO/dev/k3-work/helper/lm3-first
TEXT=$MINE/trial/docs_spec_manifest.lm3
SRC=/tmp/k3-helper-lm3-218-20261225-218/docs/spec
T=/tmp/k3-trial
mkdir -p "$OUTDIR" "$T"
[ -d "$SRC" ] || { echo "no source tree: $SRC" >&2; exit 2; }
[ -x "$PRODUCT" ] || { echo "no product: $PRODUCT" >&2; exit 2; }
# the trees: each is a root with docs/spec inside
[ -d "$T/clean/docs/spec" ] || { mkdir -p "$T/clean/docs" && cp -r "$SRC" "$T/clean/docs/"; }
if [ ! -d "$T/stale/docs/spec" ]; then mkdir -p "$T/stale/docs" && cp -r "$SRC" "$T/stale/docs/" && printf '\nTRIAL CHANGE: one line more.\n' >> "$T/stale/docs/spec/ARRAY_EXPRESSIONS.en.md"; fi
for k in fixpy fixlm3; do rm -rf "$T/$k"; mkdir -p "$T/$k/docs" && cp -r "$T/stale/docs/spec" "$T/$k/docs/"; done
now() { date +%s.%N; }
run_py() { # $1 root, $2 mode (check or fix), $3 name
    s=$(now); python3 "$REPO/tools/docs_spec_manifest.py" "$1" $2 > "$OUTDIR/$3.out" 2> "$OUTDIR/$3.err"; c=$?; e=$(now)
    echo "$c" > "$OUTDIR/$3.code"; awk -v a="$e" -v b="$s" 'BEGIN{printf "%.3f\n", a-b}' > "$OUTDIR/$3.sec"
}
run_lm3() { # $1 root, $2 mode, $3 name
    s=$(now); printf '%s\n%s\n%s\n' "$TEXT" "$1" "$2" | "$PRODUCT" > "$OUTDIR/$3.out" 2> "$OUTDIR/$3.err"; c=$?; e=$(now)
    echo "$c" > "$OUTDIR/$3.code"; awk -v a="$e" -v b="$s" 'BEGIN{printf "%.3f\n", a-b}' > "$OUTDIR/$3.sec"
}
run_py "$T/clean" check py-clean
run_lm3 "$T/clean" check lm3-clean
run_py "$T/stale" check py-stale
run_lm3 "$T/stale" check lm3-stale
run_py "$T/fixpy" fix py-fix
run_lm3 "$T/fixlm3" fix lm3-fix
{
    printf "%s\n" "== check, clean tree"; printf "%s\n" "python: $(cat "$OUTDIR/py-clean.out") (exit $(cat "$OUTDIR/py-clean.code"), $(cat "$OUTDIR/py-clean.sec") s)"
    printf "%s\n" "lm3:    $(sed '$d' "$OUTDIR/lm3-clean.out" | tr '\n' '|') (last line: $(tail -n 1 "$OUTDIR/lm3-clean.out"), exit $(cat "$OUTDIR/lm3-clean.code"), $(cat "$OUTDIR/lm3-clean.sec") s)"
    printf "%s\n" "== check, stale tree"; printf "%s\n" "python: $(cat "$OUTDIR/py-stale.out") (exit $(cat "$OUTDIR/py-stale.code"), $(cat "$OUTDIR/py-stale.sec") s)"
    printf "%s\n" "lm3:    $(sed '$d' "$OUTDIR/lm3-stale.out" | tr '\n' '|') (last line: $(tail -n 1 "$OUTDIR/lm3-stale.out"), exit $(cat "$OUTDIR/lm3-stale.code"), $(cat "$OUTDIR/lm3-stale.sec") s)"
    printf "%s\n" "== fix, stale tree (manifest bytes)"; printf "%s\n" "python: $(cat "$OUTDIR/py-fix.out") (exit $(cat "$OUTDIR/py-fix.code"), $(cat "$OUTDIR/py-fix.sec") s)"
    printf "%s\n" "lm3:    $(sed '$d' "$OUTDIR/lm3-fix.out" | tr '\n' '|') (last line: $(tail -n 1 "$OUTDIR/lm3-fix.out"), exit $(cat "$OUTDIR/lm3-fix.code"), $(cat "$OUTDIR/lm3-fix.sec") s)"
    if cmp -s "$T/fixpy/docs/spec/ARCHIVE_MANIFEST.json" "$T/fixlm3/docs/spec/ARCHIVE_MANIFEST.json"; then printf "%s\n" "manifest after fix: IDENTICAL bytes"; else printf "%s\n" "manifest after fix: DIFFERENT"; cmp "$T/fixpy/docs/spec/ARCHIVE_MANIFEST.json" "$T/fixlm3/docs/spec/ARCHIVE_MANIFEST.json" 2>&1 | head -n 3; fi
} > "$OUTDIR/summary.txt"
cat "$OUTDIR/summary.txt"
