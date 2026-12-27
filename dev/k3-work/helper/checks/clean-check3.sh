#!/bin/sh
# clean-check3.sh COMMIT (helper, 27 December 2026; opus: the check of 226 runs on the SECOND commit of the release, src/ and seed/; only then does
# build_from_seed give the tool of 226). A clean tree of COMMIT by git archive (the tracked files only: no .git, no build/, no worktree; not a clone),
# NO patch (the commit carries it), then sh tools/build_from_seed.sh (the seed reproduces itself), the preparation program of this tree (built by the seed
# tool), the two unit tests (LMX_PREPARE names that program), and four rows of the acceptance by that tool in the SHORT way (LMX_CASE_WAY=short, as the
# publication runs its table): group_pointer (0), kw_bare (refused:11), include_package_own (0), sig_one_of_two (refused:11).
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
COMMIT=${1:?usage: clean-check3.sh COMMIT}
W=/tmp/k3-coder-clean3
rm -rf "$W"
mkdir -p "$W/tree" || exit 2
(cd "$REPO" && git archive "$COMMIT") | tar -x -C "$W/tree" || { echo "archive failed"; exit 2; }
echo "commit $(cd "$REPO" && git rev-parse --short "$COMMIT"); files in the clean tree: $(find "$W/tree" -type f | wc -l)"
cd "$W/tree" || exit 2
echo "=== build_from_seed"
CC="/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc -B/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc" \
    timeout 3600 sh tools/build_from_seed.sh seed/linux src "$W/seed-out" > "$W/seed.log" 2>&1
echo "build_from_seed rc=$?"
tail -n 2 "$W/seed.log" | cut -c1-200
echo "seed of the tool (sha256 of seed-out/3/lmx.c): $(sha256sum "$W/seed-out/3/lmx.c" 2>/dev/null | cut -c1-16)"
TOOL="$W/seed-out/2/lmx"
if [ ! -x "$TOOL" ]; then echo "no tool at $TOOL"; exit 2; fi
echo "=== preparation program of this tree (built by its own seed tool)"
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
echo "=== four rows by the tool of this tree, the short way"
LMX_CASE_WAY=short timeout 3600 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/results" --jobs 1 group_pointer kw_bare include_package_own sig_one_of_two > "$W/acceptance.log" 2>&1
echo "acceptance rc=$?"
grep -v '^#' "$W/results/results.tsv" 2>/dev/null | cut -c1-240
echo "=== done"
