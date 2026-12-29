# the judges by one tool: judge.sh TOOL — ten lines, the old Mix and Astra's (forms, storage), the C's hash without its two head lines
T=$1
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/ten.sh $T/lmx
for M in /tmp/k3-opus-m8k /tmp/k3-opus-m8L; do [ -d $M ] || { echo "no $M"; continue; }; cd $M; export CC=$M/tcc ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; [ -x $CC ] || export CC=/tmp/k3-opus-m8k/tcc
  for c in forms storage; do sh docs/com.mtk.map/validation/native/check_$c.sh $T/lmx > /tmp/k3-speed-judge-$$-$c.log 2>&1; echo "$(basename $M) check_$c exit $?"; done; done
echo "lmx.c sha256 from line 3: $(tail -n +3 $T/lmx.c | sha256sum | cut -c1-16)"
