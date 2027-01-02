# where the copies put a field against the method's Structure: the distance, per call, in the product of the hn234 tool. layout.sh
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/compare; T=$(mktemp -d /tmp/k3-speed-lay.XXXX); cp -r /tmp/k3-tree-opus-hn234/. $T/
tr -d '\r' < $D/layout.lm2 > $T/lmx-dev/kernel-3/programs/layout_probe.lm2; printf 'layout_probe\t../programs/layout_probe.lm2\tProbe\\run\t0\tdistances\n' >> $T/tools/lmx_dev/acceptance_cases.tsv
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
rm -rf /tmp/k3-coder-speed-lay; LMX_KEEP=1 bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-hn234/generations/b/3/lmx /tmp/k3-coder-speed-lay --jobs 1 layout_probe > /tmp/k3-speed-lay.log 2>&1
grep -E "=== [0-9]+ of" /tmp/k3-speed-lay.log; P=/tmp/k3-coder-speed-lay/layout_probe/product; [ -f $P/lmx.c ] || { cat /tmp/k3-coder-speed-lay/layout_probe/tool.out | tail -3; exit 1; }
python3 -I - $P/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static [^\n;]*\bl_Records_owner_index_method_input_to_ref_\w+\(KernelLmx \* owner, size_t index, char \* method, char \* input\)\n\{\n", s, re.M)
s = s[:m.end()] + '    if (owner && index < owner->length && strcmp(input, "n") == 0) fprintf(stderr, "LAY method %s input %s owner %p index %zu record %p distance %ld\\n", method, input, (void *)owner, index, ((void **)owner->storage)[index], (long)((char *)((void **)owner->storage)[index] - (char *)owner));\n' + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write("#include <stdio.h>\n#include <string.h>\n" + s)
PY
cd $P && /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lay lmx.c -latomic -lm && ./lay 2>&1 | grep LAY; echo "exit $?"
