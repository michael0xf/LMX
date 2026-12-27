#!/bin/sh
# clean-check2.sh (helper, 27 December 2026; opus's request on the 225 base with the merge patch). A clean tree of 677f60eed made by git archive (the
# tracked files only: no .git, no build/, no worktree; not a clone, because the team rule says nobody makes clones of the repository), the merge
# patch applied to it; then the seed (sh tools/build_from_seed.sh: the seed reproduces itself) and the tool it made; then the preparation program
# of this clean tree (prepare_program.sh with that tool, its own cache folder); then the two unit tests of the preparation and of the packages
# (LMX_PREPARE names that program); then four rows of the acceptance by that tool: group_pointer (the field rule, 0), kw_bare (the kernel-name rule,
# refused:15), include_package_own (the dot rule, 0), sig_one_of_two (the renamed root Pair, refused:11). Through the room, one heavy job.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
BASE=677f60eedab29c71cf2795fd5a424d63761910e7
PATCH=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/prepare-merge/merge-prepare-20261226.patch
W=/tmp/k3-coder-clean
rm -rf "$W"
mkdir -p "$W/tree" || exit 2
(cd "$REPO" && git archive "$BASE") | tar -x -C "$W/tree" || { echo "archive failed"; exit 2; }
echo "files in the clean tree: $(find "$W/tree" -type f | wc -l)"
cd "$W/tree" || exit 2
patch -p1 --dry-run < "$PATCH" > "$W/apply-dry.out" 2>&1
echo "dry-run rc=$?"
patch -p1 < "$PATCH" > "$W/apply.out" 2>&1
echo "apply rc=$? failures: $(grep -c 'FAILED\|reject' "$W/apply.out")"
echo "=== build_from_seed"
CC="/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc -B/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc" \
    timeout 3600 sh tools/build_from_seed.sh seed/linux src "$W/seed-out" > "$W/seed.log" 2>&1
echo "build_from_seed rc=$?"
tail -n 2 "$W/seed.log" | cut -c1-200
TOOL="$W/seed-out/2/lmx"
if [ ! -x "$TOOL" ]; then echo "no tool at $TOOL"; exit 2; fi
echo "=== preparation program of the clean tree (built by its own seed tool)"
PROG=$(cd "$W/tree" && LMX_PREPARE_CACHE="$W/prep-cache" timeout 3600 sh tools/lmx_dev/prepare_program.sh "$TOOL" 2> "$W/prog.err")
echo "prepare_program rc=$? program: $PROG"
tail -n 1 "$W/prog.err" | cut -c1-200
echo "=== unit tests (LMX_PREPARE names that program)"
cd "$W/tree" || exit 2
LMX_PREPARE="$PROG" python3 -m unittest discover -s tools/lmx_dev/tests -p test_prepare_names.py > "$W/unit-prepare.out" 2>&1
echo "test_prepare_names rc=$?"
tail -n 3 "$W/unit-prepare.out" | cut -c1-200
LMX_PREPARE="$PROG" python3 -m unittest discover -s tools/lmx_dev/tests -p test_packages.py > "$W/unit-packages.out" 2>&1
echo "test_packages rc=$?"
tail -n 3 "$W/unit-packages.out" | cut -c1-200
echo "=== four rows by the tool the seed build made"
LMX_KEEP=0 timeout 3600 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/results" --jobs 1 group_pointer kw_bare include_package_own sig_one_of_two > "$W/acceptance.log" 2>&1
echo "acceptance rc=$?"
grep -v '^#' "$W/results/results.tsv" 2>/dev/null | cut -c1-240
echo "=== done"
