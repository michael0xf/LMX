# the branches of the head lookup in the docs check, on the tool's kernel with aged/apply.py, the ext4 clone, gcc -O1
R=/mnt/c/Nyasha_Planet/LMX; I=$R/dev/k3-work/speed; M=/tmp/k3-speed-agedcount; C=/opt/apps/LMX; ulimit -s 524288; export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0='*'
rm -rf "${M:?}"; mkdir -p $M/keep; head -1 /home/mtk/k3-tool/COMMIT
printf '#!/bin/sh\nfor a; do shift; case $a in -B*|-Werror) ;; *) set -- "$@" "$a" ;; esac; done\nexec /usr/bin/gcc -O1 -w "$@"\n' > $M/cc; chmod +x $M/cc
sed "s/1212/2560/g; s|^HERE=.*|HERE=$C/tools/lm3|; s|^REPO=.*|REPO=$C|; s#^\(git -c .*archive \"\$FULL\".*\)\$#\1\npython3 -I $I/aged/apply.py \"\$T/lmx-dev/kernel-3/kernel\"#; s#^.*\"\$TCC\" -B.*\$#python3 -I $I/interp/branches.py \"\$T/case/product/lmx.c\" $M/counted.c \&\& cp $M/counted.c \"\$T/case/product/lmx.c\"\n&#" $C/tools/lm3/build.sh > $M/build.sh
(cd $C && TCC=$M/cc sh $M/build.sh /home/mtk/k3-tool/lmx $M/run) >$M/log 2>&1 || { tail -5 $M/log; exit 1; }
printf '#!/bin/sh\ncat > %s/keep/in; w=$(sed -n 2p %s/keep/in); cp -r "$w" %s/keep/work; sed -i "s|$w|%s/keep/work|g" %s/keep/in; printf "\\n0\\n"\n' $M $M $M $M $M > $M/keep.sh; chmod +x $M/keep.sh
cd $C; git log -1 --format='clone %h'; PRODUCT=$M/keep.sh python3 tools/lm3/run_docs.py >/dev/null 2>$M/k.err || tail -3 $M/k.err
/usr/bin/time -f "user %U elapsed %e" $M/run <$M/keep/in >$M/out 2>$M/err; echo "exit $?"; grep -a "^heads\|^runs\|^user" $M/err; uptime
rm -rf "${M:?}"
