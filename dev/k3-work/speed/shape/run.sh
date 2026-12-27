F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/shape; M=/tmp/k3-speed-shape; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; rm -rf "${M:?}"; mkdir -p $M
for s in 0 4 1 2 3; do /usr/bin/gcc -O2 -w -DSHAPE=$s $F/shape.c -o $M/s$s || exit 1; done
for r in 1 2 3; do for s in 0 4 1 2 3; do $P stat -x, -e task-clock,L1-dcache-load-misses:u $M/s$s >>$M/out$s 2>>$M/stat$s; done; done
for s in 0 4 1 2 3; do echo "shape $s: ms $(awk -F, '/task-clock/ {print $1}' $M/stat$s | sort -n | tr '\n' ' ') misses $(awk -F, '/L1-dcache/ {print $1; exit}' $M/stat$s) $(sort -u $M/out$s)"; done; uptime; rm -rf "${M:?}"
