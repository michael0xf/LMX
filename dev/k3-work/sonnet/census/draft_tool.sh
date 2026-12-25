# build and run the checks of the SLJIT runtime draft with a given emitter: draft.sh TAG EMITTER
set -u
W=/tmp/k3-sonnet-draft-$1
rm -rf $W; mkdir -p $W/tree $W/P/src/modules $W/P/out
cd /mnt/c/Nyasha_Planet/LMX && git archive HEAD lmx-dev docs/runtime_server/sljit third_party/sljit third_party/lmx_c99_compact/vendor tools | tar -x -C $W/tree
cd $W/tree
J=docs/runtime_server/sljit
cp "$2" $W/P/src/modules/sljit_emit.lm2
cp $J/*.lm2 $W/P/src/modules/
for file in $J/check/*.lm2; do case "$file" in */program.lm2|*/recipe.lm2) ;; *) cp "$file" $W/P/src/modules/ ;; esac; done
export LMX_PACKAGES=$W/tree/lmx-dev/libraries LMX_LIBRARIES=$W/tree/third_party/lmx_c99_compact/vendor
(ulimit -v $((1212 * 1024)) && timeout 900 ${TOOL:-/home/mtk/k3-tool/lmx} "$PWD/$J/check/recipe.lm2" $W/P/src "$PWD/$J/check/program.lm2" $W/P/out) > $W/tool.out 2>&1 || { echo "translate failed $?"; tail -5 $W/tool.out; exit 3; }
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
(ulimit -v $((1212 * 1024)) && timeout 300 $TCC -B/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -DSLJIT_PROT_EXECUTABLE_ALLOCATOR=1 -Ithird_party/sljit/sljit_src -pthread -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o $W/P/out/lmx $W/P/out/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0) > $W/cc.out 2>&1 || { echo "compile failed"; head -5 $W/cc.out; exit 4; }
(cd $W/P/out && timeout 300 ./lmx) > $W/run.out 2>&1
echo "run exit $?"; tail -12 $W/run.out
