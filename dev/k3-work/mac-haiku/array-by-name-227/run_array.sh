#!/bin/sh
# run_array.sh (mac-haiku, 27 December 2026): the eighteen array-by-name programs of this folder on one kernel, tool and runner, both roads.
# Usage, from the repository root, through the memory window:
#   sh dev/k3-work/mac-haiku/array-by-name-227/run_array.sh KERNEL TOOL RUNNER LABEL [NOTE]
# KERNEL: a writable copy of its own (the translator writes its cases into it); TOOL and RUNNER of the same kernel.
# Raw rows: build/mac-haiku/array-by-name-LABEL.tsv; the table: ROWS-LABEL.tsv and TABLE-LABEL.md in this folder.
set -u
if [ "$#" -lt 4 ]; then
    echo "usage: run_array.sh KERNEL TOOL RUNNER LABEL [NOTE]" >&2
    exit 2
fi
R=$(pwd)
M=$R/dev/k3-work/mac-haiku/array-by-name-227
MT_NOTE=${5:-}
export MT_NOTE
MT_FOLDER=$M python3 -B "$R/dev/k3-work/mac-haiku/store-by-name-227/run_store.py" "$1" "$2" "$3" > "$R/build/mac-haiku/array-by-name-$4.tsv" 2> "$R/build/mac-haiku/array-by-name-$4.log"
echo "run exit $?"
MT_FOLDER=$M python3 -B "$R/dev/k3-work/mac-haiku/store-by-name-227/make_table.py" "$4" "$R/build/mac-haiku/array-by-name-$4.tsv"
echo "table exit $?"
echo "array rows done"
