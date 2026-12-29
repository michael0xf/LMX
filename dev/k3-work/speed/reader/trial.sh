# the H tool with `var@` written as `@` by the thunk writer: the ten lines and the old Mix (forms, storage). The work folder stays in /tmp.
W=$(mktemp -d /tmp/k3-speed-tt.XXXX); G=/tmp/k3-coder-fast-t232H/generations/tool-gcc; cp $G/lmx.c $G/lmx.build $W/; [ -f $G/lmx.lmx ] && cp $G/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
name = "l_NativeThunks_text_bytes_count_stars_to_i_b6d3fb574e8e3632"
m = re.search(r"^static int %s\(([^\n]*)\)\n\{\n" % name, s, re.M); assert m
ps = [a.split()[-1].lstrip("*") for a in m.group(1).split(",")]
t, b, c, st = ps[:4]
i = s.index('if ((%s == 1U) && (%s[0] == ' % (c, b), m.end())
s = s[:i] + 'if ((%s == 4U) && (__builtin_memcmp(%s, "var@", 4) == 0)) { return l_LowerOut_text_word_to_int_add_%s(%s, "@void"); }\n    ' % (c, b, re.search(r"l_LowerOut_text_word_to_int_add_([0-9a-f]{16})", s).group(1), t) + s[i:]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
cp $G/lmx.build $W/lmx.build; sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/ten.sh $W/lmx
# the Mix program by mix.sh keeps its C: the line TinyCC stops at
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/mix.sh $W/lmx | tail -3
M=$(ls -td /tmp/k3-speed-mixq.* | head -1); export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; . /tmp/k3-opus-m8k/tools/lmx_dev/target_row.sh; lmx_target $M/out/lmx.build "$ATOMIC"
/tmp/k3-opus-m8k/tcc $CFLAGS -std=c99 -o $M/out/bin $M/out/lmx.c $LIBS 2>&1 | head -3; n=$(/tmp/k3-opus-m8k/tcc $CFLAGS -std=c99 -o $M/out/bin $M/out/lmx.c $LIBS 2>&1 | grep -o "lmx.c:[0-9]*" | head -1 | cut -d: -f2); [ -n "$n" ] && sed -n "$((n-2)),${n}p" $M/out/lmx.c | cut -c1-300
