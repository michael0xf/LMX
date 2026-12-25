#!/bin/sh
# Fixtures for the LM3 trial of docs_spec_manifest, and the Python baseline on them. Nothing is removed: new folders only.
# clean: docs/spec of HEAD as committed; stale: a copy with one line appended to ARRAY_EXPRESSIONS.en.md.
# The Python reference runs with python3 in WSL on each state; its output and the timing are kept under out/.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
REF=$REPO/dev/k3-work/helper/lm3-first/reference_python.py
B=/tmp/k3-helper-lm3-$(date +%H%M%S)
mkdir "$B" && mkdir "$B/clean" "$B/out" || exit 1
git -c safe.directory='*' -C "$REPO" archive HEAD docs/spec | tar -x -C "$B/clean" || exit 1
echo "clean: $(find "$B/clean" -type f | wc -l) files, $(du -sh "$B/clean" | cut -f1)"
cp -a "$B/clean" "$B/stale" || exit 1
printf '\nlm3 trial: one line appended\n' >> "$B/stale/docs/spec/ARRAY_EXPRESSIONS.en.md" || exit 1
echo "stale: ARRAY_EXPRESSIONS.en.md changed"

run() {  # name, root, then the arguments after the script: records the output, exit code and time
  name=$1; root=$2; shift 2
  s=$(date +%s%N)
  python3 -B "$REF" "$root" "$@" > "$B/out/$name.out" 2>&1; rc=$?
  e=$(date +%s%N)
  echo "$name: exit $rc, $(( (e - s) / 1000000 )) ms, output: $(cat "$B/out/$name.out" | cut -c1-160)"
}
run python-clean "$B/clean"
run python-stale "$B/stale"
cp -a "$B/stale" "$B/stale-py-fixed" || exit 1
run python-fix "$B/stale-py-fixed" fix
run python-after-fix "$B/stale-py-fixed"
cmp -s "$B/stale-py-fixed/docs/spec/ARCHIVE_MANIFEST.json" "$B/stale/docs/spec/ARCHIVE_MANIFEST.json" && echo "fix changed nothing?" || echo "fix changed the manifest: yes"
echo "folder: $B"
