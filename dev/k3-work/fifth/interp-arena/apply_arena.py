# apply_arena.py KERNEL_FOLDER: the interpreter gives a sys call the arena of the current Thread although the program's graph has no word
# `KernelArena` (fifth, 26 December; opus: take it from the kernel it runs in). The value is an address the kernel's method takes: where the
# program's graph names no such TYPE, it goes as a bare pointer. By anchors over main 18faae8e54 (221) or later.
import io, sys
K = sys.argv[1]
p = K + "/interpreter.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
import re
m = re.findall(r"( +)if: written_count[^\n]*&& arena_type = 0\n +flow := Interpreter\\state_rule_to_int\\refuse\(state \"the arena of the Thread has no TYPE in this graph\"\)\n", s)
assert len(m) == 1, len(m)
line = re.search(r" +if: written_count[^\n]*&& arena_type = 0\n +flow := Interpreter\\state_rule_to_int\\refuse\(state \"the arena of the Thread has no TYPE in this graph\"\)\n", s).group(0)
ind = m[0]
new = (ind + "else:\n" + ind + "    # the program's graph names no `KernelArena`: the address goes to the kernel's method as a bare pointer\n"
       + ind + "    arena_type := Types\\arena_to_ref_lmx\\pointer(arena)\n")
pre = ind + "if: arena_type != 0\n" + ind + "    arena_type := Builder\\arena_type_count\\pointers(arena arena_type 1U 0)\n" + line
assert s.count(pre) == 1, s.count(pre)
s = s.replace(pre, pre.replace(line, new))
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok interpreter")
