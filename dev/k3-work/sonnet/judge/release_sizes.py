# release_sizes.py LMX.C: every release of an arena of more than 16 chunks prints its chunks, bytes and owner entries to the standard error
import re, sys
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
m = re.search(r"(?m)^static int (l_Arena_arena_release_[0-9a-f]{16})\(KernelArena \* (\w+)\)\n\{\n", t)
assert m, "release not found"
a = m.group(2)
t = t[:m.end()] + ("    if (%s) { size_t n = 0, u = 0, o = 0; for (KernelChunk * c = %s->first; c; c = c->next) { n++; u += c->used; o += c->owned; }\n"
                   "      for (KernelChunk * c = %s->eternal_first; c; c = c->next) { n++; u += c->used; o += c->owned; }\n"
                   "      if (n > 16) fprintf(stderr, \"REL arena=%%p chunks=%%zu used=%%zu owned=%%zu\\n\", (void *) %s, n, u, o); }\n") % (a, a, a, a) + t[m.end():]
if "#include <stdio.h>" not in t:
    last = [x.end() for x in re.finditer(r"(?m)^typedef struct (\w+) \1;$", t)][-1]
    t = t[:last] + "\n#include <stdio.h>\n" + t[last:]
open(p, "w", encoding="utf-8").write(t)
