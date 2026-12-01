#!/bin/bash
# A debug image of immutable_formal on a runtime (kernel with debug info) and the two root-mode runs under gdb.
#   bash d7_dbg.sh PC_DIR STAGE RT_DIR FE_DIR OUT_DIR TAG
# PC_DIR: the suite's native output folder of the row (its emitted p.c is compiled again with -g against the stage's headers).
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
GCC=/c/Qt/Tools/mingw1310_64/bin/gcc.exe
GDB=/c/Qt/Tools/mingw1310_64/bin/gdb.exe
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
P=$1; S=$2; RT=$3; FE=$4; O=$5; TAG=$6
mkdir -p $O
DEFS="-DLMX_OBSERVE_WALK=0 -I $S/headers --param ggc-min-heapsize=16384 --param ggc-min-expand=20 -Dmain=l2_generated_main -Dlmx_root_launch=l2_driver_root_launch -Dlmx_root_launch_tapped=l2_driver_root_launch_tapped -Dlmx_merge_owned=l2_driver_merge_owned -Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned -Dlmx_merge_used_owned=l2_driver_merge_used_owned -Dlmx_service_post=l2_driver_service_post"
cp $P/p.c $O/p-$TAG.c
$GCC -pipe -std=c99 -O0 -g $DEFS -c $O/p-$TAG.c -o $O/p-$TAG.o 2> $O/p-$TAG.cc.log || { echo "p.c compile failed"; tail -n 5 $O/p-$TAG.cc.log; exit 1; }
$GCC -pipe -std=c99 -O0 -g -DLMX_OBSERVE_WALK=0 -I $S/headers --param ggc-min-heapsize=16384 --param ggc-min-expand=20 -c $RT/driver.c -o $O/driver-$TAG-dbg.o 2> $O/driver-$TAG.cc.log || { echo "driver.c compile failed"; tail -n 5 $O/driver-$TAG.cc.log; exit 1; }
$GCC $O/p-$TAG.o $O/driver-$TAG-dbg.o $FE/l2_libc.o -o $O/immutable_formal-$TAG-dbg.exe 2> $O/link-$TAG.log || { echo "link failed"; exit 1; }
echo "image $O/immutable_formal-$TAG-dbg.exe; plain runs: root0 exit $( $O/immutable_formal-$TAG-dbg.exe 0 entry 7 > /dev/null 2>&1; echo $? ) root1 exit $( $O/immutable_formal-$TAG-dbg.exe 0 entry 7 walkroot 1 > /dev/null 2>&1; echo $? )"
export _NO_DEBUG_HEAP=1
for root in 0 1; do
    if [ $root = 0 ]; then ARGS="0 entry 7"; else ARGS="0 entry 7 walkroot 1"; fi
    $GDB -batch -x $TMP/gdb_d7c.txt --args $O/immutable_formal-$TAG-dbg.exe $ARGS > $O/gdb-root$root.log 2>&1
    echo "=== root$root ($ARGS): gdb exit $?"
    grep -v "^\[\|^warning\|^Reading\|^New Thread\|^Using host\^(gdb) \|^Breakpoint 1 at\|^$" $O/gdb-root$root.log | cut -c1-220
done
