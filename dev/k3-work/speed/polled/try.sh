F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/polled; M=/tmp/k3-speed-polled; rm -rf "${M:?}"; mkdir -p $M
for f in 0 1 2; do /usr/bin/gcc -O2 -DFORM=$f $F/try.c $F/again.c -o $M/f$f || exit 1; done
for r in 1 2 3 4 5 6 7; do for f in 0 1 2; do /usr/bin/time -f "%U" -a -o $M/t$f $M/f$f >> $M/out$f; done; done
for f in 0 1 2; do echo "form $f: $(sort -n $M/t$f | tr '\n' ' ') answers: $(sort -u $M/out$f)"; done; uptime; rm -rf "${M:?}"
