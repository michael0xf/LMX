#!/bin/sh
# trace_sum.sh TRACED_TOOL OUT.tsv [KERNEL_ITEMS]: what trace_rt.c cf4_dump wrote, summed: the cells of the kernel's items (the first KERNEL_ITEMS of the root; the number in
# the first line of the tool's lmx.c where it is not given) and of the rest (the packages and the program), read in each phase; then the bytes asked of the arena at the start
# of the tool by who asked. Phases: trace_gdb.py.
set -u
TOOL=${1:?}; OUT=${2:?}
K=${3:-$(sed -n '2{s/^\/\* text [0-9]* [0-9a-f]* \([0-9]*\) .*/\1/p;q}' "$(dirname "$TOOL")/lmx.c")}
[ -n "$K" ] || { echo "the kernel's items are not told"; exit 2; }
nm "$TOOL" | awk 'NF == 3 && $2 ~ /^[tT]$/ { print $1, $3 }' | sort > "$OUT.symbols"
awk -F'\t' -v K="$K" '
    $1 == "item" { k = ($2 < K) ? "kernel" : "program"; L[k] += $3; C[k] += $4; V[k] += $5; B[k] += $6
        for (p = 0; p < 8; p++) { cr[k, p] += $(7 + p); lr[k, p] += $(15 + p); vr[k, p] += $(23 + p); cw[k, p] += $(31 + p) }
        ca[k] += $39; la[k] += $40; va[k] += $41; n[k]++; if ($3 > 0) holders[k]++ }
    END { split("kernel program", order, " ")
        for (o = 1; o <= 2; o++) { k = order[o]; if (!n[k]) continue
            printf "%s: %d items of the root (%d with cells), %d lists, %d cells, %d leaf values of %d bytes\n", k, n[k], holders[k], L[k], C[k], V[k], B[k]
            printf "  read in the phases of CF4_NEED: %d cells (%.2f%%), %d lists (%.2f%%), %d leaf values (%.2f%%)\n", ca[k], 100 * ca[k] / C[k], la[k], 100 * la[k] / L[k], va[k], 100 * va[k] / V[k]
            for (p = 0; p < 8; p++) printf "  phase %d: %d cells read (%.2f%%), %d lists, %d leaf values; %d cells written\n", p + 1, cr[k, p], 100 * cr[k, p] / C[k], lr[k, p], vr[k, p], cw[k, p] } }' "$OUT"
# the askers: the function that holds each of the two addresses is the last symbol at or before it
grep '^ask' "$OUT" | awk -F'\t' -v symbols="$OUT.symbols" '
    function hex(s,   i, v, c) { v = 0; s = tolower(s); sub(/^0x/, "", s); for (i = 1; i <= length(s); i++) { c = index("0123456789abcdef", substr(s, i, 1)) - 1; v = v * 16 + c } return v }
    function named(a,   low, high, mid, s) { low = 1; high = count; while (low < high) { mid = int((low + high + 1) / 2); if (at[mid] <= a) low = mid; else high = mid - 1 }
        s = name[low]; sub(/^l_/, "", s); sub(/_[0-9a-f]+(_cf4)?$/, "", s); return s }
    BEGIN { while ((getline line < symbols) > 0) { split(line, w, " "); count++; at[count] = hex(w[1]); name[count] = w[2] } }
    { a = named(hex($2)); b = named(hex($3)); key = (a ~ /^Arena_arena_count_alignment_allocate/) ? b : a " <- " b
      asks[key] += $4; bytes[key] += $5; for (p = 1; p < 9; p++) later[key] += $(5 + 2 * p); all += $5 }
    END { printf "asked of the arenas at the start of the tool: %.1f MiB\n", all / 1048576
      for (key in bytes) if (bytes[key] >= 104858) printf "  %8.2f MiB %9d asks  %s\n", bytes[key] / 1048576, asks[key], key | "sort -rn"
      close("sort -rn") }'
