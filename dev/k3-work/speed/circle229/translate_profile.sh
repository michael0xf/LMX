# the translator of the 228 candidate (read only), gcc -O1 -g: instructions, seconds and a profile of the four translations
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-coder-fast-j228b/generations/b/3; T=/tmp/k3-tree-opus-j228b; W=/tmp/k3-speed-p229; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
TW=/tmp/k3-speed-catcc; R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; mkdir -p $TW; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $TW/tcc; chmod +x $TW/tcc; export PATH=$TW:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
bash $R/dev/k3-work/speed/carried/input.sh; rm -rf "${W:?}"; mkdir -p $W/tool $W/out $W/stand
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/tool/; /usr/bin/gcc -O1 -g -fno-omit-frame-pointer -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
cat > $W/stand/lmx <<'S'
#!/bin/sh
cp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"
exit 3
S
chmod +x $W/stand/lmx
rm -rf /tmp/k3-speed-ca-src; mkdir -p /tmp/k3-speed-ca-src; (cd $R && git archive d52cb02c7) | tar -x -C /tmp/k3-speed-ca-src
for n in astra_mcp commander; do STAGE=$W/$n; export STAGE; mkdir -p $STAGE
  case $n in astra_mcp) (cd /tmp/k3-speed-ca-src && sh tools/astra_mcp/native/build.sh $W/stand $STAGE/build) >$STAGE/log 2>&1;; *) (cd /tmp/k3-speed-ca-src && sh docs/com.mtk.map/lmx_commander/native/build.sh $W/stand/lmx $STAGE/build) >$STAGE/log 2>&1;; esac
  [ -f $STAGE/ready ] || { echo "$n not prepared"; tail -3 $STAGE/log; }; done
S=$T/lmx-dev/kernel-3
one() { name=$1; shift; mkdir -p $W/out/$name; cd $W/out/$name
  $P stat -x, -e instructions:u,task-clock -o stat $W/tool/lmx "$@" . >run.out 2>&1; echo "== $name exit $? $(awk -F, '/instructions/{printf "%.1f G", $1/1e9} /task-clock/{printf " %.1f s", $1/1000}' stat)"
  $P record -q -F 499 --user-callchains -g -o perf.data $W/tool/lmx "$@" . >rec.out 2>&1
  echo "-- self"; $P report -i perf.data --no-children -g none 2>/dev/null | grep -v '^#' | grep % | head -14 | awk '{print $1, $NF}'
  echo "-- with callees"; $P report -i perf.data --children -g none 2>/dev/null | grep -v '^#' | grep % | head -40 | awk '{print $1, $2, $NF}'; rm -f perf.data; }
[ -n "$ONLY" ] || one unit $S/recipe.lm2 $S $S/tool-program.lm2
[ -n "$ONLY" ] || one mix /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2
for n in commander astra_mcp; do [ -f $W/$n/ready ] && one $n $W/$n/recipe.lm2 $W/$n/src $W/$n/program.lm2; done
