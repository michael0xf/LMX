#!/bin/sh
# run_owed.sh (mac-haiku, 27 December 2026): the owed-forms programs on one kernel, tool and runner, both roads.
# Usage, from the repository root, through the memory window:
#   sh dev/k3-work/mac-haiku/owed-227/run_owed.sh KERNEL TOOL RUNNER LABEL [NOTE]
# KERNEL must be a writable copy of the kernel folder of its own (the translator writes its cases into it).
# Raw rows: build/mac-haiku/owed-LABEL.tsv; the table is made by make_owed_table.py from them.
set -u
if [ "$#" -lt 4 ]; then
    echo "usage: run_owed.sh KERNEL TOOL RUNNER LABEL [NOTE]" >&2
    exit 2
fi
R=$(pwd)
M=$R/dev/k3-work/mac-haiku/owed-227
MT_NOTE=${5:-}
export MT_NOTE
MT_FOLDER=$M python3 -B "$R/dev/k3-work/mac-haiku/store-by-name-227/run_store.py" "$1" "$2" "$3" > "$R/build/mac-haiku/owed-$4.tsv" 2> "$R/build/mac-haiku/owed-$4.log"
echo "run exit $?"
MT_FOLDER=$M python3 -B "$R/dev/k3-work/mac-haiku/store-by-name-227/make_table.py" "$4" "$R/build/mac-haiku/owed-$4.tsv"
echo "table exit $?"
echo "owed rows done"
