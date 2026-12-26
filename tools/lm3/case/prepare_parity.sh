#!/bin/sh
# tools/lm3/case/prepare_parity.sh (helper, 26 December 2026): the parity of the refusals and of the successes of the two preparations, on
# the same inputs: the old way (tools/lmx_dev/prepare_case.sh with case_closure.py and packages_write) and the new one (prepare_case_new.sh with
# the prepare program). A case is the SAME when the codes are equal, the stdout and the stderr are equal byte for byte, and, when the code is 0,
# the folders of the sources (diff -r) and the rows files (cmp) are equal. Refusals are the old way's by construction (prepare_case_new.sh
# gives the old words for a case the program refuses); this script shows it, and it shows the other direction too: a case the old way
# refuses and the new prepares would be a difference here.
# The cases: the refusals of a package (eleven fixtures, made here under WORK/libs), a missing package folder, a missing case file, a kernel
# folder with packages, a file with no root code, and six successes (the include_package rows of the kernel's tests, decimal_ops, catch_break).
# Usage (through tools/lmx_dev/room_wsl.sh, in WSL):
#   sh prepare_parity.sh KERNEL3 DEVTOOLS PROG LIBS VENDOR WORK
#   KERNEL3  the kernel-3 folder (its tests/ and kernel/); DEVTOOLS the folder of prepare_case.sh and packages.sh (tools/lmx_dev);
#   PROG     the built prepare program; LIBS the folder of the packages (LMX_PACKAGES); VENDOR the folder of the C libraries (LMX_LIBRARIES);
#   WORK     an absolute scratch folder below /tmp (made again).
# Output: WORK/summary.txt (one line a case), WORK/differ.txt (the differing cases with their words). Exit 0 when every case is the same.
set -u
[ $# -eq 6 ] || { echo "usage: prepare_parity.sh KERNEL3 DEVTOOLS PROG LIBS VENDOR WORK" >&2; exit 2; }
KERNEL3=$1; DEV=$2; PROG=$3; LIBS=$4; VENDOR=$5; WORK=$6
NEW=$(cd "$(dirname "$0")" && pwd)/prepare_case_new.sh
case $WORK in /tmp/*) ;; *) echo "WORK is to be below /tmp: $WORK" >&2; exit 2 ;; esac
[ -x "$PROG" ] || { echo "no program: $PROG" >&2; exit 2; }
[ -f "$NEW" ] && [ -f "$DEV/prepare_case.sh" ] || { echo "no prepare_case_new.sh or prepare_case.sh" >&2; exit 2; }
rm -rf "$WORK"
mkdir -p "$WORK/libs" "$WORK/old" "$WORK/new" || exit 2
: > "$WORK/summary.txt"
: > "$WORK/differ.txt"
# the eleven refusal fixtures: a package folder with its NAME.defines and NAME.sources (the rows packages.sh reads)
mk() { mkdir -p "$WORK/libs/$1" && printf '%b' "$2" > "$WORK/libs/$1/$1.defines" && { [ -z "${3:-}" ] || printf '%b' "$3" > "$WORK/libs/$1/$1.sources"; }; }
mk pkgR1 'this line is not a row\n'
mk pkgR2 'linux.defines=A\nlinux.defines=B\n'
mk pkgR3 'linux.libraries=a/b\n'
mk pkgR5 'linux.include=./nosuch\n'
mk pkgR6 '' './missing.c\n'
mk pkgR7 'linux.include=/nowhere\n'
mk pkgR8 'linux.foo=bar\n'
mk pkgR9 'linux.libraries=a\nlinux.libraries=b\n'
mk pkgR10 '' './nosuch.c\n'
printf 'a file, not a folder\n' > "$WORK/libs/pkgR11"
T=$KERNEL3/tests
K=$(cd "$KERNEL3/kernel" && ls *.lm2 | head -n 1)
# the case table: name | file | entry | packages | unset LMX_LIBRARIES (1) or keep (0)
cat > "$WORK/cases.tsv" <<EOF
missing_package_folder	$T/include_package.lm2	IncludePackage\run	nosuch	0
refused_R1	$T/include_package.lm2	IncludePackage\run	pkgR1	0
refused_R2	$T/include_package.lm2	IncludePackage\run	pkgR2	0
refused_R3	$T/include_package.lm2	IncludePackage\run	pkgR3	0
refused_R5	$T/include_package.lm2	IncludePackage\run	pkgR5	0
refused_R6	$T/include_package.lm2	IncludePackage\run	pkgR6	0
refused_R7_unset	$T/include_package.lm2	IncludePackage\run	pkgR7	1
refused_R8	$T/include_package.lm2	IncludePackage\run	pkgR8	0
refused_R9	$T/include_package.lm2	IncludePackage\run	pkgR9	0
refused_R10	$T/include_package.lm2	IncludePackage\run	pkgR10	0
refused_R11	$T/include_package.lm2	IncludePackage\run	pkgR11	0
missing_case_file	$T/absent_case.lm2	Absent\run		0
kernel_folder_packages	$KERNEL3/kernel/$K	Dummy\run	ringpack	0
no_root_code	$KERNEL3/kernel/$K	-		0
ok_include_package	$T/include_package.lm2	IncludePackage\run	ringpack	0
ok_include_package_unseen	$T/include_package_unseen.lm2	IncludePackageUnseen\run	ringpack	0
ok_include_package_own	$T/include_package_own.lm2	IncludePackageOwn\run	tinypack	0
ok_include_package_folder	$T/include_package_folder.lm2	IncludePackageFolder\run	tinypack	0
ok_decimal_ops	$KERNEL3/tests/../../libraries/number/tests/decimal_ops.lm2	NumbersDecimalOps\run	number	0
ok_catch_break	$T/catch_break.lm2	CatchBreak\run	sljit	0
EOF
same=0; differ=0
while IFS='	' read -r name file entry pkgs unset_lib; do
    for way in old new; do
        d=$WORK/$way/$name
        mkdir -p "$d" || exit 2
        pk=$pkgs
        [ -n "$pk" ] || pk=
        # the refusal fixtures are the packages of WORK/libs; the successes take the kernel's packages (LIBS)
        case $name in refused_*) root=$WORK/libs ;; *) root=$LIBS ;; esac
        if [ "$way" = old ]; then
            ( cd "$d" && { [ "$unset_lib" = 1 ] && unset LMX_LIBRARIES || LMX_LIBRARIES=$VENDOR; export LMX_LIBRARIES; } && \
              env -u LMX_CASE_CLOSURE -u LMX_PREPARE -u LMX_CASE_KERNEL LMX_DEV_TOOLS="$DEV" LMX_CASE_PACKAGES="$pk" LMX_PACKAGES="$root" \
              sh "$DEV/prepare_case.sh" "$KERNEL3" "$d/sources" "$file" "$entry" > "$d/out" 2> "$d/err" ); echo $? > "$d/code"
        else
            ( cd "$d" && { [ "$unset_lib" = 1 ] && unset LMX_LIBRARIES || LMX_LIBRARIES=$VENDOR; export LMX_LIBRARIES; } && \
              env -u LMX_CASE_CLOSURE LMX_PREPARE="$PROG" LMX_DEV_TOOLS="$DEV" LMX_CASE_PACKAGES="$pk" LMX_PACKAGES="$root" \
              sh "$NEW" "$KERNEL3" "$d/sources" "$file" "$entry" > "$d/out" 2> "$d/err" ); echo $? > "$d/code"
        fi
    done
    o=$WORK/old/$name; n=$WORK/new/$name
    oc=$(cat "$o/code"); nc=$(cat "$n/code")
    mo=yes; cmp -s "$o/out" "$n/out" || mo=no; cmp -s "$o/err" "$n/err" || mo=no
    fo=-; if [ "$oc" = 0 ]; then fo=yes; diff -r "$o/sources" "$n/sources" > /dev/null 2>&1 || fo=no; cmp -s "$o/sources.packages" "$n/sources.packages" || fo=no; fi
    verdict=SAME
    [ "$oc" = "$nc" ] && [ "$mo" = yes ] && { [ "$oc" != 0 ] || [ "$fo" = yes ]; } || verdict=DIFFERENT
    printf '%s\told %s\tnew %s\tmessages %s\tfolders %s\t%s\t%s\n' "$name" "$oc" "$nc" "$mo" "$fo" "$verdict" "$(head -n 1 "$o/err" 2> /dev/null | cut -c1-120)" >> "$WORK/summary.txt"
    if [ "$verdict" = SAME ]; then same=$((same + 1)); else
        differ=$((differ + 1))
        { echo "== $name: old $oc, new $nc"; echo "   old stdout: $(head -n 2 "$o/out" | tr '\n' ' ' | cut -c1-200)"; echo "   new stdout: $(head -n 2 "$n/out" | tr '\n' ' ' | cut -c1-200)"; echo "   old stderr: $(head -n 2 "$o/err" | tr '\n' ' ' | cut -c1-240)"; echo "   new stderr: $(head -n 2 "$n/err" | tr '\n' ' ' | cut -c1-240)"; } >> "$WORK/differ.txt"
    fi
done < "$WORK/cases.tsv"
echo "=== prepare parity: $((same + differ)) cases, $same the same, $differ different" | tee -a "$WORK/summary.txt"
[ "$differ" = 0 ]
