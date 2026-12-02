#!/bin/bash
# bash compare_runs.sh OLD NEW   (labels of two finished builds, e.g. a4d a4e)
# Opus, 2 Dec 2026. Prints: the controls of NEW against OLD (run run_controls.py for NEW first), the set totals of NEW
# (rows whose interp verdict passes, rows equal byte for byte) and the rows that changed between OLD and NEW.
R=C:/Nyasha_Planet/LMX
O=$R/build2/opus-lw
C=$R/dev/pointer_forms/sonnet/controls
cd $R || exit 2
python -I - "$C/candidate-$1/RESULTS.md" "$C/candidate-$2/RESULTS.md" <<'EOF'
import sys
def rows(p):
    d = {}
    for l in open(p, encoding="utf-8"):
        c = [x.strip() for x in l.split("|")]
        if len(c) > 5 and c[1] and c[1] not in ("program", "---"):
            d[c[1]] = (c[2], c[4], c[5] == "ok")
    return d
a, b = rows(sys.argv[1]), rows(sys.argv[2])
print("controls: old ok", sum(v[2] for v in a.values()), "of", len(a), "| new ok", sum(v[2] for v in b.values()), "of", len(b))
print("newly failing:", [(k, b[k][1][:40]) for k in b if not b[k][2] and a.get(k, ("", "", False))[2]])
print("newly ok:", [k for k in b if b[k][2] and not a.get(k, ("", "", False))[2]])
EOF
pass() { for f in $O/$1/graph-part*/graph-rows/*.verdict; do read -r x y z < $f; [ "$y" = "0" ] && basename $f .verdict; done | sort; }
T=$O; pass $1 > $T/cmp_old.txt; pass $2 > $T/cmp_new.txt
t=0; for k in 1 2 3 4; do n=$(grep 'rows:' $O/$2-part$k.out | sed 's/.*byte for byte: //'); t=$((t+n)); done
echo "set $2: pass $(wc -l < $T/cmp_new.txt), equal $t"
echo "failing now, passed in $1: $(comm -23 $T/cmp_old.txt $T/cmp_new.txt | tr '\n' ' ')"
echo "passing now, failed in $1: $(comm -13 $T/cmp_old.txt $T/cmp_new.txt | tr '\n' ' ')"
