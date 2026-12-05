#!/bin/bash
# coder, 4 December 2026. The wide set of a built s5 stage on WSL, run by coder: the four parts, then the counts.
#   bash wsl_wide_run.sh LABEL
# Run inside WSL; the chain log stays with the other chain logs of the clone. A label runs once -- except the
# placeholder that start_pf_s5.sh leaves when the wide set was skipped (LW_SKIP_PARTS): it is replaced by the run.
# coder, 5 December (after linux-s5-23): the fixtures are the texts of the tree the stage was built from, and the lists
# with their pins are read from the same checkout -- one tree for both. The effective fixture root of the line is
# selfbuild/tests/graph with the s5 layer's own tests/graph laid over it (dev/pointer_forms/sonnet/s5/tests/graph: the
# migrated texts of about 150 rows); it is composed under build2 and compared with the stage's own copy, and the
# difference is named in the log (linux-s5-21 and linux-s5-22 held the pre-package expectations in their copies, and
# the battery of helper read them). The checkout moved after the build, or the commit of the build not written -- the
# run is refused: the verdicts would mix two trees.
set -u
L=$1
case "$L" in ""|*[!A-Za-z0-9_-]*) echo "invalid label: $L"; exit 2 ;; esac
cd /opt/apps/LMX || exit 2
OUT=build2/opus-lw/chain-$L-parts.out
if [ -e "$OUT" ]; then
  if [ "$(cat "$OUT")" = "parts skipped (LW_SKIP_PARTS)" ]; then
    rm -f "$OUT"
  else
    echo "EXISTS: $OUT (already run or started)"; exit 3
  fi
fi
BC=build2/opus-lw/$L-build-commit.txt
if [ ! -f "$BC" ]; then
  echo "NO BUILD COMMIT: $BC is absent (the stage was built before 5 December, 18:20); the wide set is run by hand with FIXTURES named"
  exit 4
fi
if [ "$(cat "$BC")" != "$(git rev-parse HEAD)" ]; then
  echo "THE CHECKOUT MOVED AFTER THE BUILD: build $(cut -c1-9 "$BC"), checkout $(git rev-parse --short HEAD); nothing is run"
  exit 5
fi
S=build2/opus-lw/stage-$L
W=build2/coder-probes/fixtures-$L
rm -rf "$W"
mkdir -p "$W/tests/graph" || exit 2
cp -a selfbuild/tests/graph/. "$W/tests/graph/" || exit 2
cp -a dev/pointer_forms/sonnet/s5/tests/graph/. "$W/tests/graph/" || exit 2
export FIXTURES=$PWD/$W/tests/graph
DIFF=$(diff -rq "$S/tests/graph" "$FIXTURES" 2>/dev/null | grep -c ' differ$\|^Only in ')
echo "fixtures: the tree's, commit $(git rev-parse --short HEAD) (selfbuild/tests/graph with the s5 layer's tests/graph over it); the stage's own copy differs in $DIFF files"
diff -rq "$S/tests/graph" "$FIXTURES" 2>/dev/null | grep ' differ$\|^Only in ' | head -n 12
echo "start $(date +%H:%M:%S)"
bash dev/leaf_writer/opus/l1/run_lw_parts.sh "$L" > "$OUT" 2>&1
rc=$?
echo "run_lw_parts exit $rc at $(date +%H:%M:%S)"
grep -E "^$L-part[0-9] (start|rc) |chain done" "$OUT" | cut -c1-160
for p in 1 2 3 4; do
  echo "part $p: $(tail -n 1 build2/opus-lw/$L/graph-part$p/graph-rows/graph-rows-part$p.out 2>/dev/null | cut -c1-200)"
done
exit $rc
