#!/usr/bin/env python3
# fix_probe_source.py (haiku, 23 December 2026): the merged sljit test (sljit_int_merged_450.lm2) takes its probe groups from the string literal
# `source :@char "..."` of its run method, not from the Probe module of its text. This copies my seven groups and the three refusal groups into that
# string, with their call lines (Probe\g_x\x(...)), after the groups and the calls of Sonnet's tree. Output: sljit_int_merged_450b.lm2.
# Usage: fix_probe_source.py <merged in> <haiku's full test> <haiku's wait probe> <out>
import io
import sys

MERGED, FULL, WAIT, OUT = sys.argv[1:5]

def read(path):
    return io.open(path, encoding="utf-8", newline="").read().split("\n")

def find_source(lines):
    for i, l in enumerate(lines):
        if "source :@char" in l:
            return i
    raise SystemExit("no source line")

def unescape(body):
    out, i = [], 0
    while i < len(body):
        c = body[i]
        if c == "\\" and i + 1 < len(body):
            n = body[i + 1]
            out.append({"n": "\n", "\\": "\\", '"': '"'}.get(n, "\\" + n))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)

def escape(text):
    return text.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"')

def literal_of(line):
    return unescape(line[line.index('"') + 1: line.rindex('"')])

G = read(MERGED)
src_i = find_source(G)
tree_probe = literal_of(G[src_i]).split("\n")
first_call = next(i for i, l in enumerate(tree_probe) if l.startswith("Probe\\"))
tree_groups = tree_probe[:first_call]
while tree_groups and tree_groups[-1].strip() == "":
    tree_groups.pop()
tree_calls = [l for l in tree_probe[first_call:] if l.strip() != ""]

M = read(FULL)
src_m = find_source(M)
mine_probe = literal_of(M[src_m]).split("\n")
m_first_call = next(i for i, l in enumerate(mine_probe) if l.startswith("Probe\\"))
mine_groups = mine_probe[:m_first_call]
m_chain = next(i for i, l in enumerate(mine_groups) if l == "    g_chain:")
mine_new_groups = mine_groups[m_chain - 1:]          # the separator before g_chain, then my seven groups
while mine_new_groups and mine_new_groups[-1].strip() == "":
    mine_new_groups.pop()
mine_calls = [l for l in mine_probe[m_first_call:] if l.startswith("Probe\\g_chain") or l.startswith("Probe\\g_negated")
              or l.startswith("Probe\\g_nested") or l.startswith("Probe\\g_one") or l.startswith("Probe\\g_four")
              or l.startswith("Probe\\g_maximum") or l.startswith("Probe\\g_deep31")]
assert len(mine_calls) == 7, mine_calls

W = read(WAIT)
w_start = W.index("    g_five:")
w_groups = list(W[w_start:W.index("SljitWait:")])
while w_groups and w_groups[-1].strip() == "":
    w_groups.pop()
refusal_calls = ["Probe\\g_five\\five(1, 2, 3, 4, 5)", "Probe\\g_big\\big(1, 2)", "Probe\\g_deep33\\deep33(1, 2)"]

new_probe = tree_groups + mine_new_groups + ["    ---"] + w_groups + tree_calls + mine_calls + refusal_calls
new_text = "\n".join(new_probe) + "\n"

line = G[src_i]
prefix = line[: line.index('"') + 1]
suffix = line[line.rindex('"'):]
G[src_i] = prefix + escape(new_text) + suffix
io.open(OUT, "w", encoding="utf-8", newline="").write("\n".join(G))
print("groups:", sum(1 for l in new_probe if l.startswith("    g_") and l.endswith(":")),
      "calls:", len(tree_calls) + len(mine_calls) + len(refusal_calls), "written", OUT)
