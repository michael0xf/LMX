# the print again over the product already built
P=/tmp/k3-coder-speed-lay/layout_probe/product; W=$(mktemp -d /tmp/k3-speed-lay2.XXXX); cp $P/lmx.c $P/lmx.build $P/lmx.lmx $W/ 2>/dev/null
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static [^\n;]*\bl_Records_owner_index_method_input_to_ref_\w+\(KernelLmx \* owner, size_t index, char \* method, char \* input\)\n\{\n", s, re.M)
s = s[:m.end()] + '    if (owner && index < owner->length && strcmp(input, "n") == 0) fprintf(stderr, "LAY instance %p its storage %p field %p field-instance %ld field-storage %ld\\n", (void *)owner, owner->storage, ((void **)owner->storage)[index], (long)((char *)((void **)owner->storage)[index] - (char *)owner), (long)((char *)((void **)owner->storage)[index] - (char *)owner->storage));\n' + s[m.end():]
m = re.search(r"^static [^\n;]*\bl_Records_owner_index_input_to_ref_read_\w+\(KernelLmx \* owner, size_t index, char \* method, char \* input\)\n\{\n", s, re.M)
s = s[:m.end()] + '    if (owner && index < owner->length && strcmp(input, "n") == 0) fprintf(stderr, "LAY by-path owner %p storage %p field %p field-owner %ld field-storage %ld\\n", (void *)owner, owner->storage, ((void **)owner->storage)[index], (long)((char *)((void **)owner->storage)[index] - (char *)owner), (long)((char *)((void **)owner->storage)[index] - (char *)owner->storage));\n' + s[m.end():]
m = re.search(r"^( +)int s = (l_lm_program__Model_up_run_\w+)\(.*?(l_Records_owner_index_input_to_ref_read_\w+\(l_Records_owner_above_to_ref_up_\w+\(lm0_graph\), 0U, \"\", \"n\"\))", s, re.M)
s = s[:m.start()] + m.group(1) + 'fprintf(stderr, "MODEL is %p\\n", (void *)' + m.group(3) + ');\n' + s[m.start():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write("#include <stdio.h>\n#include <string.h>\n" + s)
PY
cd $W && /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm && { ./lmx > out 2>&1; echo "exit $?"; grep "LAY\|MODEL" out; }
