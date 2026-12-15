# Hybrid of a generated C file: revert ONE mechanical class of the address form onto the dotted spelling of the
# accepted emission, to see by a run which class carries a behavioural difference.
#   python -I hybrid.py IN_C OUT_C reads|writes|both
# reads:  (& (X)) -> f        becomes  X.f          (X an identifier, optionally indexed)
# writes: T * l2_tN = (& (X)); followed by lines using l2_tN->  become uses of X. (the declaration line is dropped)
import io
import re
import sys

source, target, mode = sys.argv[1:4]
text = io.open(source, encoding="utf-8", errors="replace").read()
if mode in ("reads", "both"):
    for _ in range(6):
        new = re.sub(r"\(& \((l2_[A-Za-z_0-9]+)(\[[^\]]*\])?\)\) -> ([a-z_]+)", r"\1\2.\3", text)
        new = re.sub(r"\(& \((l2_[A-Za-z_0-9]+ -> [a-z_]+)\)\) -> ([a-z_]+)", r"\1.\2", new)
        new = re.sub(r"\(&\(l2_[A-Za-z_0-9]+\[[^\]]*\]\)\)->", lambda m: m.group(0)[3:-3] + ".", new)
        if new == text:
            break
        text = new
if mode in ("writes", "both"):
    out = []
    lines = text.split("\n")
    i = 0
    reverted = 0
    while i < len(lines):
        m = re.match(r"^(\s*)[A-Za-z_][A-Za-z_0-9]* \* (l2_t\d+|l2_wp\d+_[a-z_0-9]+) = \(& \((l2_[A-Za-z_0-9]+)\)\);$", lines[i])
        if m:
            pointer, record = m.group(2), m.group(3)
            j = i + 1
            used = False
            while j < len(lines) and re.search(r"\b" + pointer + r"\s*->", lines[j]):
                out.append(re.sub(r"\b" + pointer + r"\s*->\s*([a-z_]+)", record + "." + r"\1", lines[j]))
                used = True
                j += 1
            if used:
                reverted += 1
                i = j
                continue
        out.append(lines[i])
        i += 1
    text = "\n".join(out)
    print("typed pointer writes reverted:", reverted)
io.open(target, "w", encoding="utf-8", newline="").write(text)
left = len(re.findall(r"->", text))
print("arrow operators left:", left)
