#!/bin/bash
# One interpreted run of a source under gdb with the call tracer, on the EXISTING debug producer of OUT (no compile).
#   TRACE_ONLY=fn1,fn2 bash d5_gdb.sh OUT LOG SRC [RUNS] [ENTRY]
# OUT holds graph_trans-dbg.exe (built by d3_dbg.sh); the run starts in OUT. TRACE_ONLY names the traced functions.
GDB=/c/Qt/Tools/mingw1310_64/bin/gdb.exe
O=$1; L=$2; SRC=$3; RUNS=${4:-1}; ENTRY=$5
ARGS="0 entry 0 -- run $SRC $RUNS"
[ -n "$ENTRY" ] && ARGS="$ARGS $ENTRY"
export _NO_DEBUG_HEAP=1
( cd $O && $GDB -batch -x C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/gdb_trace.txt --args $O/graph_trans-dbg.exe $ARGS > $L 2>&1; echo "gdb exit $?" )
grep -a "^ *\(<-\|lmx_\)\|EXITED\|TRACE\|STOP\|CONTINUE" $O/$L | cut -c1-300 | head -n 400
grep -a -n -A7 "Traceback" $O/$L | cut -c1-240 | head -n 12
