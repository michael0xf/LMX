#!/bin/sh
# build_fixtures.sh (helper, 26 December 2026): writes the inputs of the fixtures for the refusals of prepare_case.sh, packages.sh
# and case_closure.py (dev/k3-work/finder/REFUSALS-THREE-SCRIPTS-20261226.tsv) and of their success controls. It runs nothing:
# run_fixtures.sh runs the old scripts in WSL (through the room) and writes each fixture's expected/ from their own output.
# Numbering: R01..R33 are the rows of the TSV in file order (R01 is file line 3, R33 is file line 35); b-suffixed fixtures are extra
# variants of a row; OK01..OK09 are success controls.
# A fixture folder holds:
#   tree-in/           what the run folder starts from: the case folder, the packages, the sources a case finds there; a kernel3/
#                      here replaces the kit's kernel folder for that fixture only
#   links              symbolic links of the run folder, "<path> <target>" a line (a target that is missing makes a write fail)
#   script, args, cmd  the old script, its exact arguments, and the command line (run from the run folder, with an empty environment)
#   about              the TSV row the fixture reproduces, and what it does
set -eu
D=$(cd "$(dirname "$0")" && pwd)
F=$D/fixtures
rm -rf "$F"
mkdir -p "$F/_kit/kernel3/kernel" "$F/_kit/vendor/decnumber"
PREP=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh
PKG=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/packages.sh
CLO=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/case_closure.py

# the kit: a kernel folder with two modules and a recipe, a vendor folder, and the driver that calls one packages.sh function
cat > "$F/_kit/kernel3/kernel/alpha.lm2" <<'EOF'
# a module of the kernel (fixture kit): prepare copies every module of kernel/ into the sources
Alpha:
    value: int
EOF
cat > "$F/_kit/kernel3/kernel/beta.lm2" <<'EOF'
Beta:
    value: int
EOF
cat > "$F/_kit/kernel3/recipe.lm2" <<'EOF'
recipe:
    components: kernel
    product: "lmx.c"
    targets:
        default:
            switches: "-pthread"
            libraries: "m"
        win:
            switches: "-Werror"
            libraries: ""
    checks:
EOF
cat > "$F/_kit/vendor/decnumber/decQuad.c" <<'EOF'
/* a C file of a library (fixture kit): a case names it; prepare writes the name into the recipe and does not read the file */
EOF
cat > "$F/_kit/driver.sh" <<'EOF'
#!/bin/sh
# driver.sh (fixture kit): calls one function of packages.sh with the arguments given; the exit status is the function's
#   sh driver.sh <packages.sh> <function> [arguments]
. "$1" || exit 2
shift
"$@"
EOF

# mk NAME SCRIPT ARGS CMD ABOUT: the fixture's script, its arguments, its command line and what it reproduces
mk() {
    mkdir -p "$F/$1/tree-in" "$F/$1/expected"
    printf '%s\n' "$2" > "$F/$1/script"
    printf '%s\n' "$3" > "$F/$1/args"
    printf '%s\n' "$4" > "$F/$1/cmd"
    printf '%s\n' "$5" > "$F/$1/about"
}
# put NAME PATH: a file of tree-in, its text on stdin
put() {
    mkdir -p "$(dirname "$F/$1/tree-in/$2")"
    cat > "$F/$1/tree-in/$2"
}
# kitfile NAME PATH: a file of the kit, copied into tree-in
kitfile() {
    mkdir -p "$(dirname "$F/$1/tree-in/$2")"
    cp "$F/_kit/$2" "$F/$1/tree-in/$2"
}
# kernel NAME: the kit's kernel3 folder copied into tree-in (the run then uses this copy and not the kit's)
kernel() {
    mkdir -p "$F/$1/tree-in"
    cp -R "$F/_kit/kernel3" "$F/$1/tree-in/kernel3"
}
# mklink NAME PATH TARGET: a symbolic link of the run folder
mklink() {
    mkdir -p "$F/$1"
    printf '%s %s\n' "$2" "$3" >> "$F/$1/links"
}
# plain NAME: the case folder with a case file that has no module of its own
plain() {
    put "$1" case/prog.lm2 <<'EOF'
# a case with no module of its own: the entry is the only file the closure brings
Case:
    run:
        return: int
EOF
}
# beta NAME: the case folder with a case file that calls Beta, which is a module of the case folder
beta() {
    put "$1" case/prog.lm2 <<'EOF'
# a case whose entry calls Beta, a module of the case folder (beta.lm2)
Case:
    run:
        return: int
        Beta\value()
EOF
    put "$1" case/beta.lm2 <<'EOF'
Beta:
    value: int
EOF
}
# pkgok NAME: the package pkgA of a case, with its module, its defines (a row per kind), its include folder and its C file
pkgok() {
    put "$1" libs/pkgA/pkgA.lm2 <<'EOF'
PkgA:
    value: int
EOF
    put "$1" libs/pkgA/pkgA.defines <<'EOF'
default.libraries=m
linux.defines=-DPKG_A
default.include=./inc
EOF
    put "$1" libs/pkgA/inc/pkgA.h <<'EOF'
/* a header of package pkgA (fixture) */
EOF
    put "$1" libs/pkgA/pkgA.sources <<'EOF'
./src.c
EOF
    put "$1" libs/pkgA/src.c <<'EOF'
/* the C file of package pkgA (fixture) */
EOF
}

# ---- prepare_case.sh: the refusals of its own lines (R01-R20; R02 is the exit 20 on stdout)
mk R01-prepare-no-file prepare_case.sh "kernel3 sources case/missing.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/missing.lm2 'Alpha\run'" \
    "R01 = TSV line 3, prepare_case.sh:27: FILE (case/missing.lm2) is not a file"
plain R01-prepare-no-file

mk R01b-prepare-no-kernel-folder prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R01 variant, prepare_case.sh:27: KERNEL3 (kernel3) has no kernel/ folder, only recipe.lm2"
plain R01b-prepare-no-kernel-folder
kitfile R01b-prepare-no-kernel-folder kernel3/recipe.lm2

mk R02-prepare-no-entry-no-root prepare_case.sh "kernel3 sources case/noroot.lm2 -" \
    "sh $PREP kernel3 sources case/noroot.lm2 -" \
    "R02 = TSV line 4, prepare_case.sh:29, stdout, exit 20: entry '-' and no line at column 0 is a call"
put R02-prepare-no-entry-no-root case/noroot.lm2 <<'EOF'
# no root code: no line at column 0 is a call
Case:
    run:
        return: int
EOF

mk R03-prepare-package-folder-missing prepare_case.sh \
    "LMX_CASE_PACKAGES=nosuch LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=nosuch LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R03 = TSV line 5, prepare_case.sh:40: the case names package nosuch and its folder libs/nosuch is missing"
plain R03-prepare-package-folder-missing
pkgok R03-prepare-package-folder-missing

mk R04-prepare-two-files-same-name prepare_case.sh "kernel3 sources libraries/mylib/tests/prog.lm2 'Case\run'" \
    "sh $PREP kernel3 sources libraries/mylib/tests/prog.lm2 'Case\run'" \
    "R04 = TSV line 6, prepare_case.sh:61: the closure brings the library's x.lm2 (../x.lm2) and the case's own x.lm2"
put R04-prepare-two-files-same-name libraries/mylib/x.lm2 <<'EOF'
# a module of the library mylib, one level above its tests folder: it defines Shared
Shared:
    value: int
EOF
put R04-prepare-two-files-same-name libraries/mylib/tests/prog.lm2 <<'EOF'
# a case of the library: it calls Shared (in ../x.lm2) and Own (in x.lm2 of tests)
Case:
    run:
        return: int
        Shared\value()
        Own\value()
EOF
put R04-prepare-two-files-same-name libraries/mylib/tests/x.lm2 <<'EOF'
Own:
    value: int
EOF

mk R05-prepare-sources-no-recipe prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R05 = TSV line 7, prepare_case.sh:84: the case has prog.sources and KERNEL3 has no recipe.lm2"
beta R05-prepare-sources-no-recipe
put R05-prepare-sources-no-recipe case/prog.sources <<'EOF'
# the C files of the case (read by prepare_case.sh)
decnumber/decQuad.c
EOF
kernel R05-prepare-sources-no-recipe
rm -f "$F/R05-prepare-sources-no-recipe/tree-in/kernel3/recipe.lm2"

mk R06-prepare-recipe-target-shape prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R06 = TSV line 8, prepare_case.sh:109-110 (awk, exit 3, the group at 117 turns it into exit 2): a target line 'win-x86:' in KERNEL3/recipe.lm2"
plain R06-prepare-recipe-target-shape
put R06-prepare-recipe-target-shape case/prog.sources <<'EOF'
decnumber/decQuad.c
EOF
kernel R06-prepare-recipe-target-shape
put R06-prepare-recipe-target-shape kernel3/recipe.lm2 <<'EOF'
recipe:
    components: kernel
    product: "lmx.c"
    targets:
        default:
            switches: "-pthread"
            libraries: "m"
        win-x86:
            switches: "-Werror"
            libraries: ""
    checks:
EOF

mk R07-prepare-closure-python-fails prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R07 = TSV line 9, prepare_case.sh:56 (python3 path): the closure fails (a case folder entry named broken.lm2 is a folder: IsADirectoryError)"
plain R07-prepare-closure-python-fails
put R07-prepare-closure-python-fails case/broken.lm2/keep.txt <<'EOF'
a folder named like a case file
EOF

mk R07b-prepare-closure-tool-fails prepare_case.sh "LMX_CASE_CLOSURE=./closure-stub.sh kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_CLOSURE=./closure-stub.sh sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R07 variant, prepare_case.sh:54 (LMX_CASE_CLOSURE path): the tool fails with --case-closure; closure-stub.sh stands in for the tool (the trial binary has no such flag)"
plain R07b-prepare-closure-tool-fails
put R07b-prepare-closure-tool-fails closure-stub.sh <<'EOF'
#!/bin/sh
# fixture stand-in for the closure tool: it refuses the --case-closure call with its own words
echo "closure stub: refused $*" >&2
exit 3
EOF

mk R08-prepare-packages-sh-unsourceable prepare_case.sh "LMX_DEV_TOOLS=nodev kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_DEV_TOOLS=nodev sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R08 = TSV line 10, prepare_case.sh:26: the packages.sh of LMX_DEV_TOOLS (nodev) cannot be sourced"
plain R08-prepare-packages-sh-unsourceable
put R08-prepare-packages-sh-unsourceable nodev/notes.txt <<'EOF'
this folder has no packages.sh
EOF

mk R09-prepare-dash-named-file-not-refused prepare_case.sh "kernel3 sources -x/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources -x/prog.lm2 'Alpha\run'" \
    "R09 = TSV line 11, prepare_case.sh:32: NOT REPRODUCED AS STATED. FILE starts with a dash: dirname and basename print their own option errors (empty output), cd with an empty argument succeeds, so prepare runs on with the run folder as its folder and an empty name, and exits 0. No refusal occurs: once the -f test on the same path has passed, the cd of its dirname cannot fail"
put R09-prepare-dash-named-file-not-refused -x/prog.lm2 <<'EOF'
# a case with no module of its own: the entry is the only file the closure brings
Case:
    run:
        return: int
EOF

mk R10-prepare-sources-is-file prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R10 = TSV line 12, prepare_case.sh:35: mkdir -p of SOURCES fails: SOURCES is a file"
plain R10-prepare-sources-is-file
put R10-prepare-sources-is-file sources <<'EOF'
a file, not a folder
EOF

mk R11-prepare-sources-packages-is-dir prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R11 = TSV line 13, prepare_case.sh:37: SOURCES.packages is a folder, so the truncation fails"
plain R11-prepare-sources-packages-is-dir
put R11-prepare-sources-packages-is-dir sources.packages/readme.txt <<'EOF'
a folder where the rows file should be
EOF

mk R12-prepare-package-module-mkdir-fails prepare_case.sh \
    "LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R12 = TSV line 14, prepare_case.sh:42: mkdir of SOURCES/pkgA fails: a file of that name is there"
plain R12-prepare-package-module-mkdir-fails
put R12-prepare-package-module-mkdir-fails libs/pkgA/pkgA.lm2 <<'EOF'
PkgA:
    value: int
EOF
put R12-prepare-package-module-mkdir-fails sources/pkgA <<'EOF'
a file, not a folder
EOF

mk R13-prepare-second-package-fails prepare_case.sh \
    "LMX_CASE_PACKAGES='pkgA pkgB' LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES='pkgA pkgB' LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R13 = TSV line 15, prepare_case.sh:44: packages_write fails for the second package pkgB (the first package's rows are written); packages.sh prints its own words first, then prepare exits 2 silently"
plain R13-prepare-second-package-fails
put R13-prepare-second-package-fails libs/pkgA/pkgA.lm2 <<'EOF'
PkgA:
    value: int
EOF
put R13-prepare-second-package-fails libs/pkgA/pkgA.defines <<'EOF'
linux.defines=-DPKG_A
EOF
put R13-prepare-second-package-fails libs/pkgB/pkgB.lm2 <<'EOF'
PkgB:
    value: int
EOF
put R13-prepare-second-package-fails libs/pkgB/pkgB.defines <<'EOF'
this line is not a row
EOF

mk R14-prepare-test-cp-fails prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R14 = TSV line 16, prepare_case.sh:62: cp of the case file into SOURCES/test fails: a dangling link of that name is there"
plain R14-prepare-test-cp-fails
mklink R14-prepare-test-cp-fails sources/test/prog.lm2 /nonexistent-dir/prog.lm2

mk R15-prepare-inc-folder-cp-fails prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R15 = TSV line 17, prepare_case.sh:64: cp -R of the case's prog.inc folder fails: a file named prog.inc is in SOURCES/test"
plain R15-prepare-inc-folder-cp-fails
put R15-prepare-inc-folder-cp-fails case/prog.inc/helper.lm2 <<'EOF'
Helper:
    value: int
EOF
put R15-prepare-inc-folder-cp-fails sources/test/prog.inc <<'EOF'
a file, not a folder
EOF

mk R16-prepare-kernel-mkdir-fails prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R16 = TSV line 18, prepare_case.sh:79: mkdir of SOURCES/kernel fails: a file is there"
plain R16-prepare-kernel-mkdir-fails
put R16-prepare-kernel-mkdir-fails sources/kernel <<'EOF'
a file, not a folder
EOF

mk R17-prepare-kernel-cp-no-modules prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R17 = TSV line 19, prepare_case.sh:80: cp of KERNEL3/kernel/*.lm2 finds no module (kernel/ has only NOTES.txt)"
plain R17-prepare-kernel-cp-no-modules
kernel R17-prepare-kernel-cp-no-modules
rm -f "$F/R17-prepare-kernel-cp-no-modules/tree-in/kernel3/kernel/alpha.lm2" "$F/R17-prepare-kernel-cp-no-modules/tree-in/kernel3/kernel/beta.lm2"
put R17-prepare-kernel-cp-no-modules kernel3/kernel/NOTES.txt <<'EOF'
no module here
EOF

mk R18-prepare-recipe-write-fails prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R18 = TSV line 20, prepare_case.sh:117: writing SOURCES/recipe.lm2 fails: a folder of that name is there (the awk exit path is R06)"
plain R18-prepare-recipe-write-fails
put R18-prepare-recipe-write-fails sources/recipe.lm2/keep.txt <<'EOF'
a folder, not a recipe
EOF

mk R19-prepare-program-write-fails prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R19 = TSV line 21, prepare_case.sh:123: writing SOURCES/program.lm2 (the call line) fails: a folder of that name is there"
plain R19-prepare-program-write-fails
put R19-prepare-program-write-fails sources/program.lm2/keep.txt <<'EOF'
a folder, not a program
EOF

mk R20-prepare-program-cp-fails prepare_case.sh "kernel3 sources case/prog.lm2 -" \
    "sh $PREP kernel3 sources case/prog.lm2 -" \
    "R20 = TSV line 22, prepare_case.sh:125: cp of FILE to SOURCES/program.lm2 fails (no entry; FILE has root code); a dangling link of that name is there"
put R20-prepare-program-cp-fails case/prog.lm2 <<'EOF'
# a program of its own: its root line is the call
Alpha\run()
EOF
mklink R20-prepare-program-cp-fails sources/program.lm2 /nonexistent-dir/program.lm2

# ---- packages.sh: the refusals of its rows (R21-R32), through prepare_case.sh; R22 is a direct call of packages_write
mk R21-packages-place-no-LMX_LIBRARIES prepare_case.sh \
    "LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R21 = TSV line 23, packages.sh:51: an include row names vendorhdr (not ./) and LMX_LIBRARIES is unset (the run environment is empty)"
plain R21-packages-place-no-LMX_LIBRARIES
put R21-packages-place-no-LMX_LIBRARIES libs/pkgA/pkgA.lm2 <<'EOF'
PkgA:
    value: int
EOF
put R21-packages-place-no-LMX_LIBRARIES libs/pkgA/pkgA.defines <<'EOF'
linux.include=vendorhdr
EOF

mk R22-packages-write-no-folder packages.sh "driver.sh $PKG packages_write nosuchdir pkgA rows.tsv" \
    "sh driver.sh $PKG packages_write nosuchdir pkgA rows.tsv" \
    "R22 = TSV line 24, packages.sh:59: packages_write called with a folder that cd cannot enter (direct call through driver.sh; prepare checks -d first)"

mk R23-packages-defines-bad-row prepare_case.sh "LMX_CASE_PACKAGES=pkgR1 LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgR1 LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R23 = TSV line 25, packages.sh:68: a row of pkgR1.defines that is neither a comment, blank, nor default|win|mac|linux.(defines|libraries|include)="
plain R23-packages-defines-bad-row
put R23-packages-defines-bad-row libs/pkgR1/pkgR1.lm2 <<'EOF'
PkgR1:
    value: int
EOF
put R23-packages-defines-bad-row libs/pkgR1/pkgR1.defines <<'EOF'
this line is not a row
EOF

mk R24-packages-defines-two-rows prepare_case.sh "LMX_CASE_PACKAGES=pkgR2 LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgR2 LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R24 = TSV line 26, packages.sh:74: two linux.defines rows in pkgR2.defines (one at most)"
plain R24-packages-defines-two-rows
put R24-packages-defines-two-rows libs/pkgR2/pkgR2.lm2 <<'EOF'
PkgR2:
    value: int
EOF
put R24-packages-defines-two-rows libs/pkgR2/pkgR2.defines <<'EOF'
linux.defines=A
linux.defines=B
EOF

mk R25-packages-library-is-path prepare_case.sh "LMX_CASE_PACKAGES=pkgR3 LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgR3 LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R25 = TSV line 27, packages.sh:82: a libraries row whose value is a path (a/b), not a name"
plain R25-packages-library-is-path
put R25-packages-library-is-path libs/pkgR3/pkgR3.lm2 <<'EOF'
PkgR3:
    value: int
EOF
put R25-packages-library-is-path libs/pkgR3/pkgR3.defines <<'EOF'
linux.libraries=a/b
EOF

mk R26-packages-include-folder-missing prepare_case.sh "LMX_CASE_PACKAGES=pkgR5 LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgR5 LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R26 = TSV line 28, packages.sh:99: an include row ./nosuch whose folder is not there"
plain R26-packages-include-folder-missing
put R26-packages-include-folder-missing libs/pkgR5/pkgR5.lm2 <<'EOF'
PkgR5:
    value: int
EOF
put R26-packages-include-folder-missing libs/pkgR5/pkgR5.defines <<'EOF'
linux.include=./nosuch
EOF

mk R27-packages-source-file-missing prepare_case.sh "LMX_CASE_PACKAGES=pkgR6 LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgR6 LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R27 = TSV line 29, packages.sh:107: a source row ./missing.c whose file is not there"
plain R27-packages-source-file-missing
put R27-packages-source-file-missing libs/pkgR6/pkgR6.lm2 <<'EOF'
PkgR6:
    value: int
EOF
put R27-packages-source-file-missing libs/pkgR6/pkgR6.sources <<'EOF'
./missing.c
EOF

mk R28-packages-defines-printf-fails prepare_case.sh "LMX_CASE_PACKAGES=pkgW LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgW LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R28 = TSV line 30, packages.sh:78: the defines row cannot be appended: sources.packages is a link to /dev/full (write error)"
plain R28-packages-defines-printf-fails
put R28-packages-defines-printf-fails libs/pkgW/pkgW.lm2 <<'EOF'
PkgW:
    value: int
EOF
put R28-packages-defines-printf-fails libs/pkgW/pkgW.defines <<'EOF'
linux.defines=-DPKG_W
EOF
mklink R28-packages-defines-printf-fails sources.packages /dev/full

mk R29-packages-folder-printf-fails prepare_case.sh "LMX_CASE_PACKAGES=pkgF LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgF LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R29 = TSV line 31, packages.sh:84: the folder row (advapi32.lib.def beside the package) cannot be appended: sources.packages is /dev/full"
plain R29-packages-folder-printf-fails
put R29-packages-folder-printf-fails libs/pkgF/pkgF.lm2 <<'EOF'
PkgF:
    value: int
EOF
put R29-packages-folder-printf-fails libs/pkgF/pkgF.defines <<'EOF'
linux.libraries=advapi32.lib
EOF
put R29-packages-folder-printf-fails libs/pkgF/advapi32.lib.def <<'EOF'
LIBRARY advapi32
EOF
mklink R29-packages-folder-printf-fails sources.packages /dev/full

mk R30-packages-libraries-printf-fails prepare_case.sh "LMX_CASE_PACKAGES=pkgL LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgL LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R30 = TSV line 32, packages.sh:87: the libraries row (m, no .def beside) cannot be appended: sources.packages is /dev/full"
plain R30-packages-libraries-printf-fails
put R30-packages-libraries-printf-fails libs/pkgL/pkgL.lm2 <<'EOF'
PkgL:
    value: int
EOF
put R30-packages-libraries-printf-fails libs/pkgL/pkgL.defines <<'EOF'
linux.libraries=m
EOF
mklink R30-packages-libraries-printf-fails sources.packages /dev/full

mk R31-packages-include-printf-fails prepare_case.sh "LMX_CASE_PACKAGES=pkgI LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgI LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R31 = TSV line 33, packages.sh:100: the include row ./inc (a folder that is there) cannot be appended: sources.packages is /dev/full"
plain R31-packages-include-printf-fails
put R31-packages-include-printf-fails libs/pkgI/pkgI.lm2 <<'EOF'
PkgI:
    value: int
EOF
put R31-packages-include-printf-fails libs/pkgI/pkgI.defines <<'EOF'
linux.include=./inc
EOF
put R31-packages-include-printf-fails libs/pkgI/inc/pkgI.h <<'EOF'
/* a header of package pkgI (fixture) */
EOF
mklink R31-packages-include-printf-fails sources.packages /dev/full

mk R32-packages-source-printf-fails prepare_case.sh "LMX_CASE_PACKAGES=pkgS LMX_PACKAGES=libs kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgS LMX_PACKAGES=libs sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "R32 = TSV line 34, packages.sh:108: the source row ./src.c (a file that is there) cannot be appended: sources.packages is /dev/full"
plain R32-packages-source-printf-fails
put R32-packages-source-printf-fails libs/pkgS/pkgS.lm2 <<'EOF'
PkgS:
    value: int
EOF
put R32-packages-source-printf-fails libs/pkgS/pkgS.sources <<'EOF'
./src.c
EOF
put R32-packages-source-printf-fails libs/pkgS/src.c <<'EOF'
/* the C file of package pkgS (fixture) */
EOF
mklink R32-packages-source-printf-fails sources.packages /dev/full

# ---- case_closure.py: fewer arguments than its closure call takes (R33; R33b with none)
mk R33-case-closure-one-arg case_closure.py "-B $CLO case" "python3 -B $CLO case" \
    "R33 = TSV line 35, case_closure.py:62 (__main__): one argument (the folder); closure() then has no 'first': TypeError traceback, exit 1"
plain R33-case-closure-one-arg

mk R33b-case-closure-no-arg case_closure.py "-B $CLO" "python3 -B $CLO" \
    "R33 variant, case_closure.py:62 (__main__): no argument: TypeError traceback, exit 1"

# ---- success controls (exit 0)
mk OK01-prepare-entry-long prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "control: a case with a closure of two files (prog.lm2 calls Beta in beta.lm2), the long way, exit 0"
beta OK01-prepare-entry-long

mk OK02-prepare-root-code-no-entry prepare_case.sh "kernel3 sources case/prog.lm2 -" \
    "sh $PREP kernel3 sources case/prog.lm2 -" \
    "control: no entry, the file has root code: program.lm2 is a copy of the file, exit 0"
put OK02-prepare-root-code-no-entry case/prog.lm2 <<'EOF'
# a program of its own: its root line is the call
Alpha\run()
EOF

mk OK03-prepare-packages-ok prepare_case.sh \
    "LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs LMX_LIBRARIES=vendor kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs LMX_LIBRARIES=vendor sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "control: one package with a module, linux.defines, default.include (./inc) and a source (./src.c); rows in sources.packages, exit 0"
plain OK03-prepare-packages-ok
pkgok OK03-prepare-packages-ok

mk OK04-prepare-csources-targets prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "control: prog.sources names one C file; the recipe gets a sources line under each target of the kit's recipe, exit 0"
beta OK04-prepare-csources-targets
put OK04-prepare-csources-targets case/prog.sources <<'EOF'
# the C files of the case
decnumber/decQuad.c
EOF

mk OK05-case-closure-two-args case_closure.py "-B $CLO case prog.lm2" "python3 -B $CLO case prog.lm2" \
    "control: case_closure.py with the folder and the first file (two arguments, the library is optional): prints the closure, exit 0"
beta OK05-case-closure-two-args

mk OK06-case-closure-three-args case_closure.py "-B $CLO libraries/mylib/tests prog.lm2 libraries/mylib" \
    "python3 -B $CLO libraries/mylib/tests prog.lm2 libraries/mylib" \
    "control: case_closure.py with a library folder as the third argument: the library's x.lm2 comes as ../x.lm2, exit 0"
put OK06-case-closure-three-args libraries/mylib/x.lm2 <<'EOF'
# a module of the library mylib, one level above its tests folder: it defines Shared
Shared:
    value: int
EOF
put OK06-case-closure-three-args libraries/mylib/tests/prog.lm2 <<'EOF'
# a case of the library: it calls Shared (in ../x.lm2) and Own (in x.lm2 of tests)
Case:
    run:
        return: int
        Shared\value()
        Own\value()
EOF
put OK06-case-closure-three-args libraries/mylib/tests/x.lm2 <<'EOF'
Own:
    value: int
EOF

mk OK07-packages-write-ok packages.sh "driver.sh $PKG packages_write libs/pkgA pkgA rows.tsv" \
    "sh driver.sh $PKG packages_write libs/pkgA pkgA rows.tsv" \
    "control: packages_write of pkgA (direct call through driver.sh) writes the rows to rows.tsv, exit 0"
pkgok OK07-packages-write-ok

mk OK08-prepare-inc-folder-copied prepare_case.sh "kernel3 sources case/prog.lm2 'Alpha\run'" \
    "sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "control: the case has prog.inc beside prog.lm2; cp -R copies it into SOURCES/test, exit 0"
plain OK08-prepare-inc-folder-copied
put OK08-prepare-inc-folder-copied case/prog.inc/helper.lm2 <<'EOF'
Helper:
    value: int
EOF

mk OK09-prepare-short-way prepare_case.sh "LMX_CASE_WAY=short kernel3 sources case/prog.lm2 'Alpha\run'" \
    "LMX_CASE_WAY=short sh $PREP kernel3 sources case/prog.lm2 'Alpha\run'" \
    "control: LMX_CASE_WAY=short: no kernel copy and no components line in the recipe, exit 0"
beta OK09-prepare-short-way

echo "fixtures written: $(ls -1 "$F" | grep -v '^_kit$' | wc -l)"
