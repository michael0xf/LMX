#!/bin/sh
# review_wrapper.sh (reviewer, 26 December 2026): runs the prepare WRAPPER (tools/lm3/case/prepare_case_new.sh, with the case program v2 as
# LMX_PREPARE) on FIVE fixtures chosen for the review, and compares its standard output, standard error, code and run-folder tree with the
# fixture's expected/ (what the old tools/lmx_dev/prepare_case.sh gave). The command of each fixture is its own cmd file with the old
# script's path replaced by the wrapper's. The five: OK01 (success, tree), OK03 (success with packages, rows file), R02 (code 20 to stdout),
# R06 (awk code 3 becomes 2), R09 (a file whose name begins with a dash: the program's silent refusal, then the old way). Nothing in
# fixtures/, expected/, the old scripts, tools/, build/ or build2/ is changed. The run folders are /tmp/helper-case-program/review (WSL).
# In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/review_wrapper.sh"
set -u
LC_ALL=C
export LC_ALL
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program
F=$D/fixtures
K=$F/_kit
TOOLS=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev
PROD=/tmp/helper-case-program/bin/v2
RUN=/tmp/helper-case-program/review
OUT=$D/REVIEW-RUNS.tsv
TAB=$(printf '\t')
[ -x "$PROD" ] || { echo "no product $PROD" >&2; exit 2; }
rm -rf "$RUN"
mkdir -p "$RUN" || exit 2

# setup NAME: the run folder of a fixture, made as run_fixtures.sh makes it
setup() {
    f=$F/$1
    W=$RUN/$1
    rm -rf "$W"
    mkdir -p "$W" || exit 2
    cp -R "$K/vendor" "$W/vendor" || exit 2
    cp "$K/driver.sh" "$W/driver.sh" || exit 2
    [ -d "$f/tree-in/kernel3" ] || cp -R "$K/kernel3" "$W/kernel3" || exit 2
    if [ -d "$f/tree-in" ]; then cp -R "$f/tree-in/." "$W/" || exit 2; fi
    if [ -f "$f/links" ]; then
        while read -r lpath ltarget; do
            mkdir -p "$(dirname "$W/$lpath")" || exit 2
            ln -s "$ltarget" "$W/$lpath" || exit 2
        done < "$f/links"
    fi
    for s in "$W"/*.sh; do [ -f "$s" ] && chmod +x "$s"; done
    return 0
}

# tree_list DIR: the same listing as run_fixtures.sh writes into expected/tree.txt
tree_list() {
    ( cd "$1" && find . -mindepth 1 | sort | while IFS= read -r p; do
        if [ -L "$p" ]; then
            printf 'L %s -> %s\n' "$p" "$(readlink "$p")"
        elif [ -d "$p" ]; then
            printf 'D %s\n' "$p"
        elif [ -f "$p" ]; then
            printf 'F %s %s %s\n' "$p" "$(wc -c < "$p" | tr -d ' ')" "$(sha256sum < "$p" | cut -d' ' -f1)"
        else
            printf 'O %s\n' "$p"
        fi
    done )
}

# one NAME: the wrapper on the fixture's own command, then the comparison with the old script's expected/ files
one() {
    n=$1
    f=$F/$n
    W=$RUN/$n
    setup "$n"
    cmd=$(sed "s|/tools/lmx_dev/prepare_case.sh|/tools/lm3/case/prepare_case_new.sh|" "$f/cmd")
    ( cd "$W" && env -i PATH=/usr/local/bin:/usr/bin:/bin LC_ALL=C LMX_DEV_TOOLS="$TOOLS" LMX_PREPARE="$PROD" sh -c "$cmd" ) > "$RUN/$n.out" 2> "$RUN/$n.err"
    code=$?
    echo "$code" > "$RUN/$n.code"
    tree_list "$W" > "$RUN/$n.tree"
    sx=$(cat "$f/expected/exit")
    so=same; cmp -s "$RUN/$n.out" "$f/expected/stdout" || so=differs
    se=same; cmp -s "$RUN/$n.err" "$f/expected/stderr" || se=differs
    ex=same; [ "$code" = "$sx" ] || ex=differs
    trs=same; cmp -s "$RUN/$n.tree" "$f/expected/tree.txt" || trs=differs
    id=yes
    if [ "$so" != same ] || [ "$se" != same ] || [ "$ex" != same ] || [ "$trs" != same ]; then id=no; fi
    out1=$(head -n 1 "$RUN/$n.out" | tr '\t' ' ' | cut -c1-100)
    err1=$(head -n 1 "$RUN/$n.err" | tr '\t' ' ' | cut -c1-140)
    errlast=$(tail -n 1 "$RUN/$n.err" | tr '\t' ' ' | cut -c1-140)
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$n" "$id" "$so" "$se" "$ex" "$trs" "$code" "$sx" "$out1" "$err1" "$errlast" >> "$OUT"
    echo "$n: identical=$id stdout=$so stderr=$se exit=$ex(wrapper $code, expected $sx) tree=$trs"
}

printf 'case\tidentical\tstdout\tstderr\texit\ttree\twrapper_exit\texpected_exit\twrapper_stdout_line1\twrapper_stderr_line1\twrapper_stderr_last\n' > "$OUT"
one OK01-prepare-entry-long
one OK03-prepare-packages-ok
one R02-prepare-no-entry-no-root
one R06-prepare-recipe-target-shape
one R09-prepare-dash-named-file-not-refused
echo "review runs written: $OUT"
