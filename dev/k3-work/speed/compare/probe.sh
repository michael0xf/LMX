# why no comparison is written: a copy of the built tool says, at the first places, which condition of the wrapper holds. probe.sh
T=$(ls -d /tmp/k3-speed-cmp.???? | head -1); G=/tmp/k3-coder-fast-speed-cmp1/generations/b/3; W=$(mktemp -d /tmp/k3-speed-probe.XXXX); cp $G/lmx.c $G/lmx.build $G/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static int (l_Walk_state_owner_text_text_to_int_graph__980d\w+)\(WalkState \* state, KernelLmx \* owner, LowerText \* text\)\n\{\n    size_t offset = 0U;\n", s, re.M)
k = re.search(r"\bl_Walk_state_node_kernel_to_int_of_the_ker\w*", s).group(0); f = re.search(r"\bl_Arena_arena_address_position_find\w*", s).group(0)
probe = "    { static int said = 0; if (said < 12) { size_t o = 0; int a = %s(state, owner); int b = %s(state->arena, (unsigned char *)owner, &o); fprintf(stderr, \"PROBE kernel %%d find %%d offset %%zu base %%p owner %%p\\n\", a, b, o, (void *)state->arena->graph_base, (void *)owner); said++; } }\n" % (k, f)
s = s[:m.end()] + probe + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
rm -rf /tmp/k3-coder-speed-probe; bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T $W/lmx /tmp/k3-coder-speed-probe --jobs 1 data_rows > /tmp/k3-speed-probe.log 2>&1
grep -h PROBE /tmp/k3-coder-speed-probe/data_rows/tool.err | head -12; echo "lines: $(grep -c PROBE /tmp/k3-coder-speed-probe/data_rows/tool.err)"; grep -E "=== [0-9]+ of" /tmp/k3-speed-probe.log
echo "comparisons in the program's C: $(grep -o 'owner_place_to_ref_same_[0-9a-f]*(' /tmp/k3-coder-speed-probe/data_rows/product/lmx.c | wc -l)"
