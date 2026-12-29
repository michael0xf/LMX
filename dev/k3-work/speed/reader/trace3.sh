# the H tool that keeps the thunk text and writes it at exit; then the lines around every lm_out. The work folder stays in /tmp.
W=$(mktemp -d /tmp/k3-speed-tt.XXXX); G=/tmp/k3-coder-fast-t232H/generations/tool-gcc; cp $G/lmx.c $G/lmx.build $W/; [ -f $G/lmx.lmx ] && cp $G/lmx.lmx $W/
python3 -I - $W/lmx.c $W/thunks.txt <<'PY'
import sys, re
p = sys.argv[1]; out = sys.argv[2]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
name = "l_NativeThunks_text_bytes_count_stars_to_i_b6d3fb574e8e3632"
m = re.search(r"^static int %s\(([^\n]*)\)\n\{\n" % name, s, re.M); assert m
t = m.group(1).split(",")[0].split()[-1].lstrip("*")
s = s[:m.start()] + "static LowerText * tk_text;\nstatic char *tk_copy; static size_t tk_n;\nstatic void tk_keep(void){ extern void *realloc(void *, size_t); tk_copy = realloc(tk_copy, tk_text->used + 1); __builtin_memcpy(tk_copy, tk_text->bytes, tk_text->used); tk_n = tk_text->used; }\n__attribute__((destructor)) static void tk_dump(void){ if (tk_copy) { FILE *f = fopen(\"%s\", \"w\"); fwrite(tk_copy, 1, tk_n, f); fclose(f); } }\n" % out + s[m.start():]
i = s.index("static int %s(" % name, s.index("tk_dump")); i = s.index("\n{\n", i) + 3
s = s[:i] + "    tk_text = %s; tk_keep();\n" % t + s[i:]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -include stdio.h -o $W/lmx $W/lmx.c -latomic -lm || exit 1
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/mix.sh $W/lmx 2>&1 | tail -4
echo "thunk text: $W/thunks.txt $(grep -c . $W/thunks.txt)"; grep -c "lm_out" $W/thunks.txt; grep "lm_out :" $W/thunks.txt | sed 's/^ *//' | sort | uniq -c | head -30
