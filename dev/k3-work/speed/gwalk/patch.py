import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"KernelLmx \* root = l_Stub_program_to_ref_lmx_read_[0-9a-f]+\(arena, path\);\n", s); assert m
st = re.search(r"\bl_Types_arena_to_ref_lmx_structure_[0-9a-f]+", s).group(0)
s = s[:m.end()] + "    gw(root, %s(arena));\n" % st + s[m.end():]
at = s.index("\nstatic ", s.index("#include <"))
decl = re.search(r"^static KernelLmx \* %s\(KernelArena \* arena\);\n" % st, s, re.M)
assert decl
s = s[:decl.end()] + "extern void gw(KernelLmx *, KernelLmx *);\n" + s[decl.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
