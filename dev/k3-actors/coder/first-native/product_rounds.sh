#!/bin/sh
# The C that the probe of the tool's next phase printed (the unit with its stand-ins), compiled by the pinned TinyCC on WSL until it
# compiles or the rounds are used up: the compiler stops at its FIRST error, so each round takes that line out of a copy in the
# gentlest way (a declaration keeps its name and takes 0; any other statement becomes `;`), compiles again, and goes on. The errors
# found are kept whole (errors.list: the line of the C, the message, the line of the C, the head of its function) and said here by
# cause: the message with its number, one line of C for each, and the function it stands in — whose name is the path of the L1
# method (l_Module_group_method_hash). At the end the link with libatomic.
# Usage: sh product_rounds.sh <the output of the probe, a path in the VM> <a folder in the VM> [<rounds, 600>]
set -u
SOURCE="$1"
OUT="$2"
ROUNDS="${3:-600}"
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
FLAGS="-B$TCC_LIBDIR -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
[ -f "$SOURCE" ] || { echo "no C: $SOURCE" >&2; exit 2; }
rm -rf "$OUT"
mkdir -p "$OUT"
awk '{ lines[NR] = $0 } /^[}]$/ { last = NR } END { for (i = 1; i <= last; i++) print lines[i] }' "$SOURCE" > "$OUT/product.c"
cp "$OUT/product.c" "$OUT/product.orig.c"
echo "the C: $(wc -l < "$OUT/product.c") lines, $(wc -c < "$OUT/product.c") bytes"
cd "$OUT" || exit 2
# the compile of the text as the probe printed it: the compiler's first message, kept for the record
( ulimit -v 2097152; timeout 120 "$TCC" $FLAGS -c product.c -o product.o > compile.first.out 2>&1 )
echo "tcc -c on the unit as printed: exit $?; what it said:"; cut -c1-220 compile.first.out | head -12
echo "--- the rounds: one error taken out of the copy at a time (the lines of main, the stub's text, are told apart by their head)"
: > errors.list
: > warnings.list
round=0
last_line=0
start=$(date +%s)
while [ "$round" -lt "$ROUNDS" ]
do
    ( ulimit -v 2097152; timeout 120 "$TCC" $FLAGS -c product.c -o product.o > compile.out 2>&1 )
    code=$?
    grep "warning:" compile.out | sed 's/^product\.c://' >> warnings.list
    if [ "$code" = 0 ]; then break; fi
    first=$(grep -m1 -E "^product\.c:[0-9]+: error:" compile.out)
    [ -n "$first" ] || break
    line=$(echo "$first" | sed 's/^product\.c:\([0-9]*\): .*/\1/')
    message=$(echo "$first" | sed 's/^product\.c:[0-9]*: //')
    text=$(sed -n "${line}p" product.c)
    head_line=$(awk -v n="$line" 'NR<=n && /^[A-Za-z_].*\)$/ {h=NR} NR==n {print h+0}' product.c)
    if [ "$head_line" = 0 ]; then head="(no function head above this line)"; else head=$(sed -n "${head_line}p" product.c | cut -c1-160); fi
    printf '%s\t%s\t%s\t%s\n' "$line" "$message" "$text" "$head" >> errors.list
    round=$((round + 1))
    # the gentlest stand-in for the line: a declaration keeps its name and takes 0; an assignment loses its value; a block head keeps
    # its block with the condition 0; anything else becomes `;`; a line that errors twice in a row is left out the second time
    if [ "$line" = "$last_line" ]; then second=1; else second=0; fi
    last_line="$line"
    awk -v n="$line" -v second="$second" 'NR == n {
        if (second) { print ";"; next }
        if (match($0, /^[ ]*[A-Za-z_][A-Za-z_0-9 *]*[ ][A-Za-z_][A-Za-z_0-9]* = /)) { sub(/= .*$/, "= 0;") ; print; }
        else if (match($0, /^[ ]*(\(|[A-Za-z_])[A-Za-z_0-9 (>\\-]* [:=]= .*;$/)) { sub(/[:=]= .*$/, "= 0;"); print; }
        else if (match($0, /^[ ]*(else )?if \(.*\) \{$/)) { sub(/if \(.*\)/, "if (0)"); print; }
        else if (match($0, /^[ ]*while \(.*\) \{$/)) { sub(/while \(.*\)/, "while (0)"); print; }
        else { print ";" }
        next } { print }' product.c > product.new
    mv product.new product.c
done
echo "tcc -c: $round rounds, exit $code of the last compile, $(( $(date +%s) - start )) seconds; $(wc -l < errors.list) errors taken out one by one; the last message: ${message:-none}"
echo "--- the errors by message and by the shape of the C line (the names and the numbers as x and 0):"
cut -f2,3 errors.list | sed 's/\t/\n/' > /dev/null
awk -F'\t' '{ shape = $3; gsub(/l_[A-Za-z_0-9]+/, "l_x", shape); gsub(/[0-9]+/, "0", shape); gsub(/[ ]+/, " ", shape); print $2 "\t" shape }' errors.list | sort | uniq -c | sort -rn > errors.by_shape
head -70 errors.by_shape | cut -c1-260
echo "--- one line of C and the L1 method for each message (the first place of each):"
awk -F'\t' '!seen[$2]++ { printf "%s\n    C %s: %s\n    in %s\n", $2, $1, substr($3, 1, 200), $4 }' errors.list | head -150
echo "--- the warnings by message: $(wc -l < warnings.list | awk '{print $1}') lines in all the rounds (a line is said again in every round it stands)"
sort -u warnings.list | sed 's/^[0-9]*: //' | sort | uniq -c | sort -rn | head -12
if [ -f product.o ]
then
    ( ulimit -v 2097152; timeout 300 "$TCC" $FLAGS -o product product.o "$ATOMIC" -pthread > link.out 2>&1 )
    echo "link exit $?; $(wc -l < link.out) lines said"
    sed 's/^[^ ]*://' link.out | cut -c1-200 | sort | uniq -c | sort -rn | head -30
    ls -la product 2>/dev/null
fi
