#!/bin/sh
# root-job.sh TAR PATCHED (helper, 27 December 2026; opus, item 1 for 227): a copy of the 226 commit (TAR), the candidate interpreter PATCHED, the conditional
# rows, and the root scripts of scripts.tsv (make_rows.py: one file and one line per script); then the fast check with the named cases: the two untaken
# rows, interpreter_check (every case, the root ones included), and the compiled rows of the scripts. The repository is only read; the copy is under /tmp.
set -u
TAR=$1
PATCHED=$2
ROWS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/conditional-type
ROOTS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/root-scripts
T=/tmp/k3-helper-root/tree
NAME=helper-root
rm -rf /tmp/k3-helper-root && mkdir -p "$T" || exit 2
tar -x -f "$TAR" -C "$T" || exit 2
cp "$PATCHED" "$T/lmx-dev/kernel-3/kernel/interpreter.lm2" || exit 2
# the layout of the state (the mark of the root's own statement, item 1 for 228): the candidate's layout.lm2, when given as the third argument
if [ -n "${3:-}" ]; then cp "$3" "$T/lmx-dev/kernel-3/kernel/layout.lm2" || exit 2; fi
cp "$ROWS/untaken-taken.lm2" "$T/lmx-dev/kernel-3/tests/cond_untaken_taken.lm2" || exit 2
cp "$ROWS/untaken-other.lm2" "$T/lmx-dev/kernel-3/tests/cond_untaken_other.lm2" || exit 2
cp "$ROWS/common-name-0.lm2" "$T/lmx-dev/kernel-3/tests/cond_common_0.lm2" || exit 2
cp "$ROWS/common-name-1.lm2" "$T/lmx-dev/kernel-3/tests/cond_common_1.lm2" || exit 2
python3 -B "$ROWS/add_cases.py" "$T" || exit 2
python3 -B "$ROOTS/make_rows.py" "$T" || exit 2
echo "candidate interpreter sha256: $(sha256sum "$T/lmx-dev/kernel-3/kernel/interpreter.lm2" | cut -c1-64)"
rm -rf /tmp/k3-coder-fast-$NAME
LMX_CASE_WAY=short bash "$T/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$T" - cond_untaken_taken cond_untaken_other interpreter_check r_if_c r_after_c r_if_body r_if_sum_body r_two_three r_assign_last root_call_control root_cond_stmt root_cfile probe_local_cfile
