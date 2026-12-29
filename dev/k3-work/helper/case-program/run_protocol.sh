#!/bin/sh
# run_protocol.sh PRODUCT (helper, 26 December 2026): runs the case program (a product built by build_program.sh, in /tmp/helper-case-program/bin)
# on the protocol of tools/lm3/README.md (seven words and N pairs, one a line) for each case of the fixtures, and compares its standard output,
# standard error and code with the shell's recorded output (fixtures/<name>/expected: prepare_case.sh, packages.sh, case_closure.py run on the
# same trees). The run folders are /tmp/helper-case-program/run/<name>, the same as run_fixtures.sh uses, so the paths in the words agree.
# Where the words differ on purpose (a silent refusal of the program where the shell prints its own words, or a code the wrapper turns into 2),
# the line says so: the report is the evidence, the NOTES.md file is the reading.
# In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/run_protocol.sh v1"
set -u
LC_ALL=C
export LC_ALL
NAME=${1:?usage: run_protocol.sh PRODUCT-NAME}
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program
F=$D/fixtures
K=$F/_kit
TOOLS=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev
PROD=/tmp/helper-case-program/bin/$NAME
RUN=/tmp/helper-case-program/run
PR=/tmp/helper-case-program/prot
[ -x "$PROD" ] || { echo "no product $PROD" >&2; exit 2; }
rm -rf "$PR"
mkdir -p "$PR" || exit 2
REPORT=$PR/report.txt
: > "$REPORT"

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
}

# proto NAME WORD...: the protocol input of the case, one word a line (the words are written as given)
proto() {
    p=$1
    shift
    printf '%s\n' "$@" > "$PR/$p.in"
}

# go NAME FIXTURE [CWD]: runs the program in the case's run folder (the fixture's folder, or CWD) and compares with the fixture's expected output
go() {
    n=$1
    fx=$2
    W=${3:-$RUN/${fx:-$n}}
    mkdir -p "$W" || exit 2
    ( cd "$W" && env -i PATH=/usr/bin:/bin LC_ALL=C timeout 60 "$PROD" < "$PR/$n.in" > "$PR/$n.out" 2> "$PR/$n.err" )
    code=$?
    printf '%s\n' "$code" > "$PR/$n.code"
    line="$n: program exit=$code"
    if [ -n "$fx" ] && [ -f "$F/$fx/expected/exit" ]; then
        ex=$(cat "$F/$fx/expected/exit")
        line="$line (shell $ex)"
        if [ "$code" = "$ex" ]; then line="$line exit=SAME"; else line="$line exit=DIFF"; fi
        if cmp -s "$PR/$n.err" "$F/$fx/expected/stderr"; then line="$line stderr=SAME"; else line="$line stderr=DIFF"; fi
        if [ -s "$F/$fx/expected/stdout" ] || [ -s "$PR/$n.out" ]; then
            if cmp -s "$PR/$n.out" "$F/$fx/expected/stdout"; then line="$line stdout=SAME"; else line="$line stdout=DIFF"; fi
        fi
    fi
    line="$line | err: $(head -n 1 "$PR/$n.err" | cut -c1-150)"
    echo "$line" | tee -a "$REPORT"
}

# ---- the refusals of the fixtures (the shell's words are the fixtures' expected output)
setup R01-prepare-no-file
proto R01 "$RUN/R01-prepare-no-file/case" missing.lm2 - - linux - 0
go R01 R01-prepare-no-file

setup R03-prepare-package-folder-missing
proto R03 "$RUN/R03-prepare-package-folder-missing/case" prog.lm2 - "$RUN/R03-prepare-package-folder-missing/sources.packages" linux - 1 libs/nosuch nosuch
go R03 R03-prepare-package-folder-missing

setup R04-prepare-two-files-same-name
proto R04 "$RUN/R04-prepare-two-files-same-name/libraries/mylib/tests" prog.lm2 "$RUN/R04-prepare-two-files-same-name/libraries/mylib" - linux - 0
go R04 R04-prepare-two-files-same-name

setup R07-prepare-closure-python-fails
proto R07 "$RUN/R07-prepare-closure-python-fails/case" prog.lm2 - - linux - 0
go R07 R07-prepare-closure-python-fails

setup R21-packages-place-no-LMX_LIBRARIES
proto R21 "$RUN/R21-packages-place-no-LMX_LIBRARIES/case" prog.lm2 - "$RUN/R21-packages-place-no-LMX_LIBRARIES/sources.packages" linux - 1 libs/pkgA pkgA
go R21 R21-packages-place-no-LMX_LIBRARIES

for k in R23:pkgR1:R23-packages-defines-bad-row R24:pkgR2:R24-packages-defines-two-rows R25:pkgR3:R25-packages-library-is-path R26:pkgR5:R26-packages-include-folder-missing R27:pkgR6:R27-packages-source-file-missing; do
    id=${k%%:*}
    rest=${k#*:}
    pkg=${rest%%:*}
    fx=${rest#*:}
    setup "$fx"
    proto "$id" "$RUN/$fx/case" prog.lm2 - "$RUN/$fx/sources.packages" linux - 1 "libs/$pkg" "$pkg"
    go "$id" "$fx"
done

# the fixtures whose shell words are the shell's own printf (silent in the program; see NOTES.md)
for k in R28:pkgW:R28-packages-defines-printf-fails R29:pkgF:R29-packages-folder-printf-fails R30:pkgL:R30-packages-libraries-printf-fails R31:pkgI:R31-packages-include-printf-fails R32:pkgS:R32-packages-source-printf-fails; do
    id=${k%%:*}
    rest=${k#*:}
    pkg=${rest%%:*}
    fx=${rest#*:}
    setup "$fx"
    proto "$id" "$RUN/$fx/case" prog.lm2 - "$RUN/$fx/sources.packages" linux - 1 "libs/$pkg" "$pkg"
    go "$id" "$fx"
done

# R33: the closure with too few words (the program reads 7 words and N pairs; a missing word is its refusal, code 2)
proto R33 "$RUN/R33b/case"
go R33 ""

# ---- success controls: the closure's names (case_closure.py's output is the fixture's stdout)
setup OK05-case-closure-two-args
proto OK05 "$RUN/OK05-case-closure-two-args/case" prog.lm2 - - linux - 0
go OK05 OK05-case-closure-two-args

setup OK06-case-closure-three-args
proto OK06 "$RUN/OK06-case-closure-three-args/libraries/mylib/tests" prog.lm2 "$RUN/OK06-case-closure-three-args/libraries/mylib" - linux - 0
go OK06 OK06-case-closure-three-args

setup OK03-prepare-packages-ok
proto OK03 "$RUN/OK03-prepare-packages-ok/case" prog.lm2 - "$RUN/OK03-prepare-packages-ok/sources.packages" linux "$RUN/OK03-prepare-packages-ok/vendor" 1 libs/pkgA pkgA
go OK03 "" "$RUN/OK03-prepare-packages-ok"
# the rows file of the program against the shell's rows file (its tree line in the fixture's expected/tree.txt)
shell_rows=$(grep '^F ./sources.packages ' "$F/OK03-prepare-packages-ok/expected/tree.txt" | cut -d' ' -f3,4)
prog_rows=$(wc -c < "$RUN/OK03-prepare-packages-ok/sources.packages" | tr -d ' ')
prog_rows="$prog_rows $(sha256sum < "$RUN/OK03-prepare-packages-ok/sources.packages" | cut -d' ' -f1)"
if [ "$shell_rows" = "$prog_rows" ]; then echo "OK03 rows file: SAME ($shell_rows)" | tee -a "$REPORT"; else echo "OK03 rows file: DIFF shell=[$shell_rows] program=[$prog_rows]" | tee -a "$REPORT"; fi

# ---- new controls (no fixture): the empty first file, a folder named like the first file, an empty library .def
W=$RUN/N1-empty-first
rm -rf "$W"; mkdir -p "$W/case" && : > "$W/case/empty.lm2" || exit 2
proto N1 "$W/case" empty.lm2 - - linux - 0
go N1 "" "$W"
echo "N1 python closure: $(cd "$W" && python3 -B $TOOLS/case_closure.py "$W/case" empty.lm2 | tr '\n' ' ')" | tee -a "$REPORT"

W=$RUN/N3-first-is-dir
rm -rf "$W"; mkdir -p "$W/case/dirx.lm2" || exit 2
proto N3 "$W/case" dirx.lm2 - - linux - 0
go N3 "" "$W"

# N5: a source word that is not ./ with LMX_LIBRARIES unset (the sources variant of packages.sh:51)
W=$RUN/N5-source-no-libdir
rm -rf "$W"; mkdir -p "$W/case" "$W/libs/pkgS5" || exit 2
printf 'vendorsrc.c\n' > "$W/libs/pkgS5/pkgS5.sources"
printf 'x\n' > "$W/case/prog.lm2"
proto N5 "$W/case" prog.lm2 - "$W/sources.packages" linux - 1 libs/pkgS5 pkgS5
go N5 "" "$W"

W=$RUN/N4-empty-def
rm -rf "$W"; mkdir -p "$W/case" "$W/libs/pkgE" || exit 2
printf 'linux.libraries=lib1\n' > "$W/libs/pkgE/pkgE.defines"
: > "$W/libs/pkgE/lib1.def"
printf 'int x;\n' > "$W/case/prog.lm2"
proto N4 "$W/case" prog.lm2 - "$W/sources.packages" linux - 1 libs/pkgE pkgE
go N4 "" "$W"
echo "N4 rows: $(cat "$W/sources.packages" 2>/dev/null | tr '\n' '|')" | tee -a "$REPORT"

# the words of each case: its standard output (first lines) and its standard error (first lines), so that the report can be read in one place
for o in "$PR"/*.out; do
    n=$(basename "$o" .out)
    echo "--- $n stdout:"
    head -n 4 "$o" | cut -c1-200
    echo "--- $n stderr:"
    head -n 3 "$PR/$n.err" | cut -c1-300
done
echo "report: $REPORT"
