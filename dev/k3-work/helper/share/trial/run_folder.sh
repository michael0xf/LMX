#!/bin/sh
# helper, 26 December 2026: the folder rows (F-AG1..4, F-OK, F-Q1, F-BS, F-CY) for the share program (K3S_KIND=folder) and for
# tools/k3_share.sh as it is on origin/main. Each run is on a fresh base: a bare origin, and the checkout NAME/a with tools/k3_share.sh
# and tools/k3_take.sh copied from origin/main (git show), and the work in dev/k3-work/testa. The script runs under sh (dash in WSL)
# and under bash; the program runs once. The stdout of the script and of the program are compared with the ON MAIN hash replaced
# by HASH (two runs make two commits). Lines are printed with printf, so that escapes in a path are not expanded.
# Trial repositories only (bare, under W below); the real checkout is only read (git show, rev-parse).
# Usage (in WSL, through room_wsl.sh):  sh run_folder.sh [PROGRAM]
set -u
PROG=${1:-/tmp/share-trial-helper/cases/share4/product/lmx}
MAIN=${K3_MAIN:-/mnt/c/Nyasha_Planet/LMX}
W=${K3_TRIAL_DIR:-/tmp/share-trial-helper/trial5}
[ -x "$PROG" ] || { echo "no program at $PROG"; exit 2; }
rm -rf "$W" && mkdir -p "$W/scripts" || exit 2
git -C "$MAIN" show origin/main:tools/k3_share.sh > "$W/scripts/k3_share.sh" || exit 2
git -C "$MAIN" show origin/main:tools/k3_take.sh > "$W/scripts/k3_take.sh" || exit 2
echo "real checkout origin/main before: $(git -C "$MAIN" rev-parse --short origin/main)"

# a fresh base under $W/NAME: a bare origin, the checkout NAME/a (with the script and take in tools/), and the work on own.txt
base() {
    bd=$W/$1
    mkdir -p "$bd" && git init -q --bare -b main "$bd/remote.git" || exit 2
    git clone -q "$bd/remote.git" "$bd/a" 2>/dev/null || exit 2
    cd "$bd/a" || exit 2
    git symbolic-ref HEAD refs/heads/main
    git config user.name tester-a && git config user.email a@test.invalid && git config core.quotePath false
    mkdir -p dev/k3-work/testa tools
    cp "$W/scripts/k3_share.sh" "$W/scripts/k3_take.sh" tools/
    printf '* text=auto eol=lf\n' > .gitattributes
    printf 'keep one\n' > keep.txt; printf 'change one\n' > change.txt
    printf 'own\n' > dev/k3-work/testa/own.txt
    git add -A && git commit -q -m base && git push -q origin main 2>/dev/null
    cd "$W" || exit 2
}

# the change of a row on top of the base, in the checkout DIR: an own change of own.txt, and for the name rows a file of its own name
prep() {
    printf 'own change %s\n' "$1" >> "$2/dev/k3-work/testa/own.txt"
    case $1 in
        F-Q1) printf 'quote row\n' > "$2/dev/k3-work/testa/q\"uote.txt" ;;
        F-BS) printf 'backslash row\n' > "$2/dev/k3-work/testa/back\\slash.txt" ;;
        F-CY) printf 'cyrillic row\n' > "$2/dev/k3-work/testa/заметка.txt" ;;
    esac
}

# the names that main changed since BEFORE, joined by ';' (git's -z list: raw names, whatever characters they hold)
names() { git --git-dir="$1" diff --no-renames --name-only -z "$2" main 2>/dev/null | tr '\000' '\n' | sed '/^$/d' | tr '\n' ';' | sed 's/;$//'; }
# stdout with the hash of an ON MAIN line replaced by HASH (two runs make two commits with two hashes)
norm() { sed 's/ON MAIN [0-9a-f]\{7,\}/ON MAIN HASH/' "$1"; }
# the size in bytes of a file
nb() { wc -c < "$1" | tr -d ' '; }

# the script under one shell, on a fresh base: sets SC (exit), SCH (main same|changed), SCO and SCE (its stdout and stderr files), SCN (the names main changed)
script_run() {
    id=$1; shname=$2; agent=$3; msg=$4
    base "$id-$shname"; sd=$W/$id-$shname; sa=$sd/a; sr=$sd/remote.git
    prep "$id" "$sa"
    sb=$(git --git-dir="$sr" rev-parse main)
    ( cd "$sa" && "$shname" tools/k3_share.sh "$agent" "$msg" > "$sd/out.txt" 2> "$sd/err.txt" ); SC=$?
    sx=$(git --git-dir="$sr" rev-parse main)
    SCH=$([ "$sb" = "$sx" ] && echo same || echo changed)
    SCN=$(names "$sr" "$sb")
    SCO=$sd/out.txt; SCE=$sd/err.txt
}

# the program on a fresh base: sets PC (exit), PCH (main same|changed), PCO and PCE (its stdout and stderr files), PCN (the names main changed)
prog_run() {
    id=$1; agent=$2; msg=$3
    base "$id-P"; pd=$W/$id-P; pa=$pd/a; pr=$pd/remote.git
    prep "$id" "$pa"
    pb=$(git --git-dir="$pr" rev-parse main)
    ( cd "$pa" && K3S_KIND=folder K3S_AGENT="$agent" K3S_MESSAGE="$msg" "$PROG" > "$pd/out.txt" 2> "$pd/err.txt" ); PC=$?
    px=$(git --git-dir="$pr" rev-parse main)
    PCH=$([ "$pb" = "$px" ] && echo same || echo changed)
    PCN=$(names "$pr" "$pb")
    PCO=$pd/out.txt; PCE=$pd/err.txt
}

# one row: the script under sh and under bash, then the program; one line for the row
row() {
    id=$1; agent=$2; msg=$3
    script_run "$id" sh "$agent" "$msg"; s1=$SC; s1h=$SCH; s1o=$SCO; s1e=$SCE; s1n=$SCN
    script_run "$id" bash "$agent" "$msg"; s2=$SC; s2h=$SCH; s2o=$SCO; s2e=$SCE; s2n=$SCN
    prog_run "$id" "$agent" "$msg"
    norm "$s1o" > "$W/$id.sh.n"; norm "$s2o" > "$W/$id.bash.n"; norm "$PCO" > "$W/$id.prog.n"
    same_b=no; cmp -s "$W/$id.bash.n" "$W/$id.prog.n" && same_b=yes
    same_d=no; cmp -s "$W/$id.sh.n" "$W/$id.prog.n" && same_d=yes
    extra=
    [ "$same_b" = no ] && extra="$extra | bash first: $(head -n 1 "$s2o" | cut -c1-90)"
    [ "$same_d" = no ] && extra="$extra | sh first: $(head -n 1 "$s1o" | cut -c1-90)"
    e1=$(nb "$s1e"); e2=$(nb "$s2e"); e3=$(nb "$PCE")
    [ "$e1$e2$e3" = 000 ] || extra="$extra | stderr bytes sh $e1 bash $e2 program $e3"
    [ -n "$s1n$s2n$PCN" ] && extra="$extra | main names: sh $s1n bash $s2n program $PCN"
    printf '%s\n' "$id: script sh exit $s1 (main $s1h), bash exit $s2 (main $s2h) | program exit $PC (main $PCH) | stdout = program: bash $same_b, sh $same_d | first: $(head -n 1 "$PCO" | cut -c1-90)$extra"
}

row F-AG1 '.' "folder row F-AG1"
row F-AG2 '..' "folder row F-AG2"
row F-AG3 'a/b' "folder row F-AG3"
row F-AG4 'a b' "folder row F-AG4"
row F-OK testa "folder row F-OK"
row F-Q1 testa "folder row F-Q1"
row F-BS testa "folder row F-BS"
row F-CY testa "folder row F-CY"
echo "real checkout origin/main after: $(git -C "$MAIN" rev-parse --short origin/main)"
echo "done: $W"
