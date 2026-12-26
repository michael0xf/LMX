#!/bin/sh
# dev/k3-work/mac-haiku/rows/run_rows.sh (mac-haiku, 23 December 2026): the programs of a rows table (TSV: case, file, entry, expected,
# note; no header) run ALONE on the tool of LMX_TOOL, the way examples' run_examples.sh runs its programs, except that the entry is the
# one the row gives. One line a case: "<case> RETURN <n>" (the program ends with n, 0 to 127), "<case> ENDED <n>" (another exit, e.g.
# 134 for an abort), "<case> REFUSED <code>: <words>" (the tool refuses), "<case> TCC: ..." or "<case> PREP: ...".
#   LMX_TOOL=<tool folder: lmx, lmx.lmx, sources/> LMX_PROGRAMS=<folder of the program files> \
#     sh dev/k3-work/mac-haiku/rows/run_rows.sh <work folder, outside the checkout> <rows.tsv>      (from the root of the checkout)
# The kernel's modules come from the tool folder's sources, as in run_examples.sh. Nothing is written outside the work folder.
set -u
ROOT=$(pwd)
W0=${1:?work folder}
ROWS=${2:?rows tsv}
M=${LMX_TOOL:?tool folder}
PROGS=${LMX_PROGRAMS:?folder of the program files}
# pinned in dev/k3-work/mac-haiku/tools/lmx_dev_pinned (the preparer of blob 8efba364 and its shim), so a move of the checkout does not change a run
PREP=${LMX_PREPARE_CASE_SH:-$ROOT/dev/k3-work/mac-haiku/tools/lmx_dev_pinned/prepare_case.sh}
SHIM=${LMX_SHIM:-$ROOT/dev/k3-work/mac-haiku/tools/lmx_dev_pinned/mac_shim.h}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
MODS=$(ls "$M"/sources/kernel/*.lm2 "$M"/sources/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
TAB=$(printf '\t')
mkdir -p "$W0" || exit 2
while IFS="$TAB" read -r cname file entry expected note; do
    case "$cname" in ''|'#'*) continue ;; esac
    W=$W0/$cname
    rm -rf "$W"
    mkdir -p "$W/product" "$W/out" || exit 2
    if ! sh "$PREP" "$M/sources" "$W/sources" "$PROGS/$file" "$entry" > "$W/prep.out" 2>&1 < /dev/null; then
        printf '%s PREP: %s\n' "$cname" "$(head -n 1 "$W/prep.out" | cut -c1-200)"
        continue
    fi
    ( cd "$W" && "$M/lmx" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err" < /dev/null )
    told=$?
    if [ "$told" != 0 ] || [ ! -f "$W/product/lmx.c" ]; then
        printf '%s REFUSED %s: %s\n' "$cname" "$told" "$(cat "$W/tool.out" "$W/tool.err" | grep -v '^ *$' | grep -v '^tool: exit' | head -n 2 | tr '\n' ' ' | cut -c1-260)"
        continue
    fi
    if ! "$TCC" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -include "$SHIM" \
        -o "$W/product/lmx" "$W/product/lmx.c" > "$W/cc.out" 2>&1 < /dev/null; then
        printf '%s TCC: %s\n' "$cname" "$(grep -m 2 -v '^ *$' "$W/cc.out" | tr '\n' ' ' | cut -c1-260)"
        continue
    fi
    ( cd "$W" && LMX_KERNEL_TEST_ROOT="$ROOT" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell LMX_KERNEL_TEST_OUT="$W/out" \
        perl -e 'alarm 60; exec @ARGV' "$W/product/lmx" > "$W/run.out" 2> "$W/run.err" < /dev/null )
    ran=$?
    if [ "$ran" -le 127 ]; then
        printf '%s RETURN %s\n' "$cname" "$ran"
    else
        printf '%s ENDED %s: %s\n' "$cname" "$ran" "$(cat "$W/run.out" "$W/run.err" | head -n 3 | tr '\n' ' ' | cut -c1-260)"
    fi
done < "$ROWS"
