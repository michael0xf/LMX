# instrument.py IN OUT HELPER (haiku, 24 December 2026): a copy of a product's C with the probe of helper.c before the definition of
# l_Printer_arena_place_field_3beeca4ea3bc28f8 and one call of it as the first statement of that definition; the three headers the probe uses come first.
import sys
src_path, out_path, helper_path = sys.argv[1], sys.argv[2], sys.argv[3]
lines = open(src_path, encoding="utf-8", errors="replace").read().split("\n")
name = "static int l_Printer_arena_place_field_3beeca4ea3bc28f8(KernelArena * arena, void ** place)"
idx = [i for i, l in enumerate(lines) if l.rstrip("\r") == name]
if len(idx) != 1:
    raise SystemExit("definition found %d times" % len(idx))
i = idx[0]
if lines[i + 1].rstrip("\r").strip() != "{":
    raise SystemExit("no opening brace after the definition: %r" % lines[i + 1][:60])
helper = open(helper_path, encoding="utf-8").read().rstrip("\n").split("\n")
out = (["#include <stdio.h>", "#include <unistd.h>", "#include <sys/syscall.h>"]
       + lines[:i] + helper + lines[i:i + 2]
       + ['    haiku_probe_arena(arena, "Printer_arena_place_field");']
       + lines[i + 2:])
open(out_path, "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("instrumented", src_path, "->", out_path, "definition at line", i + 1)
