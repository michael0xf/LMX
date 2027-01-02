#!/bin/sh
# run_all_in234.sh (haiku, 2 January 2027): the twelve array-input probes on coder's tool of in234 (/tmp/k3-coder-fast-in234/generations/tool-gcc/lmx, coder's
# message: the fix is in /tmp/k3-tree-opus-in234). The results go to a new folder /tmp/k3-coder-haiku-arr-in234 and to table-in234.tsv beside this script.
# The waiting for the tool is done outside the room (see the wait line in my note); this script is the run itself, through room_wsl_q.sh.
export TOOL=/tmp/k3-coder-fast-in234/generations/tool-gcc/lmx
export OUT=/tmp/k3-coder-haiku-arr-in234
export TABLE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/array-input/table-in234.tsv
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/array-input/run_all.sh
echo "run_all_in234 end"
