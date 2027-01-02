# patch the product's C: at each read of an input of an instance's method, print every record under the instance once: path, offset from the instance, word 0 of the TYPE
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
helper = r'''
#include <stdio.h>
#include <stdlib.h>
static void lm_dump(char *inst, char *node, char *path, int depth) {
    size_t len = ((KernelLmx *)node)->length; void **st = (void **)((KernelLmx *)node)->storage;
    if (!st || len > 40 || depth > 4) return;
    for (size_t i = 0; i < len; i++) {
        char *rec = (char *)st[i]; if (!rec) continue; char q[120]; snprintf(q, sizeof q, "%s.%zu", path, i);
        fprintf(stderr, "REC %p %s %ld %d\n", (void *)inst, q, (long)(rec - inst), *(void **)(rec - 8) == *(void **)(node - 8));
        if (*(void **)(rec - 8) == *(void **)(node - 8) && (char *)((KernelLmx *)rec)->parent == node) lm_dump(inst, rec, q, depth + 1);
    }
}
'''
m = re.search(r"^static [^\n;]*\bl_Records_owner_index_method_input_to_ref_\w+\(KernelLmx \* owner, size_t index, char \* method, char \* input\)\n\{\n", s, re.M)
s = s[:m.start()] + helper + s[m.start():m.end()] + '    if (owner && strcmp(input, "n") == 0) { static void *seen[16]; static int k; int j = 0; while (j < k && seen[j] != (void *)owner) j++; if (j == k && k < 16) { seen[k++] = owner; fprintf(stderr, "INST %p len %zu storage %ld\\n", (void *)owner, owner->length, (long)((char *)owner->storage - (char *)owner)); lm_dump((char *)owner, (char *)owner, "", 0); } }\n' + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write("#include <string.h>\n#include <stdio.h>\n" + s)
