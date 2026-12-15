#!/bin/bash
# helper, 4 December 2026, Request CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# POSIX twin of dev/pointer_forms/coder/p2911/run_controls_all.sh: the same eight control sets of
# one built Graph, but every set calls the stage tools DIRECTLY -- no lmx-dev sandbox-build slot,
# no machine.lock.d, no build. On WSL:
#   bash dev/pointer_forms/helper/p2911/controls-posix/run_all_posix.sh GRAPH RUNS_DIR
# GRAPH is the graph_trans-prod.exe of the stage, RUNS_DIR a new receipts directory; one <set>.out
# and one <set>/ per control appear in it. The original script's abi-stand set is absent: it
# compiles the emitted L1 against the stage runtime, a build-shaped operation this twin does not
# run. The control fixtures are read from the tree, never written.
set -u
G=${1:?graph_trans-prod.exe of the stage}
O=${2:?new receipts directory}
R=$(cd "$(dirname "$0")/../../../../.." && pwd)
H=$R/dev/pointer_forms/helper/p2911/controls-posix
PY=${PY:-python3}
[ -x "$G" ] || { echo "CONTROLS-REFUSED: no Graph $G"; exit 5; }
[ -e "$O/declaration" ] && { echo "CONTROLS-REFUSED: the receipts exist $O"; exit 5; }
mkdir -p "$O"
step() { local name=$1; shift; "$@" > "$O/$name.out" 2>&1; echo "$name rc $? | $(tail -n 1 "$O/$name.out" | cut -c1-110)"; }
echo "posix controls start $(date '+%H:%M:%S') | graph $(sha256sum < "$G" | cut -c1-12)"
step declaration "$PY" -I -B "$H/declaration_posix.py" "$G" linux-s5-10 "$O/declaration"
step scope     "$PY" -I -B "$H/scope_posix.py" "$G" "$O/scope"
step sources   "$PY" -I -B "$H/hijack_posix.py" check_call_sources.py "$G" "$O/sources"
step chain     "$PY" -I -B "$H/hijack_posix.py" --chain check_call_sources.py "$G" "$O/chain"
step preflight "$PY" -I -B "$H/hijack_posix.py" check_explicit_call_preflight.py "$G" "$O/preflight"
step syscheck  "$PY" -I -B "$H/hijack_posix.py" check_system_check.py "$G" "$O/syscheck"
step admission "$PY" -I -B "$H/hijack_posix.py" check_selected_admission.py "$G" "$O/admission"
step emit      "$PY" -I -B "$H/hijack_posix.py" check_emitted_methods.py "$G" "$O/emit"
echo "posix controls end $(date '+%H:%M:%S')"
