#!/bin/bash
# A debug graph producer (the interpreter's kernel with debug info) of a set and one interpreted run under gdb.
#   bash d3_dbg.sh STAGE TAG OUT GDB_SCRIPT SOURCE INTERP_EXIT RUNS [ENTRY]
# STAGE holds TAG-graph02 (graph_trans.c), TAG-rt02 (driver.c), TAG-feh01 (l2_libc.o). The run is the tool's interp
# step: graph_trans-prod.exe 0 entry <interp_exit> -- run <source> <runs> [entry]; it starts in OUT.
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
GCC=/c/Qt/Tools/mingw1310_64/bin/gcc.exe
GDB=/c/Qt/Tools/mingw1310_64/bin/gdb.exe
S=$1; TAG=$2; O=$3; X=$4; SRC=$5; IX=$6; RUNS=$7; ENTRY=$8
mkdir -p $O
DEFS="-DLMX_OBSERVE_WALK=0 -I $S/headers --param ggc-min-heapsize=16384 --param ggc-min-expand=20 -Dmain=l2_generated_main -Dlmx_root_launch=l2_driver_root_launch -Dlmx_root_launch_tapped=l2_driver_root_launch_tapped -Dlmx_merge_owned=l2_driver_merge_owned -Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned -Dlmx_merge_used_owned=l2_driver_merge_used_owned -Dlmx_service_post=l2_driver_service_post"
if [ ! -f $O/graph_trans-dbg.o ] || [ $S/$TAG-graph02/graph_trans.c -nt $O/graph_trans-dbg.o ]; then
    $GCC -pipe -std=c99 -O0 -g $DEFS -c $S/$TAG-graph02/graph_trans.c -o $O/graph_trans-dbg.o 2> $O/gt.cc.log || { echo "graph_trans.c compile failed"; tail -n 5 $O/gt.cc.log; exit 1; }
fi
if [ ! -f $O/driver-dbg.o ] || [ $S/$TAG-rt02/driver.c -nt $O/driver-dbg.o ]; then
    # the kernel itself is compiled without the program's -D renames (as the runtime build does)
    $GCC -pipe -std=c99 -O0 -g -DLMX_OBSERVE_WALK=0 -I $S/headers --param ggc-min-heapsize=16384 --param ggc-min-expand=20 -c $S/$TAG-rt02/driver.c -o $O/driver-dbg.o 2> $O/drv.cc.log || { echo "driver.c compile failed"; tail -n 5 $O/drv.cc.log; exit 1; }
fi
$GCC $O/graph_trans-dbg.o $O/driver-dbg.o $S/$TAG-feh01/l2_libc.o -o $O/graph_trans-dbg.exe 2> $O/link.log || { echo "link failed"; exit 1; }
ARGS="0 entry $IX -- run $SRC $RUNS"
[ -n "$ENTRY" ] && ARGS="$ARGS $ENTRY"
( cd $O && ./graph_trans-dbg.exe $ARGS > run-plain.log 2>&1; echo "plain run exit $? | $(grep -a 'graph: run answered' run-plain.log | cut -c1-80)" )
if [ -n "$X" ]; then
    export _NO_DEBUG_HEAP=1
    ( cd $O && $GDB -batch -x $X --args $O/graph_trans-dbg.exe $ARGS > gdb.log 2>&1; echo "gdb exit $?" )
    grep -v "^\[\|^warning\|^Reading\|^New Thread\|^Using host\^(gdb) \|^Breakpoint .* at\|^$" $O/gdb.log | cut -c1-240 | head -n 150
fi
