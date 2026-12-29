#!/bin/sh
# cand_row.sh CK FILE ENTRY W NOTE (haiku, 27 Dec 2026): one row of an acceptance table, as hunt226/hunt_row.sh runs it, with two corrections to match the
# candidate tree's acceptance runner (tools/lmx_dev/acceptance_by_tool_wsl.sh), found on 27 December: (1) the table's ENTRY goes to prepare_case.sh
# exactly as written, `-` included (the runner does so; prepare_case.sh reads `-` as no entry), not as `Group\run`; (2) the NOTE's start mode: a note
# with `start: compact;` or `start: full;` gives the recipe its start line under `recipe:`, as the runner does (the harness of the first flake runs
# left it out, and the tool then accepted the program: exit 0 instead of the refusal 15). The preparer runs with the runner's environment
# (LMX_CASE_CLOSURE unset, LMX_DEV_TOOLS the tree's tools); the way is the caller's: LMX_CASE_WAY=short when the caller sets it, else the long way.
# The tool is $LMX_TOOL_PATH; the limit $ULIM (KiB, default 1212 MiB). The output: one TSV line, translate, words, build, run, outsha, outbad.
set -u
CK=$1
FILE=$2
ENTRY=$3
W=$4
NOTE=${5:-}
TOOL=${LMX_TOOL_PATH:?LMX_TOOL_PATH is not set}
ULIM=${ULIM:-1241088}
PREP=$CK/tools/lmx_dev/prepare_case.sh
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
# the way is explicit: the long way unless CASE_WAY=short is given (an inherited LMX_CASE_WAY must not make it short)
if [ "${CASE_WAY:-long}" = short ]; then LMX_CASE_WAY=short; export LMX_CASE_WAY; else unset LMX_CASE_WAY; fi
rm -rf "$W"
mkdir -p "$W/product" || { printf 'PREP\tno folder\t-\t-\t-\t-\n'; exit 0; }
if ! env -u LMX_CASE_CLOSURE LMX_DEV_TOOLS="$CK/tools/lmx_dev" sh "$PREP" "$CK/lmx-dev/kernel-3" "$W/sources" "$FILE" "$ENTRY" > "$W/prep.out" 2>&1 < /dev/null; then
  printf 'PREP\t%s\t-\t-\t-\t-\n' "$(head -n 1 "$W/prep.out" | tr '\t' ' ' | cut -c1-200)"
  exit 0
fi
case "$NOTE" in
  *"start: full;"*) sed -i 's/^recipe:$/recipe:\n    start: full/' "$W/sources/recipe.lm2" ;;
  *"start: compact;"*) sed -i 's/^recipe:$/recipe:\n    start: compact/' "$W/sources/recipe.lm2" ;;
esac
( cd "$W" && ulimit -v "$ULIM" && exec nice -n 19 timeout 1500 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err" < /dev/null
told=$?
if [ "$told" != 0 ]; then
  printf 'refused:%s\t%s\t-\t-\t-\t-\n' "$told" "$(cat "$W/tool.out" "$W/tool.err" | grep -v '^[[:space:]]*$' | sed 's/\t/ /g' | paste -sd'|' - | cut -c1-2000)"
  exit 0
fi
if ! ( ulimit -v "$ULIM" && exec nice -n 19 timeout 300 "$TCC" -B"$TL" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$W/product/lmx" "$W/product/lmx.c" "$AT" -pthread ) > "$W/compile.out" 2>&1 < /dev/null; then
  printf 'ok\t-\tbuildfail\t-\t-\t-\n'
  exit 0
fi
( cd "$W" && ulimit -v "$ULIM" && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 300 "$W/product/lmx" ) > "$W/run.out" 2> "$W/run.err" < /dev/null
ran=$?
bad=$(LC_ALL=C tr -d '\11\12\40-\176' < "$W/run.out" | wc -c)
printf 'ok\t-\tbuilt\t%s\t%s\t%s\n' "$ran" "$(sha256sum "$W/run.out" | cut -c1-16)" "$bad"
