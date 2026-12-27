# calls of three methods in one translation of Mix's forms, by the j227c tool with entry hooks
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/twice; G=/tmp/k3-coder-fast-speed-j227/generations/b/3; M=/tmp/k3-speed-crc; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/tool $M/out $M/in
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/tool/; cp /tmp/k3-speed-mix/recipe.lm2 $M/in/; cp -r /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 $M/in/
/usr/bin/gcc -O1 -w -c $D/hook.c -o $M/hook.o || exit 1
/usr/bin/gcc -O1 -fno-inline -no-pie -w -finstrument-functions -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -x none $M/hook.o -latomic -lm || exit 1
( cd $M/out && $M/tool/lmx $M/in/recipe.lm2 $M/in/src $M/in/program.lm2 $M/out >run.out 2>run.err; echo "exit $?" )
nm -n $M/tool/lmx | awk '$2 ~ /[tT]/ {print $1, $3}' > $M/nm; grep -a "^call " $M/out/run.err | while read x a c; do echo "$a $c"; done > $M/raw
python3 -I - $M/nm $M/raw <<'PY'
import sys, bisect, collections, re
t = sorted((int(l.split()[0], 16), l.split()[1]) for l in open(sys.argv[1]) if len(l.split()) == 2); at = [x for x, _ in t]
c = collections.Counter()
for l in open(sys.argv[2]):
    a, n = l.split(); c[t[bisect.bisect_right(at, int(a, 16)) - 1][1]] += int(n)
want = r"name_number_to_ref|arena_slot_lookup|values_to_int_collected|reach_[facw]|size_to_int_info_expand|named_to_ref_ref_fou|step_out_to_int_adv|slot_out_to_int_call|slot_key_to_int_block|package_to_ref_lmx_reach|slot_limit_into_to_int_head|name_to_int_modifier"
for n, v in sorted(c.items()):
    if re.search(want, n): print(v, n)
PY
grep -a "bytes taken as stored\|taken as stored" $M/out/run.out | head -3; wc -c $M/in/src/*.lm2 $M/in/src/*/*.lm2 2>/dev/null | head -5; sha256sum $M/in/src/examples/mix.lm2 | cut -c1-20
rm -rf "${M:?}"
