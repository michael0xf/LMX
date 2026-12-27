#!/bin/sh
# hunt_row.sh (haiku, 27 Dec 2026): one row of the acceptance table through the tool at $LMX_TOOL_PATH, as run_family_tool.sh does it (the case
# folder by tools/lmx_dev/prepare_case.sh; translation; when it translates, the pinned TinyCC build and the run). Translation only where the
# translator refuses; the build and the run only where it translates. Prints one TSV line:
#   translate (ok | refused:N | PREP | NOFILE) <TAB> words (ALL the lines of the translator's own output, joined by |, at most 2000 characters;
#     or the preparer's first line). The first two lines alone were not enough: the first lines of a refusal can be the kernel's own diagnostics.
#   <TAB> build (built | buildfail | -) <TAB> run (exit of the program | -) <TAB> outsha (the first 16 hex digits of the program's output, or -)
#   sh hunt_row.sh CK FILE GROUP W    (W: the case folder; it is made anew)
set -u
CK=$1
FILE=$2
GROUP=$3
W=$4
TOOL=${LMX_TOOL_PATH:?LMX_TOOL_PATH is not set}
ENTRY="$GROUP\\run"
PREP=$CK/tools/lmx_dev/prepare_case.sh
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
rm -rf "$W"
mkdir -p "$W/product" || { printf 'PREP\tno folder\t-\t-\t-\n'; exit 0; }
# the short way (LMX_CASE_WAY=short): the recipe names the case's program only, and the tool takes the kernel from its own text; the case's folder is
# not the kernel's, so the short way applies to every table row. The long way copies the kernel into every case: too slow for 2510 rows.
export LMX_CASE_WAY=short
if ! sh "$PREP" "$CK/lmx-dev/kernel-3" "$W/sources" "$FILE" "$ENTRY" > "$W/prep.out" 2>&1; then
  printf 'PREP\t%s\t-\t-\t-\n' "$(head -n 1 "$W/prep.out" | tr '\t' ' ')"
  exit 0
fi
( cd "$W" && ulimit -v ${HUNT_ULIMIT_KB:-$((1212 * 1024))} && exec nice -n 19 timeout 1500 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err"
told=$?
if [ "$told" != 0 ]; then
  printf 'refused:%s\t%s\t-\t-\t-\n' "$told" "$(cat "$W/tool.out" "$W/tool.err" | grep -v '^[[:space:]]*$' | sed 's/\t/ /g' | paste -sd'|' - | cut -c1-2000)"
  exit 0
fi
if ! ( ulimit -v $((1212 * 1024)) && exec nice -n 19 timeout 300 "$TCC" -B"$TL" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$W/product/lmx" "$W/product/lmx.c" "$AT" -pthread ) > "$W/compile.out" 2>&1; then
  printf 'ok\t-\tbuildfail\t-\t-\n'
  exit 0
fi
( cd "$W" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 300 "$W/product/lmx" ) > "$W/run.out" 2> "$W/run.err"
ran=$?
# outbad: the bytes of the program's output that are not printable ASCII, tab or newline (memory read as text: e.g. unreadable form names)
bad=$(LC_ALL=C tr -d '\11\12\40-\176' < "$W/run.out" | wc -c)
printf 'ok\t-\tbuilt\t%s\t%s\t%s\n' "$ran" "$(sha256sum "$W/run.out" | cut -c1-16)" "$bad"
