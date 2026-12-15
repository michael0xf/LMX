#!/bin/bash
# coder, 5 December 2026. A FULL s5 build of the pulled HEAD on WSL through the official launcher (start_pf_s5.sh
# without a reference): the tree of HEAD, the accepted -- seed -- frontend as FE0, the kernel self-tests. The wide set
# is skipped here; wsl_wide_run.sh runs it apart.   bash wsl_s5_full.sh LABEL
# Why no --quick: a quick plan turns full when the tool or the frontend sources change, and then build-self takes the
# REFERENCE's frontend -- the new generation of the line -- against the old headers of the base stage (linux-s5-11
# stopped at build-self on lmx_native_install_spec, as linux-str01 did). The full run names FE0 itself.
# A file on purpose: no `$var` or `$(...)` inline in wsl.exe.
set -u
L=$1
cd /opt/apps/LMX || exit 2
git fetch origin main 2>&1 | tail -n 1
git pull --ff-only 2>&1 | tail -n 2
# coder, 5 December (linux-s5-18): a refused pull printed one line and the build went on from the OLD HEAD -- a build
# of a tree nobody asked for. The build starts only when the clone stands at origin/main.
if [ "$(git rev-parse HEAD)" != "$(git rev-parse origin/main)" ]; then
  echo "PULL FAILED: the clone is not at origin/main ($(git rev-parse --short HEAD) against $(git rev-parse --short origin/main)); nothing is built"
  git status --short --untracked-files=no | head -n 10
  exit 3
fi
git log --oneline -1 | cut -c1-90
# coder, 5 December (after linux-s5-23): the commit of the tree the stage is built from. wsl_wide_run.sh reads it to
# name the fixtures: a stage built from the seed holds the seed's old tests, not the texts of this tree
# (lw_graph_part.sh:50; linux-s5-21 and linux-s5-22 held the pre-package expectations).
git rev-parse HEAD > "build2/opus-lw/$L-build-commit.txt" || exit 2
E=$(bash tools/build_from_seed.sh --env) || exit 2
. "$E"
echo "seed FE0 $LW_SEED_FE0"
FE0_OVERRIDE="$LW_SEED_FE0" LW_SKIP_PARTS=1 bash dev/leaf_writer/opus/l1/start_pf_s5.sh "$L" > /dev/null 2>&1
rc=$?
echo "start_pf_s5 (full) exit $rc"
grep -E "exit [0-9]+ \||^LW-|^rt02|^graph02|^feh01|^rt01|^plan:" "build2/opus-lw/$L-build.out" | cut -c1-150
if [ -f "build2/opus-lw/$L-selftests.out" ]; then
  tail -n 2 "build2/opus-lw/$L-selftests.out" | cut -c1-150
fi
tail -n 3 "build2/opus-lw/$L-overlay.out" | cut -c1-150
exit $rc
