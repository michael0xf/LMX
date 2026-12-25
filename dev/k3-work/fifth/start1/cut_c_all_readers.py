# cut_c.py IN_C OUT_C N: the product's C for a start from the program's own text: kernel_end 0, and every step by an index of N or
# more, of whatever Structure it is asked (only the root has so many cells), counted from the kernel's end
import re, sys
s = open(sys.argv[1], errors="surrogateescape").read(); n = int(sys.argv[3])
s = s.replace("(arena->kernel_end) = %dU;" % n, "(arena->kernel_end) = 0U;")
# fifth: the system's end is counted in the own root too (program rows are bound from it): the packages' cells alone stay before
import re as _re
s = _re.sub(r"\(arena->system_end\) = (\d+)U;", lambda m: "(arena->system_end) = %dU;" % (int(m[1]) - n if int(m[1]) >= n else int(m[1])), s)
# every reader that takes (owner, index, ...): the input reads and the places made at need are steps too
call = re.compile(r"l_Records_owner_index[A-Za-z_]*_[0-9a-f]{16}\(")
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
