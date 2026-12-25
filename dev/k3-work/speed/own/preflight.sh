# preflight.sh LMX_C LMX_LMX ARGS… (in WSL)
R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-own; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; C=$1; G=$2; shift 2
python3 -I $R/dev/k3-work/speed/own/preflight.py $C $D/pf.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/pf $D/pf.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp $G $D/pf.lmx; timeout 600 $D/pf "$@" >$D/pfout 2>$D/pferr; echo "exit $?"; grep -c ^preflight $D/pferr; grep ^preflight $D/pferr | head -12
