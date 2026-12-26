#!/bin/sh
# tools/lm3/judge.sh OUTDIR (helper, 25 December 2026): tools/docs_spec_manifest.py against tools/lm3/docs_spec_manifest.lm3 on the same trees, run by the
# product PRODUCT (built by build.sh). Trees: clean = docs/spec of the repository's HEAD (git archive); stale = a copy in which ARRAY_EXPRESSIONS.en.md has
# one line more. It checks: (1) check mode on both trees: the line printed, and the value (the Python exit code; the LM3 value is the runner's last
# line); (2) fix mode on a copy of the stale tree: the manifest written by each, compared byte for byte (cmp); (3) the time of each run. The trees are
# made in a temporary folder that is removed when the judge ends. Run it in WSL, through tools/lmx_dev/room_wsl.sh:
#   PRODUCT=<product> sh <repo>/tools/lm3/judge.sh <outdir>
PRODUCT=${PRODUCT:?the product of tools/lm3/build.sh}
OUTDIR=${1:?the output folder}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../.." && pwd)
TEXT=$HERE/docs_spec_manifest.lm3
T=$(mktemp -d /tmp/lm3-judge.XXXXXX) || exit 2
trap 'rm -rf "$T"' EXIT
mkdir -p "$OUTDIR" || exit 2
[ -x "$PRODUCT" ] || { echo "no product: $PRODUCT" >&2; exit 2; }
mkdir -p "$T/clean" "$T/stale" && git -c "safe.directory=*" -C "$REPO" archive HEAD -- docs/spec | tar -x -C "$T/clean" || exit 2
git -c "safe.directory=*" -C "$REPO" archive HEAD -- docs/spec | tar -x -C "$T/stale" || exit 2
printf '\nTRIAL CHANGE: one line more.\n' >> "$T/stale/docs/spec/ARRAY_EXPRESSIONS.en.md"
mkdir -p "$T/fixpy" "$T/fixlm3" && cp -r "$T/stale/docs" "$T/fixpy/" && cp -r "$T/stale/docs" "$T/fixlm3/" || exit 2
now() { date +%s.%N; }
run_py() { # $1 root, $2 mode, $3 name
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
