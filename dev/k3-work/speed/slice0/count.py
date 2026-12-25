# Which products need the kernel's graph at their start (THE-START share 3, slice 0). count.py ACCEPTANCE_DIR TOOL_C [out.tsv]
# Read from each product's own C: the program's functions are those whose names the tool's C has not. A function NEEDS the
# graph where it reads the root at an index below the product's kernel_end; a program needs it where its functions reach
# such a function by calls or by taking its address (conservative: any doubt is «whole»).
import glob, os, re, sys, collections
acc, toolc = sys.argv[1], sys.argv[2]
NAME = re.compile(r"\bl_[A-Za-z0-9_]+_[0-9a-f]{16}\b")
DEF = re.compile(r"^static [^\n;=]*?\b(l_[A-Za-z0-9_]+_[0-9a-f]{16})\([^\n]*\)\n\{\n(.*?)^\}\n", re.M | re.S)
ROOT = re.compile(r"l_Records_owner_index(?:_input)?_to_ref_read_[0-9a-f]{16}\(lm0_graph, (\d+)U[),]")
short = lambda n: n[2:-17]
tool = {short(m[1]) for m in DEF.finditer(open(toolc, errors="replace").read())}
ASK = [("translate", r"sys_translate|Tool_arena_recipe|L1Unit|Walk_"), ("fromLmx/toLmx", r"(to|from)Lmx|Writer_|L1Graph_arena_bytes_count_refusal_read"),
       ("interpreter", r"Interpreter_"), ("door", r"Door_"), ("letter by path", r"Exchange_arena_root_path"), ("thread made", r"Thread_arena_maker|Thread_arena_graph_limit_create|sys_thread")]
rows = []
for f in sorted(glob.glob(os.path.join(acc, "*", "product", "lmx.c"))):
    case = f.split(os.sep)[-3]
    s = open(f, errors="replace").read()
    n = [int(x) for x in re.findall(r"\(arena->kernel_end\) = (\d+)U;", s) if int(x)]
    if not n:
        rows.append((case, "no kernel_end", "", 0, 0)); continue
    end = n[-1]
    body = {m[1]: m[2] for m in DEF.finditer(s)}
    mine = [x for x in body if short(x) not in tool]
    reads = {x for x, b in body.items() if any(int(k) < end for k in ROOT.findall(b))}
    calls = {x: [c for c in set(NAME.findall(b)) if c in body and c != x] for x, b in body.items()}
    seen, todo = set(mine), list(mine)
    while todo:
        for c in calls[todo.pop()]:
            if c not in seen:
                seen.add(c); todo.append(c)
    own = sum(1 for x in mine if x in reads)
    reached = sum(1 for x in seen if x in reads and x not in mine)
    asks = [w for w, r in ASK if any(re.search(r, c) for x in mine for c in calls[x])]
    rows.append((case, "whole" if own or reached or asks else "own", ",".join(asks), own, reached))
if len(sys.argv) > 3:
    open(sys.argv[3], "w").write("case\tstart\tasks\tprogram functions that read the kernel\treached kernel functions that read it\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows))
c = collections.Counter(r[1] for r in rows)
print("products", len(rows), dict(c))
print("program reads a kernel place itself (b,c):", sum(1 for r in rows if r[3]))
print("reaches a kernel function that reads it:", sum(1 for r in rows if r[4]))
for w, _ in ASK:
    print("calls", w, ":", sum(1 for r in rows if w in r[2].split(",")))
