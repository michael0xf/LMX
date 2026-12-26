# the whole docs check: tools/lm3/run_docs.py on this checkout, by a gcc -O1 runner of /home/mtk/k3-tool; the Python check beside it
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-docsfull; ulimit -s 524288; export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "${M:?}"; mkdir -p $M; head -1 /home/mtk/k3-tool/COMMIT
printf '#!/bin/sh\nfor a; do shift; case $a in -B*|-Werror) ;; *) set -- "$@" "$a" ;; esac; done\nexec /usr/bin/gcc -O1 -w "$@"\n' > $M/cc; chmod +x $M/cc; sed "s/1212/2560/g; s|^HERE=.*|HERE=$R/tools/lm3|; s|^REPO=.*|REPO=$R|" $R/tools/lm3/build.sh > $M/build.sh
TCC=$M/cc sh $M/build.sh /home/mtk/k3-tool/lmx $M/run >$M/log 2>&1 || { tail -5 $M/log; exit 1; }
cd $R; export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0='*'
/usr/bin/time -f "python user %U elapsed %e" python3 tools/check_docs.py >$M/py.out 2>$M/py.err; echo "exit $?"; tail -1 $M/py.err
PRODUCT=$M/run /usr/bin/time -f "lm3 user %U sys %S elapsed %e maxKiB %M" python3 tools/lm3/run_docs.py >$M/lm.out 2>$M/lm.err; echo "exit $?"; tail -3 $M/lm.err | cut -c1-200; head -c 200 $M/lm.out; echo; uptime
