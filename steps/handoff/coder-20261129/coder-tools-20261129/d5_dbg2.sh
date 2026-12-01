#!/bin/bash
# A debug graph producer (the interpreter's kernel with debug info) of a set whose labels are given explicitly, and one
# plain interpreted run. The labels -rt02/-graph02 of d3_dbg.sh are not assumed.
#   bash d5_dbg2.sh STAGE RT_LABEL GRAPH_LABEL FE_LABEL OUT SRC [RUNS] [ENTRY]
# STAGE holds RT_LABEL/driver.c, GRAPH_LABEL/graph_trans.c and FE_LABEL/l2_libc.o. The run starts in OUT.
GCC=/c/Qt/Tools/mingw1310_64/bin/gcc.exe
S=$1; RT=$2; GL=$3; FE=$4; O=$5; SRC=$6; RUNS=${7:-1}; ENTRY=$8
mkdir -p $O
DEFS="-DLMX_OBSERVE_WALK=0 -I $S/headers --param ggc-min-heapsize=16384 --param ggc-min-expand=20 -Dmain=l2_generated_main -Dlmx_root_launch=l2_driver_root_launch -Dlmx_root_launch_tapped=l2_driver_root_launch_tapped -Dlmx_merge_owned=l2_driver_merge_owned -Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned -Dlmx_merge_used_owned=l2_driver_merge_used_owned -Dlmx_service_post=l2_driver_service_post"
if [ ! -f $O/graph_trans-dbg.o ] || [ $S/$GL/graph_trans.c -nt $O/graph_trans-dbg.o ]; then
    $GCC -pipe -std=c99 -O0 -g $DEFS -c $S/$GL/graph_trans.c -o $O/graph_trans-dbg.o 2> $O/gt.cc.log || { echo "graph_trans.c compile failed"; tail -n 5 $O/gt.cc.log; exit 1; }
fi
if [ ! -f $O/driver-dbg.o ] || [ $S/$RT/driver.c -nt $O/driver-dbg.o ]; then
    # the kernel itself is compiled without the program's -D renames (as the runtime build does)
    $GCC -pipe -std=c99 -O0 -g -DLMX_OBSERVE_WALK=0 -I $S/headers --param ggc-min-heapsize=16384 --param ggc-min-expand=20 -c $S/$RT/driver.c -o $O/driver-dbg.o 2> $O/drv.cc.log || { echo "driver.c compile failed"; tail -n 5 $O/drv.cc.log; exit 1; }
fi
$GCC $O/graph_trans-dbg.o $O/driver-dbg.o $S/$FE/l2_libc.o -o $O/graph_trans-dbg.exe 2> $O/link.log || { echo "link failed"; cat $O/link.log | cut -c1-200; exit 1; }
( cd $O && ./graph_trans-dbg.exe 0 entry 0 -- run $SRC $RUNS $ENTRY > run-plain.log 2>&1; echo "plain run exit $? | $(grep -a 'graph: run answered' run-plain.log | cut -c1-80)" )
