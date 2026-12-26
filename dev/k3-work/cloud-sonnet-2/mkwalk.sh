#!/bin/sh
# mkwalk.sh : cases/walk.tsv, one case per program that needs no library (INVENTORY.tsv), with the wrapper `walk:` (walkwrap.awk):
# the translator's walk of every method. A shared part is a case of its own only where no program takes it in.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
awk -F '\t' '
    function norm(p,   a, n, i, s, m, out) {
        n = split(p, a, "/"); m = 0
        for (i = 1; i <= n; i++) { if (a[i] == "..") m--; else if (a[i] != "." && a[i] != "") s[++m] = a[i] }
        out = s[1]; for (i = 2; i <= m; i++) out = out "/" s[i]
        return out
    }
    function code(suite) { return suite == "julia" ? "ju" : suite == "perl" ? "pl" : suite == "sbcl" ? "sb" : suite == "haskell" ? "hs" : suite == "cmplib" ? "lib" : suite == "signatures" ? "sig" : suite }
    function name(f, suite, style,   b) {
        b = f; sub(/.*\//, "", b); sub(/\.lm3$/, "", b)
        if (suite ~ /^[0-9]/) sub(/_.*/, "", b)
        return code(suite) "-" b (style == "procedural" ? "p" : style == "alternative" ? "a" : style == "shared" ? "s" : "")
    }
    FNR == 1 { next }
    $6 == "-" || $1 ~ /shared\/107_dirty_flag/ {
        dir = $1; sub(/\/[^\/]*$/, "", dir); files = $1
        if ($5 != "-") { n = split($5, part, ","); for (i = 1; i <= n; i++) { p = norm(dir "/" part[i]); files = files " " p; used[p] = 1 } }
        if ($3 == "shared") { later[$1] = name($1, $2, $3) "\twalk:\t" files; order[++k] = $1 }
        else print name($1, $2, $3) "\twalk:\t" files
    }
    END { for (i = 1; i <= k; i++) if (!(order[i] in used)) print later[order[i]] }
' "$HERE/INVENTORY.tsv" > "$HERE/cases/walk.tsv"
wc -l < "$HERE/cases/walk.tsv"
# the dirty flag: the shared cache calls `Maximum\calculate`, which each client writes; the procedural client needs no library
awk -F '\t' -v OFS='\t' '$1 == "11-107s" { next } $1 == "11-107p" { $3 = $3 " patterns/11_state_and_simulation_patterns/examples/lmx/shared/107_dirty_flag.lm3" } { print }' "$HERE/cases/walk.tsv" > "$HERE/cases/walk.tmp" && mv "$HERE/cases/walk.tmp" "$HERE/cases/walk.tsv"
