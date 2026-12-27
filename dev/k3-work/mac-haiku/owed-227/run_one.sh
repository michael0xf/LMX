#!/bin/sh
# run_one.sh (mac-haiku, 27 December 2026): one owed program by its name, on one kernel copy, tool and runner, both roads.
# Usage, from the repository root, through the memory window:
#   sh dev/k3-work/mac-haiku/owed-227/run_one.sh KERNEL TOOL RUNNER LABEL NAME
# The raw row goes to build/mac-haiku/owed-226-LABEL.tsv (the table is merged by make_owed_table.py).
set -u
if [ "$#" -lt 5 ]; then
    echo "usage: run_one.sh KERNEL TOOL RUNNER LABEL NAME" >&2
    exit 2
fi
R=$(pwd)
M=$R/dev/k3-work/mac-haiku/owed-227
MT_FOLDER=$M python3 -B "$R/dev/k3-work/mac-haiku/store-by-name-227/run_store.py" "$1" "$2" "$3" "$5" > "$R/build/mac-haiku/owed-226-$4.tsv" 2> "$R/build/mac-haiku/owed-226-$4.log"
echo "one row exit $?"
echo "one row done"
