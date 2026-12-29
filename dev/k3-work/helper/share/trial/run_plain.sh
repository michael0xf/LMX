#!/bin/sh
# helper, 26 December 2026: the plain-path rows (P-PL) for the share program and for tools/k3_share_paths.sh as it is on origin/main.
# Each spelling of a PATH is refused before the lock with the same words and exit 2 in both, and nothing changes on the trial origin; the
# canonical spelling is committed by both. The script is run under two shells: sh (dash in WSL) and bash (the shell of sh on Windows, Git Bash).
# Trial repositories only (bare, under W below); the real checkout is only read (git show).
# Usage (in WSL, through room_wsl.sh):  sh run_plain.sh [PROGRAM]
set -u
PROG=${1:-/tmp/share-trial-helper/cases/share3/product/lmx}
MAIN=${K3_MAIN:-/mnt/c/Nyasha_Planet/LMX}
W=${K3_TRIAL_DIR:-/tmp/share-trial-helper/trial4}
[ -x "$PROG" ] || { echo "no program at $PROG"; exit 2; }
rm -rf "$W" && mkdir -p "$W/scripts" || exit 2
git -C "$MAIN" show origin/main:tools/k3_share_paths.sh > "$W/scripts/k3_share_paths.sh" || exit 2
git -C "$MAIN" show origin/main:tools/k3_take.sh > "$W/scripts/k3_take.sh" || exit 2

# a fresh base under $W/NAME: a bare origin, the checkout NAME/a (with the script and take in tools/), and the work on own.txt
base() {
    bd=$W/$1
    mkdir -p "$bd" && git init -q --bare -b main "$bd/remote.git" || exit 2
    git clone -q "$bd/remote.git" "$bd/a" 2>/dev/null || exit 2
    cd "$bd/a" || exit 2
    git symbolic-ref HEAD refs/heads/main
    git config user.name tester-a && git config user.email a@test.invalid && git config core.quotePath false
    mkdir -p dev/k3-work/testa tools
    cp "$W/scripts/k3_share_paths.sh" "$W/scripts/k3_take.sh" tools/
    printf '* text=auto eol=lf\n' > .gitattributes
    printf 'keep one\n' > keep.txt; printf 'change one\n' > change.txt
    printf 'own\n' > dev/k3-work/testa/own.txt
    git add -A && git commit -q -m base && git push -q origin main 2>/dev/null
    cd "$W" || exit 2
}

# the script under one shell, on a fresh base: sets SC (exit), SCH (main same|changed), SCO (its stdout file)
script_run() {
    id=$1; shname=$2; spell=$3
    base "$id-$shname"; sd=$W/$id-$shname; sa=$sd/a; sr=$sd/remote.git
    printf 'own change %s\n' "$id" >> "$sa/dev/k3-work/testa/own.txt"
    printf 'plain-path row %s\n' "$id" > "$sd/msg.txt"
    sb=$(git --git-dir="$sr" rev-parse main)
    ( cd "$sa" && K3_WHO=testa "$shname" tools/k3_share_paths.sh "$sd/msg.txt" "$spell" > "$sd/out.txt" 2> "$sd/err.txt" ); SC=$?
    sx=$(git --git-dir="$sr" rev-parse main)
    SCH=$([ "$sb" = "$sx" ] && echo same || echo changed)
    SCO=$sd/out.txt
}

# the program on a fresh base: sets PC (exit), PCH (main same|changed), PCO (its stdout file)
prog_run() {
    id=$1; spell=$2
    base "$id-P"; pd=$W/$id-P; pa=$pd/a; pr=$pd/remote.git
    printf 'own change %s\n' "$id" >> "$pa/dev/k3-work/testa/own.txt"
    printf 'plain-path row %s\n' "$id" > "$pd/msg.txt"
    pb=$(git --git-dir="$pr" rev-parse main)
    ( cd "$pa" && K3S_KIND=paths K3S_MESSAGE="$pd/msg.txt" K3S_PATHS="$spell" K3_WHO=testa "$PROG" > "$pd/out.txt" 2> "$pd/err.txt" ); PC=$?
    px=$(git --git-dir="$pr" rev-parse main)
    PCH=$([ "$pb" = "$px" ] && echo same || echo changed)
    PCO=$pd/out.txt
}

# one spelling: the script under sh and under bash, then the program; one line for the row
row() {
    id=$1; spell=$2
    script_run "$id" sh "$spell"; s1=$SC; s1h=$SCH; s1o=$SCO
    script_run "$id" bash "$spell"; s2=$SC; s2h=$SCH; s2o=$SCO
    prog_run "$id" "$spell"
    same_b=no; cmp -s "$s2o" "$PCO" && same_b=yes
    same_d=no; cmp -s "$s1o" "$PCO" && same_d=yes
    echo "$id: script sh exit $s1 (main $s1h), bash exit $s2 (main $s2h) | program exit $PC (main $PCH) | stdout = program: bash $same_b, sh $same_d | $(head -n 1 "$PCO" | cut -c1-90)"
}

row P-PL01 '/tmp/x.txt'
row P-PL02 'C:/x.txt'
row P-PL03 'C:own.txt'
row P-PL04 './dev/k3-work/testa/own.txt'
row P-PL05 '../LMX/dev/k3-work/testa/own.txt'
row P-PL06 'dev/k3-work/../k3-work/testa/own.txt'
row P-PL07 'dev/k3-work/testa/./own.txt'
row P-PL08 'dev/k3-work/testa/own.txt/..'
row P-PL09 'dev/k3-work/testa/own.txt/.'
row P-PL10 '.'
row P-PL11 '..'
row P-PL12 'dev//k3-work/testa/own.txt'
row P-PL13 'dev\k3-work\testa\own.txt'
row P-PL14 '-./dev/k3-work/testa/own.txt'
row P-PL15 './docs/spec/page.txt'
row P-PL16 'dev/k3-work/testa/own.txt'
echo "done: $W"
