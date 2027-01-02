# a copy of the comparing tool that counts the comparisons it really makes (and those skipped for want of a base), then translates the kernel with it. count.sh NAME
N=${1:?name}; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }; T=$(ls -d /tmp/k3-speed-cmp.???? | head -1); G=/tmp/k3-coder-fast-speed-cmp2/generations/b/3; W=$(mktemp -d /tmp/k3-speed-count.XXXX); cp $G/lmx.c $G/lmx.build $G/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static KernelLmx \* (l_Records_owner_place_to_ref_same_\w+)\(KernelLmx \* owner, size_t offset, char \* label\)\n\{\n", s, re.M)
body_end = s.index("\n}\n", m.end())
body = s[m.end():body_end]
cmp_at = re.search(r"if \(\(\(\(uintptr_t\)owner\)\)", body) or re.search(r"if \([^\n]*uintptr_t[^\n]*\) \{", body)
head = "    { __atomic_add_fetch(&lm_cmp_entered, 1, __ATOMIC_RELAXED); }\n"
body = body[:cmp_at.start()] + "    __atomic_add_fetch(&lm_cmp_made, 1, __ATOMIC_RELAXED);\n" + body[cmp_at.start():]
s = s[:m.end()] + head + body + s[body_end:]
decl = "#include <stdio.h>\n#include <stdlib.h>\nstatic unsigned long lm_cmp_entered, lm_cmp_made;\nstatic void lm_cmp_say(void) { if (lm_cmp_entered) fprintf(stderr, \"CMPCOUNT entered %lu compared %lu\\n\", lm_cmp_entered, lm_cmp_made); }\n__attribute__((constructor)) static void lm_cmp_reg(void) { atexit(lm_cmp_say); }\n"
open(p, "w", encoding="utf-8", errors="surrogateescape").write(decl + s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
setsid bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T $W data_rows > /tmp/k3-speed-$N-check.log 2>&1 < /dev/null &
L=/tmp/k3-coder-fast-$N/log; i=0; while [ $i -lt 100 ] && ! grep -q "^--- product 1, by" $L 2>/dev/null; do sleep 10; i=$((i+1)); done
grep "^--- product 1, by" $L; grep -rh "CMPCOUNT\|place differs" /tmp/k3-coder-fast-$N | sort | uniq -c | head
