#!/bin/sh
# tally.sh : the programs that need no library, one per main file, and for each form of causes.tsv how many of them it stops alone
# and how many together with other forms. A program with a checked run (count/08, count/zero, count/check) counts by that run; else
# by the walk (count/walk.tsv), from which the refusals the walk's own wrapper brings are taken out: those said at ZProbe\run,
# «the entry of a method whose address is taken», «computed declared value: a reference», and the cast L1Unit meets afterwards.
# «the local is read before anything gives it a value» in a walk is the walk's too (hs-R07 called properly refuses other words).
# Output: the line `programs <n> right <n> no-refusal <n> one-form <n> checked <n>`, then  road, alone, all, program, words.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE" || exit 2
runs=$(for g in 10 08 zero check walk; do [ -f count/$g.tsv ] && echo count/$g.tsv; done)
awk -F '\t' '
    FILENAME == "count/stub.tsv" { if ($0 !~ /^#/) stub[$1] = $2; next }
    FILENAME == "causes.tsv" { if ($0 !~ /^#/) { road[++n] = $1; re[n] = $2; prog[n] = $3 }; next }
    FILENAME == "INVENTORY.tsv" { if (FNR > 1 && ($6 == "-" || $1 ~ /shared\/107_dirty_flag/)) free[$1] = 1; next }
    FILENAME ~ /^cases\// { if ($0 !~ /^#/) { split($3, p, " "); main[FILENAME == "cases/10.call.tsv" ? "10:" $1 : $1] = p[1] }; next }
    {
        split($2, c, " "); f = $1
        if (!(f in free) || main[FILENAME ~ /count\/10/ ? "10:" c[1] : c[1]] != f) next
        walk = FILENAME ~ /walk/
        if (walk) { if (!(f in checked)) { seen[f] = 1; refs[f] = $9 } }
        else { seen[f] = 1; checked[f] = 1; refs[f] = $9; interp[f] = $7; verdict[f] = $8 }
    }
    END {
        for (f in seen) {
            total++; nchecked += checked[f]
            if (verdict[f] == "верно") right++
            m = split(refs[f], part, " ;; "); k = 0; split("", have)
            for (j = 1; j <= m; j++) {
                x = part[j]
                if (x == "-" || x ~ /refused by L1Unit: a cast TYPE/) continue
                if (!checked[f] && (x ~ / @ ZProbe\\run \[/ || x ~ /entry of a method whose address is taken/ || x ~ /computed declared value: a reference/ || x ~ /the local is read before anything gives it/)) continue
                hit = 0
                for (i = 1; i <= n; i++) if (road[i] == "T" && x ~ re[i]) { have[i] = 1; hit = 1; break }
                if (!hit) { other[x] = f; have[0] = 1 }
            }
            for (i in have) k++
            if (k == 0) clean++
            if (k == 1) one++
            for (i in have) { all[i]++; if (k == 1) alone[i]++ }
            if (checked[f]) for (i = 1; i <= n; i++) if (road[i] == "I" && interp[f] ~ re[i]) { all[i]++; break }
            if (!checked[f] && (f in stub)) { stubbed++; for (i = 1; i <= n; i++) if (road[i] == "I" && stub[f] ~ re[i]) { all[i]++; break } }
        }
        printf "programs\t%d\tright\t%d\tno-refusal\t%d\tone-form\t%d\tchecked\t%d\tstubbed\t%d\n", total, right, clean, one, nchecked, stubbed
        for (i = 1; i <= n; i++) printf "%s\t%d\t%d\t%s\t%s\n", road[i], alone[i], all[i], prog[i], re[i]
        for (x in other) printf "?\t0\t0\t-\t%s (%s)\n", x, other[x]
    }
' count/stub.tsv causes.tsv INVENTORY.tsv cases/10.call.tsv cases/08.tsv $(ls cases/zero.tsv cases/check.tsv 2>/dev/null) cases/walk.tsv $runs | { IFS= read -r first; echo "$first"; sort -t "$(printf '\t')" -k1,1r -k2,2nr -k3,3nr; }
