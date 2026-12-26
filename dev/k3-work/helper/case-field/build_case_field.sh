#!/bin/sh
# build_case_field.sh TOOL OUT (helper, 26 December 2026): the preparation program built from the patched case.lm2 (make_case_field.py).
# The scratch tree /tmp/casefix is the kernel and the tools of origin main (commit 34ffc4039 tree, /tmp/listmain2), with tools/lm3/case/case.lm2
# replaced by the patched file. The program is built the way the acceptance builds it (tools/lm3/build.sh with CC=tcc). WSL only, through the room.
set -u
TOOL=${1:?the tool}
OUT=${2:?the output program}
SRC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-field
rm -rf /tmp/casefix
mkdir -p /tmp/casefix || exit 2
cp -r /tmp/listmain2/tools /tmp/casefix/ || exit 2
cp -r /tmp/listmain2/lmx-dev /tmp/casefix/ || exit 2
cp -r /tmp/listmain2/third_party /tmp/casefix/ || exit 2
cp "$SRC/case.lm2" /tmp/casefix/tools/lm3/case/case.lm2 || exit 2
export CC=tcc
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
LM3_SOURCES=/tmp/casefix LM3_PROGRAM=/tmp/casefix/tools/lm3/case/prepare.lm2 LM3_ENTRY='Prepare\run' \
    sh /tmp/casefix/tools/lm3/build.sh "$TOOL" "$OUT"
echo "build exit $?"
