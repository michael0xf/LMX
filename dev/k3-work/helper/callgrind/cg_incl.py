# cg_incl.py CGOUT PREFIX... (helper, 2 January 2027; for fifth's point (b)): reads a callgrind output file and prints, for each function whose name starts
# with one of the PREFIX arguments: the number of calls into it (sum of the calls= lines whose callee it is) and its inclusive Ir (sum of the cost lines that
# follow those calls=, which is the cost of each call including its callees), with the share of the run's total Ir. The total is the "summary:" line.
# Names are read from fn= and cfn= lines, including the compressed form "(id)" that appears after the first mention.
import re
import sys

path = sys.argv[1]
prefixes = sys.argv[2:]
names = {}
total = None
calls = {}
incl = {}
cur_callee = None
expect_cost = False


def resolve(token):
    m = re.match(r"\((\d+)\)\s*(.*)$", token)
    if not m:
        return token
    key, rest = m.group(1), m.group(2).strip()
    if rest:
        names[key] = rest
    return names.get(key, token)


for raw in open(path, encoding="utf-8", errors="replace"):
    line = raw.rstrip("\n")
    if line.startswith("summary:"):
        total = int(line.split(":", 1)[1].strip().split()[0])
    elif line.startswith("cfn="):
        cur_callee = resolve(line[4:])
    elif line.startswith("calls="):
        n = int(line[6:].split()[0])
        if cur_callee is not None:
            calls[cur_callee] = calls.get(cur_callee, 0) + n
        expect_cost = True
    elif expect_cost and line and (line[0].isdigit() or line[0] in "+-*"):
        parts = line.split()
        if len(parts) >= 2 and cur_callee is not None:
            incl[cur_callee] = incl.get(cur_callee, 0) + int(parts[1])
        expect_cost = False
    elif line.startswith("fn=") or line.startswith("fl=") or line.startswith("fi=") or line.startswith("fe="):
        expect_cost = False

print("total_Ir=%s" % total)
for name in sorted(set(calls) | set(incl)):
    if any(name.startswith(p) for p in prefixes):
        share = (100.0 * incl.get(name, 0) / total) if total else 0.0
        print("calls=%d incl_Ir=%d share=%.2f%% %s" % (calls.get(name, 0), incl.get(name, 0), share, name))
