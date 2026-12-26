# one start of the tool (a three-line program, the short way): who asks, binds and finds names, and how often. The tool in /home/mtk/k3-tool
A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed; M=/tmp/k3-speed-names; G=/home/mtk/k3-tool; ulimit -s 524288
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"
rm -rf "${M:?}"; mkdir -p $M/c $M/o; head -1 $G/COMMIT
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2
printf '%s\n' 'Box:' '    a :int 1' 'Box\a := 2' > $M/c/program.lm2
for f in Names_arena_slot_lookup Names_arena_address_record_bind Names_arena_bytes_count_intern Names_arena_bytes_count_find Names_arena_address_lookup; do
  mkdir -p $M/$f.d; python3 -I $I/activity/intern.py $G/lmx.c $M/$f.d/x.c $f 2>/dev/null && $CC -o $M/$f.d/lmx $M/$f.d/x.c $A && cp $G/lmx.lmx $G/lmx.c $G/lmx.build $M/$f.d/
  $M/$f.d/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o >/dev/null 2>$M/$f.err; echo "== $f exit $?"; grep ^intern $M/$f.err | awk '{s[$3]+=$2} END {for (k in s) print s[k], k}' | sort -rn | head -9
done
