#!/bin/bash
# coder, 4 December 2026; Mac/portable root 5 December 2026: all acceptance controls of one built Graph,
# in one receipts directory.
#   bash dev/pointer_forms/coder/p2911/run_controls_all.sh LABEL
# The Graph is build2/opus-lw/stage-LABEL/opus-LABEL-graph02/graph_trans-prod.exe; the receipts go to the new directory
# build2/controls-runs/coder-LABEL/ (one .out per control). The declaration controls and the ABI stand take the sandbox
# slot themselves (lmx-dev sandbox-build); the other controls are light and run the Graph directly, as before.
# Root: this checkout (host.sh / pwd -W on Windows MinGW, plain pwd elsewhere). Override with LMX_ROOT.
set -u
L=${1:-}
[[ -n $L ]] || { echo "usage: bash run_controls_all.sh LABEL" >&2; exit 2; }
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
if [ -n "${LMX_ROOT:-}" ]; then
  R=$LMX_ROOT
else
  # bash 3.2 (macOS): do not nest `$(… || …)` inside `${var:-$(…)}`.
  R=$(cd "$HERE/../../../.." && pwd -W 2>/dev/null) || R=$(cd "$HERE/../../../.." && pwd)
fi
S=$R/build2/opus-lw/stage-$L
G=$S/opus-$L-graph02/graph_trans-prod.exe
O=$R/build2/controls-runs/coder-$L
# Light Graph checks live under codex/p2911 (historical layout); abi-stand helper too.
C=$R/dev/pointer_forms/codex/p2911
PY=
for _c in python3 python; do
  if command -v "$_c" >/dev/null 2>&1 && "$_c" -I -B -c pass >/dev/null 2>&1; then PY=$(command -v "$_c"); break; fi
done
[ -n "$PY" ] || { echo "CONTROLS-REFUSED: no python" >&2; exit 6; }
# Windows Git Bash may want a mixed path for some tools; keep the PATH python otherwise.
if command -v cygpath >/dev/null 2>&1; then
  PY=$(cygpath -m "$PY") || exit 2
fi
[ -x "$G" ] || { echo "CONTROLS-REFUSED: no Graph $G"; exit 5; }
[ -e "$O" ] && { echo "CONTROLS-REFUSED: the receipts exist $O"; exit 5; }
[ -e "$R/dev/pointer_forms/sonnet/controls/candidate-$L" ] && { echo "CONTROLS-REFUSED: candidate-$L exists"; exit 5; }
mkdir -p "$O"
step() { local name=$1; shift; "$@" > "$O/$name.out" 2>&1; echo "$name rc $? | $(tail -n 1 "$O/$name.out" | cut -c1-110)"; }
echo "controls of $L start $(date '+%H:%M:%S') | root $R | graph $(sha256sum < "$G" | cut -c1-12)"
step controls  "$PY" -I -B "$R/dev/pointer_forms/sonnet/controls/run_controls.py" "$G" "$L"
if [ -d "$R/dev/pointer_forms/sonnet/controls/candidate-$L" ]; then mv "$R/dev/pointer_forms/sonnet/controls/candidate-$L" "$O/controls"; fi
step scope     "$PY" -I -B "$C/check_scope.py" "$G" "$O/scope"
step sources   "$PY" -I -B "$C/check_call_sources.py" "$G" "$O/sources"
step chain     "$PY" -I -B "$C/check_call_sources.py" --chain "$G" "$O/chain"
step preflight "$PY" -I -B "$C/check_explicit_call_preflight.py" "$G" "$O/preflight"
step syscheck  "$PY" -I -B "$C/check_system_check.py" "$G" "$O/syscheck"
step admission "$PY" -I -B "$C/check_selected_admission.py" "$G" "$O/admission"
step emit      "$PY" -I -B "$C/check_emitted_methods.py" "$G" "$O/emit"
# ABI stand needs lmx-dev sandbox-build; skip cleanly when the native helper is absent (typical Mac checkout).
LMX_DEV=
for _d in "$R/build2/lmx_dev/native/lmx-dev.exe" "$R/build2/lmx_dev/native/lmx-dev" \
          "$R/tools/lmx_dev/native/lmx-dev.exe" "$R/tools/lmx_dev/native/lmx-dev"; do
  if [ -x "$_d" ]; then LMX_DEV=$_d; break; fi
done
if [ -n "$LMX_DEV" ]; then
  "$LMX_DEV" --root "$R" sandbox-build --cwd "$R" -- "$PY" -I -B "$C/check_compiled_return_contract.py" "$S" "$L" "$O/abi-stand" > "$O/abi-stand.out" 2>&1
  echo "abi-stand rc $? | $(grep -o '"result":"[a-zA-Z]*"' "$O/abi-stand.out" | head -n 1)"
else
  echo "abi-stand SKIPPED: no lmx-dev binary under build2/lmx_dev/native or tools/lmx_dev/native" | tee "$O/abi-stand.out"
fi
echo "controls of $L end $(date '+%H:%M:%S')"
