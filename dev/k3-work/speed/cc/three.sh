# the C of the tool compiled by TinyCC, gcc -O1 and gcc -O2: the compile, then the start, the translation of the kernel and one LM3 script by each.
# -Werror of lmx.build is left out for gcc. Waits for a quiet machine (load under 6, at most 40 minutes)
R=/mnt/c/Nyasha_Planet/LMX; G=/home/mtk/k3-tool; D=/tmp/k3-speed-cc; ulimit -s 524288
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; C=$(head -1 $G/COMMIT)
n=0; while [ $(cut -d. -f1 /proc/loadavg) -ge 6 ] && [ $n -lt 2400 ]; do sleep 20; n=$((n+20)); done; echo "started $(date +%H:%M) load $(cut -d' ' -f1 /proc/loadavg), kernel $C"
rm -rf "${D:?}"; mkdir -p $D/src $D/c $D/clean/docs; git -c "safe.directory=*" -C $R archive "$C" -- lmx-dev/kernel-3 | tar -x -C $D/src; cp -r $R/docs/spec $D/clean/docs/; K=$D/src/lmx-dev/kernel-3
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $D/c/recipe.lm2; printf '%s\n' 'Box:' '    a :int 1' 'Box\a := 2' > $D/c/program.lm2
F="-D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1"
printf '#!/bin/sh\nexec %s "$@"\n' "$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc" > $D/cc-tcc
for o in 1 2; do cat > $D/cc-gcc$o <<W
#!/bin/sh
for a; do shift; case \$a in -B*|-Werror) ;; *) set -- "\$@" "\$a" ;; esac; done
exec /usr/bin/gcc -O$o -w "\$@"
W
done
chmod +x $D/cc-tcc $D/cc-gcc1 $D/cc-gcc2
echo "== compile of the tool's C ($(wc -c < $G/lmx.c) bytes)"
for c in tcc gcc1 gcc2; do mkdir -p $D/$c/o $D/$c/k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $D/$c/
  ( ulimit -v 2621440; /usr/bin/time -f "$c compile: %e s elapsed, %U user, %M KiB peak" $D/cc-$c $F -o $D/$c/lmx $D/$c/lmx.c $A -lm ) >$D/$c/cc.log 2>&1 || echo "$c compile FAILED"; grep -m3 "compile:\|error\|memory" $D/$c/cc.log | cut -c1-200; done
echo "== start, a small program (user / elapsed / peak KiB)"
for i in 1 2 3 4 5; do for c in tcc gcc1 gcc2; do [ -x $D/$c/lmx ] && /usr/bin/time -f "$c start %U %e %M" $D/$c/lmx $D/c/recipe.lm2 $D/c $D/c/program.lm2 $D/$c/o 2>&1 >/dev/null | tail -1; done; done
echo "== translation of the kernel"
for i in 1 2; do for c in tcc gcc1 gcc2; do [ -x $D/$c/lmx ] && ( cd $D/$c/k && /usr/bin/time -f "$c kernel %U %e %M" $D/$c/lmx $K/recipe.lm2 $K $K/tool-program.lm2 $D/$c/k 2>&1 >/dev/null | tail -1 ); done; done
for c in gcc1 gcc2; do cmp $D/tcc/k/lmx.c $D/$c/k/lmx.c && echo "$c: the kernel's C is byte for byte the tcc one"; done
echo "== one LM3 script (manifest check), runner compiled by each"
sed -e "s|^HERE=.*|HERE=$R/tools/lm3|" -e "s|^REPO=.*|REPO=$R|" -e "s/1212/2560/g" $R/tools/lm3/build.sh > $D/build.sh
for c in tcc gcc1 gcc2; do TCC=$D/cc-$c sh $D/build.sh $G/lmx $D/$c/run >$D/$c/run.log 2>&1 || { echo "$c runner not built"; tail -3 $D/$c/run.log; }; done
for i in 1 2 3; do for c in tcc gcc1 gcc2; do [ -x $D/$c/run ] && printf '%s\n%s\ncheck\n' $R/tools/lm3/docs_spec_manifest.lm3 $D/clean | /usr/bin/time -f "$c lm3 %U %e %M" $D/$c/run 2>&1 >/dev/null | tail -1; done; done
rm -rf "${D:?}"; echo "ended $(date +%H:%M) load $(cut -d' ' -f1 /proc/loadavg)"
