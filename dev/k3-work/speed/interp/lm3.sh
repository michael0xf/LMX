# one check of the LM3 script docs_spec_manifest.lm3 by tools/lm3 built with symbols: times, then samples by method and by library
R=/mnt/c/Nyasha_Planet/LMX; I=$R/dev/k3-work/speed/interp; M=/tmp/k3-speed-lm3; ulimit -s 524288; TEXT=$R/tools/lm3/docs_spec_manifest.lm3
rm -rf "${M:?}"; mkdir -p $M/clean/docs $M/b; cp -r $R/docs/spec $M/clean/docs/
sed -e 's|"$TCC" -B|"$TCC" -g -B|' -e "s|^REPO=.*|REPO=$R|" -e "s|^HERE_LM3=.*|HERE_LM3=$R/tools/lm3|" $R/tools/lm3/build.sh > $M/b/build.sh; cp -r $R/tools/lm3/lm3.lm2 $R/tools/lm3/pkg $M/b/
sh $M/b/build.sh /home/mtk/k3-tool/lmx $M/b/lmx >$M/b/log 2>&1 || { tail -5 $M/b/log; exit 1; }
P=$M/b/lmx; echo "symbols $(nm $P | grep -c ' [tT] ')"
for i in 1 2; do printf '%s\n%s\ncheck\n' $TEXT $M/clean | /usr/bin/time -f "user %U sys %S elapsed %e maxKiB %M" $P >$M/out 2>$M/err; echo "exit $?"; tail -1 $M/err; done; head -2 $M/out
printf '%s\n%s\ncheck\n' $TEXT $M/clean | python3 -I $I/many.py 1 $P
printf '%s\n%s\ncheck\n' $TEXT $M/clean | python3 -I $I/lib.py 1 0 $P
uptime
