#!/bin/sh
# run_compare.sh (helper, 26 December 2026): compares the case program (product v2, built from prepare.lm2) with the old scripts, one
# case a line of the list at the end. A case is a fixture of this folder (fixtures/<case>/: the old command in cmd, its recorded output
# in expected/). WORDS are the protocol words that the old command's arguments and environment map to, as tools/lm3/case/prepare_case_new.sh
# builds its words (NOTES-COMPARE.md gives the derivation of every line). The fixture's run folder is made as run_fixtures.sh makes it,
# the program runs in it with the words on standard input, and its standard output, standard error, code and the run folder's tree are
# compared with expected/. PYARGS is the closure reference: case_closure.py run on the same folder with the arguments the old script gave
# it, after the program ran (NONE where the old script never reached python's closure). Each word: @RUN@ is the run folder of the case and
# EMPTY is an empty line; the words of OK07 and R22 are stand-ins (see NOTES-COMPARE.md). Writes COMPARE.tsv and COMPARE-COUNTS.txt.
# It changes no expected file, no old script and nothing in build/ or build2/. The run outputs stay in /tmp/helper-case-program/cmp (WSL).
# In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/run_compare.sh"
set -u
LC_ALL=C
export LC_ALL
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program
F=$D/fixtures
K=$F/_kit
TOOLS=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev
PROD=/tmp/helper-case-program/bin/v2
RUN=/tmp/helper-case-program/run
CMP=/tmp/helper-case-program/cmp
TAB=$(printf '\t')
OUT=$D/COMPARE.tsv
COUNTS=$D/COMPARE-COUNTS.txt
[ -x "$PROD" ] || { echo "no product $PROD" >&2; exit 2; }
rm -rf "$CMP"
mkdir -p "$CMP" || exit 2

# the old scripts are the ones the recorded outputs came from (their hashes, in WSL, where the paths exist)
echo "old scripts: $(cd "$D" && sha256sum -c old-scripts.sha256 2>&1 | tr '\n' ' ')"
# the recorded expected files are the ones cases.tsv names (stdout, stderr, exit, tree)
integrity=$(tail -n +2 "$D/cases.tsv" | while IFS="$TAB" read -r n s a e so se te; do
    g1=$(sha256sum < "$F/$n/expected/stdout" | cut -d' ' -f1)
    g2=$(sha256sum < "$F/$n/expected/stderr" | cut -d' ' -f1)
    g3=$(sha256sum < "$F/$n/expected/tree.txt" | cut -d' ' -f1)
    g4=$(cat "$F/$n/expected/exit")
    if [ "$g1" = "$so" ] && [ "$g2" = "$se" ] && [ "$g3" = "$te" ] && [ "$g4" = "$e" ]; then echo ok; else echo "MISMATCH $n"; fi
done | sort | uniq -c)
echo "expected files against cases.tsv:"
echo "$integrity"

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

# desc FILE: the first line of FILE (tabs blanked, cut to 80 characters) and its line count, or empty
desc() {
    if [ -s "$1" ]; then
        printf "'%s' (%s lines)" "$(head -n 1 "$1" | tr '\t' ' ' | cut -c1-80)" "$(wc -l < "$1" | tr -d ' ')"
    else
        printf 'empty'
    fi
}

# one CASE WORDS PYARGS: the program on the protocol WORDS in the case's run folder; then the closure reference on PYARGS
one() {
    n=$1
    words=$2
    pyargs=$3
    f=$F/$n
    W=$RUN/$n
    setup "$n"
    inp=$CMP/$n.in
    : > "$inp"
    for t in $words; do
        case $t in
            EMPTY) printf '\n' >> "$inp" ;;
            *) printf '%s\n' "$(printf '%s' "$t" | sed "s|@RUN@|$W|g")" >> "$inp" ;;
        esac
    done
    ( cd "$W" && env -i PATH=/usr/local/bin:/usr/bin:/bin LC_ALL=C timeout 60 "$PROD" < "$inp" > "$CMP/$n.out" 2> "$CMP/$n.err" )
    code=$?
    echo "$code" > "$CMP/$n.code"
    tree_list "$W" > "$CMP/$n.tree"
    if [ "$pyargs" = NONE ]; then
        cl="n/a (no python closure reference for this case)"
        pcode=-
    else
        set --
        for t in $pyargs; do
            case $t in
                EMPTY) set -- "$@" "" ;;
                *) set -- "$@" "$(printf '%s' "$t" | sed "s|@RUN@|$W|g")" ;;
            esac
        done
        ( cd "$W" && env -i PATH=/usr/local/bin:/usr/bin:/bin LC_ALL=C timeout 60 python3 -B "$TOOLS/case_closure.py" "$@" > "$CMP/$n.py.out" 2> "$CMP/$n.py.err" )
        pcode=$?
        if cmp -s "$CMP/$n.out" "$CMP/$n.py.out"; then cl=same; else cl=differs; fi
        cl="$cl (program $code, python $pcode)"
    fi
    sx=$(cat "$f/expected/exit")
    so=same; cmp -s "$CMP/$n.out" "$f/expected/stdout" || so=differs
    se=same; cmp -s "$CMP/$n.err" "$f/expected/stderr" || se=differs
    ex=same; [ "$code" = "$sx" ] || ex=differs
    trs=same; cmp -s "$CMP/$n.tree" "$f/expected/tree.txt" || trs=differs
    id=yes
    if [ "$so" != same ] || [ "$se" != same ] || [ "$ex" != same ] || [ "$trs" != same ]; then id=no; fi
    fd=none
    if [ "$so" = differs ]; then
        fd="stdout: program $(desc "$CMP/$n.out"); shell $(desc "$f/expected/stdout")"
    elif [ "$se" = differs ]; then
        fd="stderr: program $(desc "$CMP/$n.err"); shell $(desc "$f/expected/stderr")"
    elif [ "$ex" = differs ]; then
        fd="exit: program $code; shell $sx"
    elif [ "$trs" = differs ]; then
        # the first line of diff that is only in one of the two listings (diff needs no sorted lines: tree.txt is sorted by path)
        line=$(diff "$f/expected/tree.txt" "$CMP/$n.tree" | grep -m 1 '^[<>]')
        case $line in
            '> '*) line=${line#'> '}; fd="tree: program only $(printf '%s' "$line" | awk '{print $1, $2, $3}')" ;;
            *) line=${line#'< '}; fd="tree: shell only $(printf '%s' "$line" | awk '{print $1, $2, $3}')" ;;
        esac
    fi
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$n" "$id" "$so" "$se" "$ex" "$trs" "$cl" "$code" "$sx" "$fd" >> "$OUT"
    echo "$n: identical=$id stdout=$so stderr=$se exit=$ex(program $code, shell $sx) tree=$trs closure=$cl"
}

printf 'case\tidentical\tstdout\tstderr\texit\ttree\tclosure_vs_python\tprogram_exit\tshell_exit\tfirst_difference\n' > "$OUT"

# ---- the success controls (the old command gives exit 0)
one OK01-prepare-entry-long '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one OK02-prepare-root-code-no-entry '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one OK03-prepare-packages-ok '@RUN@/case prog.lm2 - sources.packages linux vendor 1 libs/pkgA pkgA' '@RUN@/case prog.lm2'
one OK04-prepare-csources-targets '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one OK05-case-closure-two-args 'case prog.lm2 - - linux - 0' 'case prog.lm2'
one OK06-case-closure-three-args 'libraries/mylib/tests prog.lm2 libraries/mylib - linux - 0' 'libraries/mylib/tests prog.lm2 libraries/mylib'
one OK07-packages-write-ok 'libs/pkgA pkgA.lm2 - rows.tsv linux - 1 libs/pkgA pkgA' NONE
one OK08-prepare-inc-folder-copied '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one OK09-prepare-short-way '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'

# ---- the refusals (R01..R33 are the rows of the catalogue in file order; b-suffixed are variants)
one R01-prepare-no-file '@RUN@/case missing.lm2 - - linux - 0' NONE
one R01b-prepare-no-kernel-folder '@RUN@/case prog.lm2 - - linux - 0' NONE
one R02-prepare-no-entry-no-root '@RUN@/case noroot.lm2 - - linux - 0' NONE
one R03-prepare-package-folder-missing '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/nosuch nosuch' NONE
one R04-prepare-two-files-same-name '@RUN@/libraries/mylib/tests prog.lm2 @RUN@/libraries/mylib - linux - 0' '@RUN@/libraries/mylib/tests prog.lm2 @RUN@/libraries/mylib'
one R05-prepare-sources-no-recipe '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R06-prepare-recipe-target-shape '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R07-prepare-closure-python-fails '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R07b-prepare-closure-tool-fails '@RUN@/case prog.lm2 - - linux - 0' NONE
one R08-prepare-packages-sh-unsourceable '@RUN@/case prog.lm2 - - linux - 0' NONE
one R09-prepare-dash-named-file-not-refused '@RUN@ EMPTY - - linux - 0' '@RUN@ EMPTY'
one R10-prepare-sources-is-file '@RUN@/case prog.lm2 - - linux - 0' NONE
one R11-prepare-sources-packages-is-dir '@RUN@/case prog.lm2 - - linux - 0' NONE
one R12-prepare-package-module-mkdir-fails '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgA pkgA' NONE
one R13-prepare-second-package-fails '@RUN@/case prog.lm2 - sources.packages linux - 2 libs/pkgA pkgA libs/pkgB pkgB' NONE
one R14-prepare-test-cp-fails '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R15-prepare-inc-folder-cp-fails '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R16-prepare-kernel-mkdir-fails '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R17-prepare-kernel-cp-no-modules '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R18-prepare-recipe-write-fails '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R19-prepare-program-write-fails '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R20-prepare-program-cp-fails '@RUN@/case prog.lm2 - - linux - 0' '@RUN@/case prog.lm2'
one R21-packages-place-no-LMX_LIBRARIES '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgA pkgA' NONE
one R22-packages-write-no-folder 'kernel3 recipe.lm2 - rows.tsv linux - 1 nosuchdir pkgA' NONE
one R23-packages-defines-bad-row '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR1 pkgR1' NONE
one R24-packages-defines-two-rows '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR2 pkgR2' NONE
one R25-packages-library-is-path '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR3 pkgR3' NONE
one R26-packages-include-folder-missing '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR5 pkgR5' NONE
one R27-packages-source-file-missing '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR6 pkgR6' NONE
one R28-packages-defines-printf-fails '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgW pkgW' NONE
one R29-packages-folder-printf-fails '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgF pkgF' NONE
one R30-packages-libraries-printf-fails '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgL pkgL' NONE
one R31-packages-include-printf-fails '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgI pkgI' NONE
one R32-packages-source-printf-fails '@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgS pkgS' NONE
one R33-case-closure-one-arg 'case' 'case'
one R33b-case-closure-no-arg '' ''

# ---- the counts (the rows of the table, the success controls among them)
rows=$(tail -n +2 "$OUT")
total=$(printf '%s\n' "$rows" | grep -c .)
yes=$(printf '%s\n' "$rows" | awk -F'\t' '$2=="yes"' | grep -c .)
okn=$(printf '%s\n' "$rows" | awk -F'\t' '$1 ~ /^OK/' | grep -c .)
oky=$(printf '%s\n' "$rows" | awk -F'\t' '$1 ~ /^OK/ && $2=="yes"' | grep -c .)
{
    echo "cases: $total"
    echo "identical (stdout, stderr, exit and tree all the same): $yes"
    echo "different: $((total - yes))"
    echo "success controls (OK): $okn, identical: $oky"
    echo "stdout differs: $(printf '%s\n' "$rows" | awk -F'\t' '$3=="differs"' | grep -c .)"
    echo "stderr differs: $(printf '%s\n' "$rows" | awk -F'\t' '$4=="differs"' | grep -c .)"
    echo "exit differs: $(printf '%s\n' "$rows" | awk -F'\t' '$5=="differs"' | grep -c .)"
    echo "tree differs: $(printf '%s\n' "$rows" | awk -F'\t' '$6=="differs"' | grep -c .)"
    echo "closure differs from python: $(printf '%s\n' "$rows" | awk -F'\t' '$7 ~ /^differs/' | grep -c .)"
    echo "closure same as python: $(printf '%s\n' "$rows" | awk -F'\t' '$7 ~ /^same/' | grep -c .)"
    echo "closure not compared: $(printf '%s\n' "$rows" | awk -F'\t' '$7 ~ /^n\/a/' | grep -c .)"
} > "$COUNTS"
cat "$COUNTS"
echo "report: $OUT"
