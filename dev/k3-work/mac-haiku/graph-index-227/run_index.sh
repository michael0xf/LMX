#!/bin/sh
# run_index.sh (mac-haiku, 27 December 2026): the eight index, length, element-write and leading-backslash rows of make_index.py on one
# kernel, tool and runner. Usage, from the repository root, through the memory window:
#   sh dev/k3-work/mac-haiku/graph-index-227/run_index.sh KERNEL TOOL RUNNER LABEL [NOTE]
# KERNEL: a writable copy of the kernel folder (the translator writes its cases into it); TOOL: the translator beside its companion
# files (TOOL.c, TOOL.lmx, lmx.build); RUNNER: the LM3 runner built from that kernel; LABEL names the outputs; NOTE goes into the table.
# Raw rows: build/mac-haiku/graph-index-LABEL.tsv; table: dev/k3-work/mac-haiku/graph-index-227/ROWS-LABEL.tsv and TABLE-LABEL.md.
set -u
if [ "$#" -lt 4 ]; then
    echo "usage: run_index.sh KERNEL TOOL RUNNER LABEL [NOTE]" >&2
    exit 2
fi
R=$(pwd)
M=$R/dev/k3-work/mac-haiku/graph-index-227
MT_NOTE=${5:-}
export MT_NOTE
MT_FOLDER=$M python3 -B "$R/dev/k3-work/mac-haiku/store-by-name-227/run_store.py" "$1" "$2" "$3" > "$R/build/mac-haiku/graph-index-$4.tsv" 2> "$R/build/mac-haiku/graph-index-$4.log"
echo "run exit $?"
MT_FOLDER=$M python3 -B "$R/dev/k3-work/mac-haiku/store-by-name-227/make_table.py" "$4" "$R/build/mac-haiku/graph-index-$4.tsv"
echo "table exit $?"
echo "index rows done"
