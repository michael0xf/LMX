#!/bin/bash
# coder, 4 December 2026: all acceptance controls of one built Graph, in one receipts directory.
#   bash dev/pointer_forms/coder/p2911/run_controls_all.sh LABEL
# The Graph is build2/opus-lw/stage-LABEL/opus-LABEL-graph02/graph_trans-prod.exe; the receipts go to the new directory
# build2/controls-runs/coder-LABEL/ (one .out per control). The declaration controls and the ABI stand take the sandbox
# slot themselves (lmx-dev sandbox-build); the other controls are light and run the Graph directly, as before.
set -u
L=${1:-}
[[ -n $L ]] || { echo "usage: bash run_controls_all.sh LABEL" >&2; exit 2; }
R=C:/Nyasha_Planet/LMX
S=$R/build2/opus-lw/stage-$L
G=$S/opus-$L-graph02/graph_trans-prod.exe
O=$R/build2/controls-runs/coder-$L
C=$R/dev/pointer_forms/codex/p2911
PY=$(cygpath -m "$(command -v python)") || exit 2
[ -x "$G" ] || { echo "CONTROLS-REFUSED: no Graph $G"; exit 5; }
[ -e "$O" ] && { echo "CONTROLS-REFUSED: the receipts exist $O"; exit 5; }
[ -e "$R/dev/pointer_forms/sonnet/controls/candidate-$L" ] && { echo "CONTROLS-REFUSED: candidate-$L exists"; exit 5; }
mkdir -p "$O"
step() { local name=$1; shift; "$@" > "$O/$name.out" 2>&1; echo "$name rc $? | $(tail -n 1 "$O/$name.out" | cut -c1-110)"; }
echo "controls of $L start $(date '+%H:%M:%S') | graph $(sha256sum < "$G" | cut -c1-12)"
step controls  "$PY" -I -B "$R/dev/pointer_forms/sonnet/controls/run_controls.py" "$G" "$L"
if [ -d "$R/dev/pointer_forms/sonnet/controls/candidate-$L" ]; then mv "$R/dev/pointer_forms/sonnet/controls/candidate-$L" "$O/controls"; fi
step scope     "$PY" -I -B "$C/check_scope.py" "$G" "$O/scope"
step sources   "$PY" -I -B "$C/check_call_sources.py" "$G" "$O/sources"
step chain     "$PY" -I -B "$C/check_call_sources.py" --chain "$G" "$O/chain"
step preflight "$PY" -I -B "$C/check_explicit_call_preflight.py" "$G" "$O/preflight"
step syscheck  "$PY" -I -B "$C/check_system_check.py" "$G" "$O/syscheck"
step admission "$PY" -I -B "$C/check_selected_admission.py" "$G" "$O/admission"
step emit      "$PY" -I -B "$C/check_emitted_methods.py" "$G" "$O/emit"
"$R/build2/lmx_dev/native/lmx-dev.exe" --root "$R" sandbox-build --cwd "$R" -- "$PY" -I -B "$C/check_compiled_return_contract.py" "$S" "$L" "$O/abi-stand" > "$O/abi-stand.out" 2>&1
echo "abi-stand rc $? | $(grep -o '"result":"[a-zA-Z]*"' "$O/abi-stand.out" | head -n 1)"
echo "controls of $L end $(date '+%H:%M:%S')"
