#!/bin/bash
# coder: the counters of the entries of the executor of the kernel for one source under the Graph tool of the slice
# P0/MIX A4 (2.4), three runs under gdb (gdb_exec.py):
#   check        `check FILE`          the build only: the nine entries of the executor must answer 0, the builder not 0;
#   check-parts  `check FILE parts lines`  the same for the document read in parts (the mode of A4);
#   run          `run FILE`            the positive control: the executor is entered when a supplier is called.
# The run is under gdb, in OUT (the tool writes its launch log into its working directory).
#   bash a4_exec.sh GRAPH SRC OUT
GDB=/c/Qt/Tools/mingw1310_64/bin/gdb.exe
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
G=$1; SRC=$2; O=$3
[ -x "$G" ] || { echo "A4-EXEC-REFUSED: no Graph tool $G"; exit 5; }
mkdir -p $O
printf '%s\n' "set pagination off" "set confirm off" "set python print-stack full" "source $T/gdb_exec.py" > $O/exec.txt
export _NO_DEBUG_HEAP=1
one() {
    local name=$1; shift
    ( cd $O && $GDB -batch -x $O/exec.txt --args $G 0 entry 0 -- "$@" > $O/exec-$name.log 2>&1; echo "gdb exit $?" )
    grep -a -E "^EXEC|MISSING|LIMIT|Traceback|Error" $O/exec-$name.log | cut -c1-200
}
one check check "$SRC"
one check-parts check "$SRC" parts lines
one run run "$SRC"
