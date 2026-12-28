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
# the root's exit value of the candidate (item 1 for 228): the candidate's own changes are laid on the kernel files of the tree by apply_root_exit.py, each anchor
# found exactly once in the release's files (opus: no whole files). APPLY=1 applies them; a control runs with APPLY unset (the kernel of the tar as it is).
# PATCHED and the later arguments are no longer copied over the kernel: they are ignored.
if [ "${APPLY:-0}" = 1 ]; then python3 -B "$ROOTS/apply_root_exit.py" "$T" || exit 2; fi
# the conditional at the root (TERN=1, on top of APPLY=1): its own script over the tree that apply_root_exit.py has laid (opus: a separate share)
if [ "${TERN:-0}" = 1 ]; then python3 -B "$ROOTS/apply_root_ternary.py" "$T" || exit 2; fi
# the increments as the last root line (UPD=1, on top of APPLY=1 TERN=1): apply_root_update.py, the translator's two places and the interpreter's one (28 December)
if [ "${UPD:-0}" = 1 ]; then python3 -B "$ROOTS/apply_root_update.py" "$T" || exit 2; fi
# the rewrite of statement_told and of the fallback return of the root (REWRITE=1, on top of APPLY=1; 28 December, opus: the line is written twice)
if [ "${REWRITE:-0}" = 1 ]; then python3 -B "$ROOTS/apply_root_rewrite.py" "$T" || exit 2; fi
# the TYPE answers kept while a method is written (MEMO=1, on top of the rest; 28 December): apply_type_memo.py, the walk's table and its state fields
if [ "${MEMO:-0}" = 1 ]; then python3 -B "$ROOTS/apply_type_memo.py" "$T" || exit 2; fi
# the refusal of a computed path step whose TYPE is a number, before the writing (PREF=1; 28 December): apply_path_number_refusal.py
if [ "${PREF:-0}" = 1 ]; then python3 -B "$ROOTS/apply_path_number_refusal.py" "$T" || exit 2; fi
# every case of the table of scripts (the names of scripts.tsv) plus the conditional and interpreter rows of the base
NAMES="cond_untaken_taken cond_untaken_other interpreter_check $(tr -d '\r' < "$ROOTS/scripts.tsv" | tail -n +2 | cut -f1 | tr '\n' ' ')"
cp "$ROWS/untaken-taken.lm2" "$T/lmx-dev/kernel-3/tests/cond_untaken_taken.lm2" || exit 2
cp "$ROWS/untaken-other.lm2" "$T/lmx-dev/kernel-3/tests/cond_untaken_other.lm2" || exit 2
cp "$ROWS/common-name-0.lm2" "$T/lmx-dev/kernel-3/tests/cond_common_0.lm2" || exit 2
cp "$ROWS/common-name-1.lm2" "$T/lmx-dev/kernel-3/tests/cond_common_1.lm2" || exit 2
# the conditional rows of 227 are in a complete base already (opus's tree): add them only where the table has none
if grep -q cond_untaken_taken "$T/tools/lmx_dev/acceptance_cases.tsv"; then echo "conditional rows: already in the base"; else python3 -B "$ROWS/add_cases.py" "$T" || exit 2; fi
python3 -B "$ROOTS/make_rows.py" "$T" || exit 2
echo "candidate interpreter sha256: $(sha256sum "$T/lmx-dev/kernel-3/kernel/interpreter.lm2" | cut -c1-64)"
rm -rf /tmp/k3-coder-fast-$NAME
LMX_CASE_WAY=short bash "$T/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$T" - $NAMES
