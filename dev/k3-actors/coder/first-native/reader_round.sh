#!/bin/sh
# A probe, not a gate: one round on a COPY of the methods of the unit the tool kept. The lines of the refusal found in the round before are
# taken out by a sed script, and the first line the one Reader refuses in what is left is found by halves (first_refused_line.sh).
# Usage: sh reader_round.sh <text in the VM> <sed script in the VM> <the copy to write, in the VM>
set -u
F="$1"
SED="$2"
OUT="$3"
[ -f "$F" ] && [ -f "$SED" ] || { echo "no text or no sed script: $F, $SED" >&2; exit 2; }
sed -f "$SED" "$F" > "$OUT"
echo "=== $OUT: $(wc -l < "$OUT") lines of $(wc -l < "$F") ($(wc -c < "$OUT") bytes); the sed script:"
grep -v "^#" "$SED" | head -12
start=$(date +%s)
LMX_SYNTAX_FILE="$OUT" /opt/apps/lmx-syntax/syntax_check_kernel3 2>&1 | head -2
echo "the checker took $(( $(date +%s) - start )) seconds"
HERE=$(dirname "$0")
sh "$HERE/first_refused_line.sh" "$OUT"
