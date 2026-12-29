# translate the LMX Commander by one tool. commander.sh TOOLFOLDER OUT [SOURCEROOT]
#   TOOLFOLDER holds lmx.c, lmx.build and (if the tool has one) lmx.lmx: /home/mtk/k3-tool-230 (230) or /tmp/k3-coder-fast-tg5/generations/tool-gcc (231)
#   SOURCEROOT: a checkout with docs/com.mtk.map (default: HEAD of the repository, archived). The C lies in OUT/out, the words in OUT/out/run.out
R=/mnt/c/Nyasha_Planet/LMX; G=${1:?tool folder}; W=${2:?out folder}; S=$3; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W/tool $W/stand $W/src $W/out $W/c
if [ -z "$S" ]; then (cd $R && git -c safe.directory='*' archive HEAD docs) | tar -x -C $W/src; S=$W/src; fi
cp $G/lmx.c $G/lmx.build $W/tool/; [ -f $G/lmx.lmx ] && cp $G/lmx.lmx $W/tool/
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
# build.sh is run with a stand in place of the tool: it only keeps the three things the tool would be given
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $W/stand/lmx; chmod +x $W/stand/lmx
STAGE=$W/c; export STAGE; (cd $S && ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 sh docs/com.mtk.map/lmx_commander/native/build.sh $W/stand/lmx $STAGE/build) >$STAGE/log 2>&1
[ -f $STAGE/ready ] || { tail -20 $STAGE/log; exit 1; }
cd $W/out && ../tool/lmx $STAGE/recipe.lm2 $STAGE/src $STAGE/program.lm2 . >run.out 2>&1; rc=$?
echo "exit $rc"; grep -v "part of a graph" run.out | head -40 | cut -c1-200; ls
