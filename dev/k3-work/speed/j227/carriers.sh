# which products of the j227c tool carry the walker: the methods Walk_* defined in each product's lmx.c
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-coder-fast-speed-j227/generations/b/3; T=/tmp/k3-speed-j227-tree; M=/tmp/k3-speed-car; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M
rm -rf /tmp/k3-speed-j227-src; mkdir -p /tmp/k3-speed-j227-src; (cd $R && git archive origin/main docs/com.mtk.map tools lmx-dev/libraries third_party seed -o /tmp/k3-speed-j227-src/x.tar) && tar -x -C /tmp/k3-speed-j227-src -f /tmp/k3-speed-j227-src/x.tar
say() { n=$1; c=$2; if [ -s $c ]; then echo "$n: C bytes $(stat -c %s $c), methods $(grep -c '^/\*@\? definition ' $c), walker $(grep -cE '^static [^;]*\bl_Walk_[A-Za-z0-9_]+\(.*\)$' $c), interpreter $(grep -cE '^static [^;]*\bl_Interpreter_[A-Za-z0-9_]+\(.*\)$' $c)"; else echo "$n: no C"; fi; }
mkdir -p $M/empty/src $M/empty/out; printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $M/empty/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/empty/src/recipe.lm2
mkdir -p $M/stand; printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
one() { n=$1; shift; mkdir -p $M/$n/stage $M/$n/out; (cd /tmp/k3-speed-j227-src && STAGE=$M/$n/stage "$@" > $M/$n/build.log 2>&1)
  if [ -f $M/$n/stage/ready ]; then $G/lmx $M/$n/stage/recipe.lm2 $M/$n/stage/src $M/$n/stage/program.lm2 $M/$n/out > $M/$n/tool.log 2>&1; say $n $M/$n/out/lmx.c; grep -a -m2 "tool: exit" $M/$n/tool.log; else echo "$n: not staged: $(tail -1 $M/$n/build.log | cut -c1-120)"; fi; }
one rules_server sh tools/astra_mcp/native/build.sh $M/stand/lmx $M/b1
one commander sh docs/com.mtk.map/lmx_commander/native/build.sh $M/stand/lmx $M/b2
one loader sh lmx-dev/libraries/install/build.sh $M/stand/lmx $M/b3 loader
cat $M/*/build.log 2>/dev/null | head -30; ls $M/commander $M/commander/stage /tmp/k3-speed-j227-src; rm -rf "${M:?}" /tmp/k3-speed-j227-src
