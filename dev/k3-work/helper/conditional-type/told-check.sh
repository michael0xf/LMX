#!/bin/sh
# told-check.sh TAR PATCHED (helper, 27 December 2026; opus: a name's TYPE is the TYPE of its place for every caller of told, and an assignment
# takes the TYPE of its left side). One room job: it unpacks the 226 commit (lmx-dev/kernel-3, tools, seed, src; TAR is `git archive` of it) into a
# copy under /tmp, puts the patched interpreter.lm2 (PATCHED) and the four rows into the copy, adds them to the copy's acceptance table and to the
# copy's interpreter check, then starts the fast check of the change. The repository is only read. The fast check runs detached in the VM; its log is
# /tmp/k3-coder-fast-helper-told227/log, and its last line is FAST-DONE.
set -u
TAR=$1
PATCHED=$2
ROWS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/conditional-type
T=/tmp/k3-helper-told/tree
NAME=helper-told227
rm -rf /tmp/k3-helper-told && mkdir -p "$T" || exit 2
tar -x -f "$TAR" -C "$T" || exit 2
cp "$PATCHED" "$T/lmx-dev/kernel-3/kernel/interpreter.lm2" || exit 2
cp "$ROWS/untaken-taken.lm2" "$T/lmx-dev/kernel-3/tests/cond_untaken_taken.lm2" || exit 2
cp "$ROWS/untaken-other.lm2" "$T/lmx-dev/kernel-3/tests/cond_untaken_other.lm2" || exit 2
cp "$ROWS/common-name-0.lm2" "$T/lmx-dev/kernel-3/tests/cond_common_0.lm2" || exit 2
cp "$ROWS/common-name-1.lm2" "$T/lmx-dev/kernel-3/tests/cond_common_1.lm2" || exit 2
python3 -B "$ROWS/add_cases.py" "$T" || exit 2
echo "patched interpreter sha256: $(sha256sum "$T/lmx-dev/kernel-3/kernel/interpreter.lm2" | cut -c1-64)"
rm -rf /tmp/k3-coder-fast-$NAME
LMX_CASE_WAY=short bash "$T/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$T" - cond_untaken_taken cond_untaken_other cond_common_0 cond_common_1 interpreter_check
