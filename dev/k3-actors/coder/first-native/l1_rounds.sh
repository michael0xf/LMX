#!/bin/sh
# The rounds of the flat probe on one unit, in the order of the writer: from the two texts of the unit as the tool kept them, each round
# puts ONE more stand-in (named by its short name, as l1_standins.py knows them) into a new copy and runs the native once, so that the
# answer of each round names the next form the writers refuse in that tree. The short names: sys bare compound casttarget castvalue
# doubleindex literal deref fresh. The native is the one thread_gate.py built for the case flat_unit_probe (or the one L1_PROBE_BINARY
# names in /tmp/k3-coder-gate). Seconds a round.
# Usage: sh l1_rounds.sh <checkout> <base round: the folder of the split unit> <first short name> [<short name> ...]
set -u
CHECKOUT="$1"
BASE="$2"
shift 2
HERE=$(dirname "$0")
PY="${LMX_PYTHON:-/c/Nyasha_Planet/LMX/.venv/lmx-dev/Scripts/python.exe}"
R="$CHECKOUT/build/l1-probe"
n=0
names=""
for name in "$@"
do
    n=$((n + 1))
    if [ $n = 1 ]; then names="$name"; else names="$names,$name"; fi
    round="rd$n"
    rm -rf "$R/$round"
    mkdir -p "$R/$round"
    cp "$R/$BASE/declarations.l1" "$R/$round/"
    cp "$R/$BASE/methods.l1" "$R/$round/"
    echo "=== round $n: stand-ins $names"
    "$PY" -W ignore "$HERE/l1_standins.py" "$R/$round/methods.l1" "$names" | cut -c1-360
    "$PY" "$HERE/l1_probe_rerun.py" "$CHECKOUT" "$round" "${L1_PROBE_BINARY:-flat_unit_probe.bin}" | cut -c1-300
done
