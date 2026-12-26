#!/bin/sh
# tools/lm3/case/packages_check.sh (helper A, 26 December 2026): the package rows of the one-start program (tools/lm3/case/prepare.lm2 with
# case.lm2, its module Packages) against packages_write (tools/lmx_dev/packages.sh), in WSL: on the rows of the 220 table whose note begins
# `packages: NAME...;`, on eleven refusals that both must make, and on one green case of its own. Usage (through tools/lmx_dev/room_wsl.sh):
#   sh packages_check.sh PROGRAM TABLE PACKAGES VENDOR WORK [MACHINE ...]
#   PROGRAM   the built prepare program (its WSL path)
#   TABLE     the 220 table (acceptance_cases.tsv); packages.sh is read beside it (the same tree's tools/lmx_dev)
#   PACKAGES  the folder of the packages, as the caller names it (for instance <kernel-3>/../libraries, not canonical: the program and
#             packages_write both take the cd folder && pwd form of each package's folder)
#   VENDOR    the folder of the C libraries (LMX_LIBRARIES), or - for unset
#   WORK      an absolute scratch folder below /tmp (for instance /tmp/pkg-test/run-a); its rows/, red/ and green/ are made again
#   MACHINE   the machine rows to compare: linux, mac, win or default (linux when none is named); packages_write sees the machine through
#             a uname function that this script defines in its subshell, and the program gets the same name
# Each row's packages, in order, are written by packages_write into one rows file and by the program on the same inputs into another. Both
# give 0: the two files must be byte-identical, and the program's standard output must be the closure's line (x.lm2). Both give 2: the row
# counts as refused on both (WORK/refused.txt). Anything else is a mismatch (WORK/mismatch.txt). Each red case must be refused by both with
# the words on standard error. Output: WORK/summary.txt. Exit 0 when nothing differs and every red case is refused by both.

set -u
usage() { echo "usage: packages_check.sh PROGRAM TABLE PACKAGES VENDOR WORK [MACHINE ...]" >&2; exit 2; }
[ $# -ge 5 ] || usage
PROG=$1
TAB=$2
PKGROOT=$3
VENDOR=$4
WORK=$5
shift 5
[ $# -gt 0 ] || set -- linux
MACHINES=$*
case $WORK in
    /tmp/*/*) ;;
    *) echo "WORK must be an absolute folder below /tmp: $WORK" >&2; exit 2 ;;
esac
[ -x "$PROG" ] || { echo "no program: $PROG" >&2; exit 2; }
[ -f "$TAB" ] || { echo "no table: $TAB" >&2; exit 2; }
PACKAGES_SH=$(dirname "$TAB")/packages.sh
[ -f "$PACKAGES_SH" ] || { echo "no packages.sh beside the table: $PACKAGES_SH" >&2; exit 2; }
[ -d "$PKGROOT" ] || { echo "no packages folder: $PKGROOT" >&2; exit 2; }
if [ "$VENDOR" = - ]; then
    LIBARG=-
else
    [ -d "$VENDOR" ] || { echo "no vendor folder: $VENDOR" >&2; exit 2; }
    LIBARG=$VENDOR
fi
for mach in $MACHINES; do
    case $mach in linux|mac|win|default) ;; *) echo "not a machine row: $mach" >&2; exit 2 ;; esac
done
TAB_CHAR=$(printf '\t')
rm -rf "$WORK/rows" "$WORK/red" "$WORK/green"
mkdir -p "$WORK/rows" "$WORK/red" "$WORK/green" "$WORK/empty" || exit 2
: > "$WORK/mismatch.txt"
: > "$WORK/refused.txt"
printf 'x.lm2\n' > "$WORK/rows/expect-closure.txt"

# the rows of the table whose note begins packages: NAME...; (the names up to the semicolon, in order)
awk -F '\t' '
    $5 ~ /^packages:/ {
        note = $5
        sub(/^packages:[ \t]*/, "", note)
        semi = index(note, ";")
        if (semi == 0) { print "NOSEMI\t" $1; next }
        names = substr(note, 1, semi - 1)
        gsub(/^[ \t]+|[ \t]+$/, "", names)
        print $1 "\t" names
    }' "$TAB" > "$WORK/packages.tsv" || exit 2
nosemi=$(grep -c '^NOSEMI' "$WORK/packages.tsv")
table_rows=$(wc -l < "$WORK/packages.tsv")
if [ "$nosemi" != 0 ]; then echo "$nosemi note(s) without a semicolon" >&2; exit 2; fi

# the pairs file of a row: each package's folder as the caller names it (PACKAGES/NAME, not canonical, as prepare_case_new.sh sends it)
# and its name; PCOUNT is their number
make_pairs() {
    : > "$3"
    PCOUNT=0
    for pkg in $1; do
        printf '%s\n%s\n' "$2/$pkg" "$pkg" >> "$3"
        PCOUNT=$((PCOUNT + 1))
    done
}

# packages_write, in order, into the rows file $1 for the machine $2, with LMX_LIBRARIES $3 ("-" unset) and the pairs of $4; a subshell
run_old() {
    (
        set -f
        . "$PACKAGES_SH" || exit 2
        case $2 in
            linux) fakeos=Linux ;;
            mac) fakeos=Darwin ;;
            win) fakeos=MINGW64_NT-test ;;
            default) fakeos=Plan9-test ;;
        esac
        uname() { printf '%s\n' "$fakeos"; }
        if [ "$3" = - ]; then unset LMX_LIBRARIES; else LMX_LIBRARIES=$3; export LMX_LIBRARIES; fi
        while IFS= read -r folder && IFS= read -r name; do
            packages_write "$folder" "$name" "$1" || exit 2
        done < "$4"
    )
}

# the program on the same inputs: rows file $1, machine $2, LMX_LIBRARIES word $3, pairs file $4, output base $5, N $6
prog_run() {
    {
        printf '%s\n' "$WORK/empty" "x.lm2" "-" "$1" "$2" "$3" "$6"
        cat "$4"
    } | "$PROG" > "$5.out" 2> "$5.err"
}

mismatch() { echo "$1" >> "$WORK/mismatch.txt"; mism=$((mism + 1)); }

rows_done=0
both_ok=0
both_refused=0
mism=0
pkgs=0
outlines=0
i=0
while IFS="$TAB_CHAR" read -r rowname names; do
    i=$((i + 1))
    make_pairs "$names" "$PKGROOT" "$WORK/rows/pairs-$i.txt"
    for mach in $MACHINES; do
        rows_done=$((rows_done + 1))
        old=$WORK/rows/old-$i-$mach.rows
        new=$WORK/rows/new-$i-$mach.rows
        base=$WORK/rows/new-$i-$mach
        : > "$old"
        : > "$new"
        run_old "$old" "$mach" "$LIBARG" "$WORK/rows/pairs-$i.txt" 2> "$WORK/rows/old-$i-$mach.err"; os=$?
        prog_run "$new" "$mach" "$LIBARG" "$WORK/rows/pairs-$i.txt" "$base" "$PCOUNT"; ns=$?
        pkgs=$((pkgs + PCOUNT))
        if [ "$os" = 0 ] && [ "$ns" = 0 ]; then
            if cmp -s "$old" "$new" && cmp -s "$base.out" "$WORK/rows/expect-closure.txt"; then
                both_ok=$((both_ok + 1))
                outlines=$((outlines + $(wc -l < "$new")))
            else
                mismatch "DIFF row $i ($rowname) machine $mach: the rows files or the output differ"
                diff "$old" "$new" 2>&1 | head -n 6 >> "$WORK/mismatch.txt"
            fi
        elif [ "$os" = 2 ] && [ "$ns" = 2 ]; then
            both_refused=$((both_refused + 1))
            echo "row $i ($rowname) machine $mach: refused by both: $(head -n 1 "$base.err")" >> "$WORK/refused.txt"
        else
            mismatch "STATUS row $i ($rowname) machine $mach: packages_write $os, program $ns"
        fi
    done
done < "$WORK/packages.tsv"

# the red cases: each must be refused by both (exit 2) with words on standard error
red_total=0
red_agree=0
red_case() { # name, pairs file, LMX_LIBRARIES word, machine
    rdir=$WORK/red/$1
    mkdir -p "$rdir"
    rrows=$rdir/rows.txt
    : > "$rrows"
    red_total=$((red_total + 1))
    run_old "$rrows" "$4" "$3" "$2" 2> "$rdir/old.err"; os=$?
    prog_run "$rrows" "$4" "$3" "$2" "$rdir/new" 1; ns=$?
    if [ "$os" = 2 ] && [ "$ns" = 2 ] && [ -s "$rdir/old.err" ] && [ -s "$rdir/new.err" ]; then
        red_agree=$((red_agree + 1))
        echo "$1: refused by both: $(head -n 1 "$rdir/new.err")" >> "$WORK/refused.txt"
    else
        mismatch "RED $1: packages_write $os, program $ns (words: $(head -n 1 "$rdir/new.err"))"
    fi
}
pair_of() { printf '%s\n%s\n' "$1" pkg > "$2"; }

# R1: a row the file cannot read (no dot before the kind)
d=$WORK/red/R1/pkg; mkdir -p "$d"; printf 'linux defines=-DX\n' > "$d/pkg.defines"; pair_of "$d" "$WORK/red/R1.pairs"
red_case R1 "$WORK/red/R1.pairs" "$LIBARG" linux
# R2: two rows of the same kind for one machine
d=$WORK/red/R2/pkg; mkdir -p "$d"; printf 'linux.defines=-DA\nlinux.defines=-DB\n' > "$d/pkg.defines"; pair_of "$d" "$WORK/red/R2.pairs"
red_case R2 "$WORK/red/R2.pairs" "$LIBARG" linux
# R3: a library given with a slash
d=$WORK/red/R3/pkg; mkdir -p "$d"; printf 'default.libraries=sub/lib\n' > "$d/pkg.defines"; pair_of "$d" "$WORK/red/R3.pairs"
red_case R3 "$WORK/red/R3.pairs" "$LIBARG" linux
# R4: a missing package folder (no folder is made)
mkdir -p "$WORK/red/R4"; pair_of "$WORK/red/R4/nothere/pkg" "$WORK/red/R4.pairs"
red_case R4 "$WORK/red/R4.pairs" "$LIBARG" linux
# R5: a missing include folder of the package
d=$WORK/red/R5/pkg; mkdir -p "$d"; printf 'default.include=./nodir\n' > "$d/pkg.defines"; pair_of "$d" "$WORK/red/R5.pairs"
red_case R5 "$WORK/red/R5.pairs" "$LIBARG" linux
# R6: a missing source file of the package
d=$WORK/red/R6/pkg; mkdir -p "$d"; printf 'missing.c\n' > "$d/pkg.sources"; pair_of "$d" "$WORK/red/R6.pairs"
red_case R6 "$WORK/red/R6.pairs" "$LIBARG" linux
# R7: a name that is not the package's own, with LMX_LIBRARIES unset
d=$WORK/red/R7/pkg; mkdir -p "$d"; printf 'default.include=decnumber\n' > "$d/pkg.defines"; pair_of "$d" "$WORK/red/R7.pairs"
red_case R7 "$WORK/red/R7.pairs" - linux
# R8: a row of an unknown kind
d=$WORK/red/R8/pkg; mkdir -p "$d"; printf 'linux.flags=-x\n' > "$d/pkg.defines"; pair_of "$d" "$WORK/red/R8.pairs"
red_case R8 "$WORK/red/R8.pairs" "$LIBARG" linux
# R9: two libraries rows for one machine
d=$WORK/red/R9/pkg; mkdir -p "$d"; printf 'linux.libraries=a\nlinux.libraries=b\n' > "$d/pkg.defines"; pair_of "$d" "$WORK/red/R9.pairs"
red_case R9 "$WORK/red/R9.pairs" "$LIBARG" linux
# R10: a ./ source that is not there (the package's own folder)
d=$WORK/red/R10/pkg; mkdir -p "$d"; printf './nofile.c\n' > "$d/pkg.sources"; pair_of "$d" "$WORK/red/R10.pairs"
red_case R10 "$WORK/red/R10.pairs" "$LIBARG" linux
# R11: the package's folder is a file
mkdir -p "$WORK/red/R11"; printf 'x\n' > "$WORK/red/R11/pkg"; pair_of "$WORK/red/R11/pkg" "$WORK/red/R11.pairs"
red_case R11 "$WORK/red/R11.pairs" "$LIBARG" linux

# the green case of its own: CRLF in both files, comments and blanks, the blanks around the values, a machine row that replaces default's
# defines and libraries, the folder row once before a library with a .def beside the package, a duplicate include value taken once, a ./ source
green_total=0
green_agree=0
g=$WORK/green/G1/pkg
mkdir -p "$g/inc" "$g/inc2" "$g/src"
printf '# a comment\r\n\r\n   default.defines=-DA=1   \r\n  win.defines=-DW\r\nwin.libraries=foo bar\r\nlinux.include=./inc2\r\ndefault.include=./inc\r\ndefault.include=./inc\r\n' > "$g/pkg.defines"
printf '# sources\r\n  ./src/a.c  \r\n\r\n' > "$g/pkg.sources"
printf 'x\n' > "$g/src/a.c"
printf 'x\n' > "$g/foo.def"
pair_of "$WORK/green/G1/../G1/pkg" "$WORK/green/G1.pairs"
for mach in linux win mac default; do
    green_total=$((green_total + 1))
    gold=$WORK/green/G1-$mach.rows
    gnew=$WORK/green/G1-new-$mach.rows
    : > "$gold"
    : > "$gnew"
    run_old "$gold" "$mach" "$LIBARG" "$WORK/green/G1.pairs" 2> "$WORK/green/G1-old-$mach.err"; os=$?
    prog_run "$gnew" "$mach" "$LIBARG" "$WORK/green/G1.pairs" "$WORK/green/G1-new-$mach" 1; ns=$?
    if [ "$os" = 0 ] && [ "$ns" = 0 ] && cmp -s "$gold" "$gnew"; then
        green_agree=$((green_agree + 1))
    else
        mismatch "GREEN G1 machine $mach: packages_write $os, program $ns"
        diff "$gold" "$gnew" 2>&1 | head -n 6 >> "$WORK/mismatch.txt"
    fi
done

{
    echo "table: $TAB"
    echo "table rows whose note begins packages: $table_rows"
    echo "machines compared: $MACHINES"
    echo "vendor (LMX_LIBRARIES): $LIBARG"
    echo "row runs (table row x machine): $rows_done"
    echo "packages named in those runs: $pkgs"
    echo "byte-identical, both 0 (output checked too): $both_ok"
    echo "output lines in those rows files: $outlines"
    echo "refused by both (not compared): $both_refused"
    echo "red cases: $red_total, refused by both: $red_agree"
    echo "green cases: $green_total, identical: $green_agree"
    echo "mismatches: $mism"
} > "$WORK/summary.txt"
cat "$WORK/summary.txt"
[ "$mism" = 0 ] && [ "$red_agree" = "$red_total" ] && [ "$green_agree" = "$green_total" ]
