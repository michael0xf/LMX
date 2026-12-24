R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-ch; rm -rf $D; mkdir -p $D; ulimit -s 524288; TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
G=$(ls -d /tmp/k3-coder-fast-j19*/generations/b/3 | tail -1); echo "tool $G"
python3 -I $R/dev/k3-work/speed/chars/count.py $G/lmx.c $D/c.c && $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/c $D/c.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp $G/lmx.lmx $D/c.lmx; wc -c < $D/c.lmx; $D/c >/dev/null 2>$D/err; grep ^calls $D/err | sort -k2 -rn | head -24 | sed "s/_[0-9a-f]\{16\}$//"
