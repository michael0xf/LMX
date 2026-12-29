#!/bin/sh
# helper, 26 December 2026: the row for fix 1 of the case program. LMX_CASE_CLOSURE is the Astra provider, which takes
#   PROVIDER --case-closure <folder> <first file> [<library>]
# and must print the words of tools/lmx_dev/case_closure.py for the same folder, first file and library: the same names, the same order, the
# same exit code. Called in the right order, with and without the library word. Run from the repository root:
#   sh dev/k3-work/helper/case-program/closure-row.sh <the Astra provider product>
# Writes only under /tmp/closure-row (own). Exit 0 when every case gives the same words and the same code.
set -u
A=${1:?usage: closure-row.sh PROVIDER}
[ -x "$A" ] || { echo "no executable $A" >&2; exit 2; }
T=/tmp/closure-row
rm -rf "$T"
mkdir -p "$T" || exit 2
fails=0

# one case: name, folder, first file, library (empty for none)
check() {
    name=$1; folder=$2; first=$3; lib=$4
    if [ -n "$lib" ]; then
        "$A" --case-closure "$folder" "$first" "$lib" > "$T/$name.astra" 2> "$T/$name.astra.err"; ca=$?
        python3 -B tools/lmx_dev/case_closure.py "$folder" "$first" "$lib" > "$T/$name.py" 2> "$T/$name.py.err"; cp=$?
    else
        "$A" --case-closure "$folder" "$first" > "$T/$name.astra" 2> "$T/$name.astra.err"; ca=$?
        python3 -B tools/lmx_dev/case_closure.py "$folder" "$first" > "$T/$name.py" 2> "$T/$name.py.err"; cp=$?
    fi
    n=$(wc -l < "$T/$name.py" 2>/dev/null || echo 0)
    if [ "$ca" = "$cp" ] && cmp -s "$T/$name.astra" "$T/$name.py"; then
        echo "$name: same words, $n names, exit $ca (python exit $cp)"
    else
        echo "$name: DIFFERENT: provider exit $ca, python exit $cp"
        diff "$T/$name.py" "$T/$name.astra" | head -n 6
        fails=$((fails + 1))
    fi
}

check kernel-tests-no-library lmx-dev/kernel-3/tests atoms_in_graph.lm2 ""
check kernel-tests-second-file lmx-dev/kernel-3/tests test_file.lm2 ""
check crypto-with-library lmx-dev/libraries/crypto/tests sha256_vectors.lm2 lmx-dev/libraries/crypto
check crypto-with-library-second-file lmx-dev/libraries/crypto/tests kx.lm2 lmx-dev/libraries/crypto

echo "rows that differ: $fails"
[ "$fails" = 0 ]
