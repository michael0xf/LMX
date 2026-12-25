# cut_c.py IN_C OUT_C N: the product's C for a start from the program's own text: kernel_end 0, and every step by an index of N or
# more, of whatever Structure it is asked (only the root has so many cells), counted from the kernel's end
import re, sys
s = open(sys.argv[1], errors="surrogateescape").read(); n = int(sys.argv[3])
s = s.replace("(arena->kernel_end) = %dU;" % n, "(arena->kernel_end) = 0U;")
call = re.compile(r"l_Records_owner_index(?:_input)?_to_ref_read_[0-9a-f]{16}\(")
cuts = []
for m in call.finditer(s):
    i, depth = m.end(), 0
    while i < len(s) and s[i] != "\n":
        c = s[i]
        if c == "(": depth += 1
        elif c == ")":
            if not depth: break
            depth -= 1
        elif c == "," and not depth:
            v = re.compile(r", (\d+)U(?=[),])").match(s, i)
            if v and int(v[1]) >= n: cuts.append((v.start(1), v.end(1), str(int(v[1]) - n)))
            break
        i += 1
for a, b, t in sorted(set(cuts), reverse=True):
    s = s[:a] + t + s[b:]
open(sys.argv[2], "w", errors="surrogateescape").write(s)
