#!/bin/sh
# The unit text that the tool kept (unit.l1: the declarations and the methods as the walk wrote them, one text) split where the methods
# begin, and each part read by the one Reader's checker binary: the place of a refusal without a window. The declarations are the lines of
# the kinds the writer of the declarations makes (include, struct, fnptr, tls, prototype, layout) and comments; the first other line at
# the first column begins the methods.
# Usage: sh unit_check.sh <unit.l1 kept by the tool, a path in the VM>
set -u
F="$1"
W=/tmp/unit_check
CHECKER=/opt/apps/lmx-syntax/syntax_check_kernel3
[ -f "$F" ] || { echo "no unit text: $F" >&2; exit 2; }
rm -rf "$W"
mkdir -p "$W"
awk '{ if (on && $0 !~ /^[ \t#]/ && $0 !~ /^(include|struct|fnptr|tls|prototype|layout):/) on = 0; if (on) print > "'"$W"'/declarations.l1"; else print > "'"$W"'/methods.l1" }' on=1 "$F"
for part in declarations methods; do
    echo "=== $part: $(wc -lc < "$W/$part.l1" | awk '{print $1 " lines, " $2 " bytes"}')"
    LMX_SYNTAX_FILE="$W/$part.l1" "$CHECKER" | cut -c1-400
done
echo "=== the first 30 lines of the methods:"
head -30 "$W/methods.l1" | cut -c1-200
