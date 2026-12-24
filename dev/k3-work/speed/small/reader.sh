R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-rdr; rm -rf $D; mkdir -p $D; G=/tmp/k3-coder-fast-j196/generations/b/3; ulimit -s 524288
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root; $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -g -o $D/lmx $G/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1; cp $G/lmx.lmx $D/lmx.lmx; cp $G/lmx.c $D/lmx.c
wc -lc $D/lmx.lmx; head -c 600 $D/lmx.lmx; echo; uptime; cd $D; python3 -I $R/dev/k3-work/speed/small/reader.py $D/lmx
