#!/bin/sh
# probe-program-import.sh (helper, 29 December 2026; opus's question on 232): may a PROGRAM (in programs/, not a kernel test) reach a package? Four cases, with the words of each:
# pr_pkg_path_run: import helperprint.* and HelperPrint\print(42) in a method; pimp_dot: no import, HelperPrint.print(42); pimp_dotted: no import,
# helperprint.HelperPrint\print(42); parts_import_program (the repo's own program: import parts.*, its text gives 2). Each case: its package in the probe tree
# (helperprint: the repo's two-level file; parts: the repo's library, copied if absent), its program in the tree's programs/. Tool 232 (tool-gcc, short way).
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
TOOL=/tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx
TABLE=$D/program-import-probe.tsv
OUT=/tmp/k3-coder-helper-program-import
export LMX_CASE_WAY=short
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
mkdir -p "$T/lmx-dev/libraries/helperprint" "$T/lmx-dev/kernel-3/programs" || exit 2
cp "$REPO/lmx-dev/libraries/helperprint/helperprint.lm2" "$T/lmx-dev/libraries/helperprint/" || exit 2
if [ ! -d "$T/lmx-dev/libraries/parts" ]; then cp -r "$REPO/lmx-dev/libraries/parts" "$T/lmx-dev/libraries/" || exit 2; fi
cp "$D/programs/pr_pkg_path_run.lm2" "$D/programs/pr_pkg_path_run.out" "$D/programs/pimp_dot.lm2" "$D/programs/pimp_dotted.lm2" "$T/lmx-dev/kernel-3/programs/" || exit 2
cp "$REPO/lmx-dev/kernel-3/programs/parts_import_program.lm2" "$T/lmx-dev/kernel-3/programs/" || exit 2
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --jobs 1 --table "$TABLE" pr_pkg_path_run pimp_dot pimp_dotted parts_import_program
echo "== program import harness exit $?"
for c in pr_pkg_path_run pimp_dot pimp_dotted parts_import_program; do
  echo "-- $c: $(head -c 200 "$OUT/$c/tool.out" 2>/dev/null | tr '\n' ' ')"
done
echo "== program import done $(date +%H:%M:%S)"
