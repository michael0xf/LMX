# the heap at its peak during the start alone (massif, by allocating call); and the arena's used against capacity is not seen here
W=/tmp/k3-speed-mm; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W; cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
cd $W; valgrind --tool=massif --massif-out-file=m.out --depth=8 --threshold=1.0 --peak-inaccuracy=0.5 ./lmx > /dev/null 2>&1; echo "massif $?"
ms_print m.out > m.txt; grep -E "^ [0-9]+\.[0-9]|^\S*[0-9]+,[0-9]+,[0-9]+" m.txt | head -5
peak=$(grep -n "peak" m.out | head -1); awk '/heap_tree=peak/{f=1} f' m.out | head -60 | sed -E 's/_[0-9a-f]{16}//g' | cut -c1-200
rm -rf $W
