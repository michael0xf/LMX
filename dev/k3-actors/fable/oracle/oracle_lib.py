# Helpers of fable_pc's oracle pages: trees in the dump's form and records in the format of
# lmx-dev/kernel-3/tests/parser-set-reference.txt. Nothing here reads the Reader or kernel/operations.lm2.
import io, re
REFERENCE = "lmx-dev/kernel-3/tests/parser-set-reference.txt"

def A(t): return ("A", t)
def F(h, *c): return ("F", h, list(c))
def S(*c): return ("S", list(c))
def SQ(*c): return ("SQ", list(c))
def C(*c): return ("C", list(c))
SKIP = ("K",)
def REF(code, line, col): return f"REFUSED {code} {line}:{col}\n"
OPEN = "REFUSED 207 ?:?\n"   # refused by a sentence; no rule fixes the place

def lines_of(node, depth, out):
    ind = "  " * depth; k = node[0]
    if k == "A": out.append(f'{ind}atom "{node[1]}"')
    elif k == "K": out.append(f'{ind}PositionalSkip atom ""')
    elif k == "F":
        out.append(f'{ind}frame head="{node[1]}" body=structure fields={len(node[2])}')
        for c in node[2]: lines_of(c, depth + 1, out)
    else:
        word = {"S": "structure fields=", "SQ": "Square structure fields=", "C": "atom parts="}[k]
        out.append(f'{ind}{word}{len(node[1])}')
        for c in node[1]: lines_of(c, depth + 1, out)

def text(tree):
    if isinstance(tree, str): return tree
    out = []; lines_of(tree, 0, out); return "\n".join(out) + "\n"

def reference():
    data = io.open(REFERENCE, "rb").read()
    ms = list(re.finditer(rb'(?m)^== (\d+) ([^\n]*)\n', data)); recs = {}
    for k, m in enumerate(ms):
        body = data[m.end(): ms[k + 1].start() if k + 1 < len(ms) else len(data)]
        hdr = m.group(2).decode().split(); nb = int(hdr[0])
        recs[int(m.group(1))] = (hdr, body[:nb])
    return recs

def source(recs, n):
    return io.open(recs[n][1].decode(), "rb").read().decode("utf-8", "replace")

def col(src, sign, nth=1):
    """line:column (1-based) of the nth occurrence of sign in src"""
    at = -1
    for _ in range(nth): at = src.index(sign, at + 1)
    line = src.count("\n", 0, at) + 1
    return line, at - (src.rfind("\n", 0, at) + 1) + 1

def record(recs, n, tree):
    hdr, name = recs[n]; t = text(tree).encode("utf-8")
    return f"== {n} {hdr[0]} {len(t)} {' '.join(hdr[2:])}\n".encode() + name + t
OPENCODE = "REFUSED ? ?:?\n"  # refused by a sentence; neither the code nor the place is fixed by an accepted record

def AM(t, *marks):
    """an atom (a string) with the marks kept inside it: each mark is (position, [cells])"""
    return ("AM", t, list(marks))
_lines_of = lines_of
def lines_of(node, depth, out):
    if node[0] == "AM":
        ind = "  " * depth
        out.append(f'{ind}atom "{node[1]}"')
        for pos, cells in node[2]:
            out.append(f'{ind}  MIX at {pos} structure fields={len(cells)}')
            for c in cells: lines_of(c, depth + 2, out)
        return
    ind = "  " * depth; k = node[0]
    if k == "A": out.append(f'{ind}atom "{node[1]}"')
    elif k == "K": out.append(f'{ind}PositionalSkip atom ""')
    elif k == "F":
        out.append(f'{ind}frame head="{node[1]}" body=structure fields={len(node[2])}')
        for c in node[2]: lines_of(c, depth + 1, out)
    else:
        word = {"S": "structure fields=", "SQ": "Square structure fields=", "C": "atom parts="}[k]
        out.append(f'{ind}{word}{len(node[1])}')
        for c in node[1]: lines_of(c, depth + 1, out)
def text(tree):
    if isinstance(tree, str): return tree
    out = []; lines_of(tree, 0, out); return "\n".join(out) + "\n"
def record(recs, n, tree):
    hdr, name = recs[n]; t = text(tree).encode("utf-8")
    return f"== {n} {hdr[0]} {len(t)} {' '.join(hdr[2:])}\n".encode() + name + t
