# the check of 3a over the split (natives/): 80 cases and 6000 letters, in a fresh tree
R=/mnt/c/Nyasha_Planet/LMX; S=$R/dev/k3-work/speed; T=/tmp/k3-speed-nat/tree
rm -rf /tmp/k3-speed-nat /tmp/k3-coder-fast-speed-nat4 /tmp/k3-coder-speed-ml; mkdir -p $T
git -c safe.directory=$R -C $R archive HEAD lmx-dev/kernel-3 tools seed third_party | tar -x -C $T
cp $S/natives/kernel-3/kernel/*.lm2 $T/lmx-dev/kernel-3/kernel/; cp $S/3a/kernel-3/kernel/stub.lm2 $T/lmx-dev/kernel-3/kernel/
cp $S/3a/kernel-3/tests/many_letters_linux.lm2 $T/lmx-dev/kernel-3/tests/
printf "many_letters_linux\tmany_letters_linux.lm2\tPostManyLetters\\\\turn\t0\tmany\n" >> $T/tools/lmx_dev/acceptance_cases.tsv
echo HEAD > $T/.k3-work; cd $T
C=$(grep -iE "^[a-z0-9_]*(memory|collect|thread|turn|mail|post|data_rows|pair|translate|root|name|reader|printer|native|sys_)[a-z0-9_]*\s" tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -v many_letters | sort -u | head -80 | tr "\n" " ")
[ -z "$ONLY" ] || C="$ONLY"
bash $R/tools/lmx_dev/room_wsl.sh bash tools/lmx_dev/fast_check_wsl.sh speed-nat4 "$T" - $C ${ONLY:-many_letters_linux} >/dev/null 2>&1
i=0; while [ $i -lt 400 ]; do grep -q FAST-DONE /tmp/k3-coder-fast-speed-nat4/log 2>/dev/null && break; i=$((i+1)); sleep 5; done
grep -E "GENERATIONS|FAIL|^===|^tool: exit" /tmp/k3-coder-fast-speed-nat4/log | head -8
P=/tmp/k3-coder-fast-speed-nat4/generations/acceptance/many_letters_linux/product/lmx
ulimit -s 524288
/usr/bin/time -f "6000 letters with 3a: %es %MKiB" timeout 500 $P > /tmp/ml.out
awk "NR%3==1" /tmp/ml.out | tr "\n" ";"; tail -1 /tmp/ml.out
