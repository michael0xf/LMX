# one check of the LM3 script (helper's case-trial3, the clean tree): times, then samples by method and by library with its caller
I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; D=/tmp/k3-helper-lm3-218-20261225-218; P=$D/case-trial3/product/lmx; M=/tmp/k3-speed-lm3; ulimit -s 524288
TEXT=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first/trial/docs_spec_manifest.lm3
rm -rf "${M:?}"; mkdir -p $M/clean/docs; cp -r $D/docs/spec $M/clean/docs/
nm $P | grep -c " [tT] "
for i in 1 2; do printf '%s\n%s\ncheck\n' $TEXT $M/clean | /usr/bin/time -f "user %U sys %S elapsed %e maxKiB %M" $P >$M/out 2>$M/err; echo "exit $?"; tail -1 $M/err; done; head -2 $M/out
printf '%s\n%s\ncheck\n' $TEXT $M/clean | python3 -I $I/many.py 1 $P
printf '%s\n%s\ncheck\n' $TEXT $M/clean | python3 -I $I/lib.py 1 0 $P
uptime
