#!/bin/sh
# prepare_case.sh KERNEL3 SOURCES FILE [ENTRY] (a door; helper, 26 December 2026): the arguments, the words and the codes of the shell script it
# replaces (tools/lmx_dev/prepare_case.sh at HEAD). Its steps are the program's: tools/lm3/case/prepare.lm2, protocol 3, which it starts with the
# words of this run. The program is LMX_PREPARE (a product of tools/lm3/build.sh with LM3_PROGRAM=tools/lm3/case/prepare.lm2 and LM3_ENTRY='Prepare\run').
# The environment is as before: LMX_CASE_WAY (short), LMX_CASE_KERNEL (set), LMX_CASE_PACKAGES (the names of the case's packages), LMX_PACKAGES
# (their folder), LMX_LIBRARIES (the C libraries). LMX_CASE_CLOSURE is no longer read: the program's closure is its own.
# Exit: the program's code (0 prepared, 2 refused, 20 nothing to translate); its standard output and error are its own.
# This script goes with kernel 223. It prints nothing on success: the judge compares the messages of the two roads byte for byte.
set -u
KERNEL3=${1:?usage: prepare_case.sh KERNEL3 SOURCES FILE [ENTRY]}
SOURCES=${2:?usage: prepare_case.sh KERNEL3 SOURCES FILE [ENTRY]}
FILE=${3:?usage: prepare_case.sh KERNEL3 SOURCES FILE [ENTRY]}
ENTRY=${4:-}
# `-` in the table's entry column: the file is the program itself, with its own root lines
[ "$ENTRY" = - ] && ENTRY=
here=${LMX_DEV_TOOLS:-$(dirname "$0")}
# packages.sh is still there for the machine's row (packages_machine) and for the shell's own tools; prepare_case.sh:26 is its first test
. "$here/packages.sh" || exit 2
prog=${LMX_PREPARE:-}
if [ -z "$prog" ] || [ ! -x "$prog" ]; then
    echo "prepare_case.sh: no case program (LMX_PREPARE=${prog:-unset}); build it with tools/lm3/build.sh, LM3_PROGRAM=tools/lm3/case/prepare.lm2 LM3_ENTRY='Prepare\\run'" >&2
    exit 2
fi
MACH=$(packages_machine)
WAY=long
[ "${LMX_CASE_WAY:-long}" = short ] && WAY=short
KFLAG=0
[ -n "${LMX_CASE_KERNEL:-}" ] && KFLAG=1
LIBDIR=${LMX_LIBRARIES:--}
PKGDIR=${LMX_PACKAGES:--}
N=0
for p in ${LMX_CASE_PACKAGES:-}; do N=$((N + 1)); done
{
    printf '%s\n' prepare "$FILE" "$KERNEL3" "$SOURCES" "${ENTRY:--}" "$WAY" "$KFLAG" "$MACH" "$LIBDIR" "$PKGDIR" "$N"
    for p in ${LMX_CASE_PACKAGES:-}; do printf '%s\n' "$p"; done
} | "$prog"
exit $?
