#!/usr/bin/env python3
# merge_sonnet_sljit.py (haiku, 23 December 2026, for sonnet's request): Sonnet's sljit_int.lm2 of main 2ea5eb36a (its base checks, its 2a emitter)
# with haiku's seven slice-1 cases (chain, negated, nested, one, four, maximum, deep31) and three refusal checks (five formals, literal 2147483648,
# depth 33). Each refusal must be a compile that answers 0 with fault 15; a miss returns 101, 102 or 103 (the group itself missing: 104, 105, 106).
# Usage: merge_sonnet_sljit.py <sonnet's file (a copy)> <haiku's full test> <haiku's wait probe> <output>
import io
import sys

S = io.open(sys.argv[1], encoding="utf-8", newline="").read().split("\n")
M = io.open(sys.argv[2], encoding="utf-8", newline="").read().split("\n")
W = io.open(sys.argv[3], encoding="utf-8", newline="").read().split("\n")

def strip_blank_end(lines):
    while lines and lines[-1].strip() == "":
        lines.pop()
    return lines

# 1. the probe groups: Sonnet's up to g_local, then my seven groups (with their separators), then the three refusal groups of the wait probe
body = S.index("SljitInt:")
i = body
while S[i - 1].strip() == "":
    i -= 1
head = S[:i]
m_probe_end = M.index("SljitInt:")
m_sep = M.index("    g_chain:") - 1
assert M[m_sep] == "    ---", "separator before g_chain"
m_groups = strip_blank_end(M[m_sep:m_probe_end])
w_start = W.index("    g_five:")
w_groups = strip_blank_end(W[w_start:W.index("SljitWait:")])
assert w_groups[0] == "    g_five:" and w_groups[-1].strip() != ""
head = head + m_groups + ["    ---"] + w_groups

# 2. the declarations of the shapes of my cases (Shape1, Shape3, Shape4 with their names) after Sonnet's Shape
decl_at = S.index("    S :: @Shape") + 1
m_decl_start = M.index("    Shape1:")
m_decl_end = M.index("    S4 :: @Shape4") + 1
assert not any(l.startswith("    Shape1:") or l.startswith("    S1 ::") for l in S), "shape name clash"

# 3. the run blocks: my seven cases (from group_chain to the run's final return), Sonnet's run up to its final return, then the refusals
run_final_s = S.index("end: SljitInt")
k = run_final_s - 1
while not S[k].startswith("        return: "):
    k -= 1
m_new_start = M.index("        group_chain :@KernelLmx SljitInt\\node_word\\named(probe \"g_chain\")")
m_run_end = M.index("end: SljitInt") - 1
while not M[m_run_end].startswith("        return: "):
    m_run_end -= 1
new_blocks = M[m_new_start:m_run_end]

refusal = []
for name, code_group, code_fault in (("five", 104, 101), ("big", 105, 102), ("deep33", 106, 103)):
    refusal += [
        "        group_%s :@KernelLmx SljitInt\\node_word\\named(probe \"g_%s\")" % (name, name),
        "        if: group_%s = 0" % name,
        "            return: %d" % code_group,
        "        fault := 0",
        "        code_%s :@ SljitEmit\\method\\compile(group_%s, SljitInt\\node_word\\named(group_%s \"%s\"), @fault)" % (name, name, name, name),
        "        if: code_%s != 0 || fault != 15" % name,
        "            return: %d" % code_fault,
    ]

out = head + [""]
out += S[body:decl_at]
out += M[m_decl_start:m_decl_end]
out += S[decl_at:k]
out += new_blocks
out += refusal
out += S[k:]
io.open(sys.argv[4], "w", encoding="utf-8", newline="").write("\n".join(out))
print("probe groups:", sum(1 for l in out if l.startswith("    g_")))
print("new case blocks:", len(new_blocks), "lines; refusal lines:", len(refusal))
print("written", sys.argv[4], "lines", len(out))
