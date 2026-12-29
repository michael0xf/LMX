# static places in the C of the accesses to the outside, by way (string literals removed; prototypes and definition heads not counted). shares.py lmx.c
import sys, re, collections
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
c = collections.Counter(); chains = 0
for line in s.split("\n"):
    if line.startswith("static ") or line.startswith("/*") or line.startswith("typedef"): continue
    t = re.sub(r'"(\\.|[^"\\])*"', '""', line)
    ups = len(re.findall(r"l_Records_owner_above_to_ref_up_[0-9a-f]+\(", t)); reads = len(re.findall(r"l_Records_owner_index_to_ref_read_[0-9a-f]+\(", t))
    if ups: c["1 climb: up() calls"] += ups; chains += len(re.findall(r"owner_above_to_ref_up_[0-9a-f]+\((?!l_Records_owner_above)", t))
    c["1 climb: index reads (all, a climb or a walk down)"] += reads
    c["2 the graph pointer handed on (lm0_graph as an argument)"] += len(re.findall(r"[(,] ?lm0_graph[,)]", t))
    c["3 hidden formals used (lm_name[0] of an owner's place)"] += len(re.findall(r"\blm_(?!f\b|f_|c\b|c\d|q\d|p\d|h\d|r\d|in_|held|top|out\b|x\d|y|s\d|how|cx|v\d|answer|zero)[a-z][A-Za-z0-9_]*\[0[U]?\]", t))
    c["4 a place held by a local at the head (lm_hN)"] += len(re.findall(r"\blm_h\d+\b", t))
    c["5 an owner's active frame (lm_held / lm_top)"] += len(re.findall(r"\blm_(held|top)\b", t))
    c["6 a piece's context"] += len(re.findall(r"\bcontext\b", t))
print("chains of climbs:", chains)
for k, v in sorted(c.items()): print("%7d  %s" % (v, k))
