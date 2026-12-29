# meas.sh TOOLFOLDER LABEL [TREE]: the start of a tool (no arguments): seven timed runs of its own binary, then its C with patch_arena.py built by TinyCC and run once
S=$(cd "$(dirname "$0")" && pwd)
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
G=$1; P=/tmp/k3-coder-sonnet-meas-$2; rm -rf "${P:?}"; mkdir -p $P; cp $G/lmx $G/lmx.c $G/lmx.lmx $G/lmx.build $P/; ulimit -s 524288; cd $P
for i in 1 2 3 4 5 6 7; do /usr/bin/time -a -o times -f "%U %S %e %M" ./lmx > /dev/null 2>&1; done
awk '/^[0-9]/ {c=$1+$2; if (!n++ || c<m) m=c; if (n==1 || $3<w) w=$3; r=$4} END {printf "START runs=%d cpu_min=%.2f s wall_min=%.2f s resident=%d KiB\n", n, m, w, r}' times
python3 -I $S/patch_arena.py $P/lmx.c || exit 1
cd "${3:-/tmp/k3-tree-sonnet-s1}"; . tools/lmx_dev/target_row.sh; lmx_target "$P/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
$TCC -B"$TCC_LIBDIR" $CFLAGS $XFLAGS -o $P/lmx-walk $P/lmx.c $LIBS 2>&1 | head -5
cp $P/lmx.lmx $P/lmx-walk.lmx; cd $P && ./lmx-walk 2>&1 | grep -a "^OTHER\|^GAP\|^WAIT\|^BESIDE\|^DEADSTRUCT\|^TABLE \|^OWNER\|^REACH\|^NAMES\|^TABLES\|^REST\|^DEADNAME\|^BUILDER\|^MEMORY" | if [ -n "$LM_GAPS" ]; then cat; else tail -40; fi
echo "-- mmap threshold fixed at 128 KiB"; GLIBC_TUNABLES=glibc.malloc.mmap_threshold=131072:glibc.malloc.trim_threshold=131072 ./lmx-walk 2>&1 | grep -a "^MEMORY"
for i in 1 2 3 4 5; do GLIBC_TUNABLES=glibc.malloc.mmap_threshold=131072:glibc.malloc.trim_threshold=131072 /usr/bin/time -a -o times2 -f "%U %S %e %M" ./lmx > /dev/null 2>&1; done; awk '/^[0-9]/ {c=$1+$2; if (!n++ || c<m) m=c} END {printf "START with the fixed threshold cpu_min=%.2f s\n", m}' times2
