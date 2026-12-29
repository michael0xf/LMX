# unreached_map.py (helper, 29 December 2026; sonnet's question): one line per unreached record of a judge run with the listing patch. Input: the walk binary (for nm),
# the judge's output (the start file and/or the translation run). Blocks are the reports, each ends with its GAPS used= line; the GAP_RECORD lines before it belong to it.
# For each record: kind, length, the parent's and cell0's reachability, its name (if the names table has it), and the allocation site: the function names of the
# return addresses (the deltas are from lm_report, so they are added to lm_report's address in the nm table).
import bisect
import re
import subprocess
import sys

walk, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
syms = []
for line in subprocess.run(["nm", "-n", walk], capture_output=True, text=True).stdout.splitlines():
    p = line.split()
    if len(p) == 3 and p[1] in "tT":
        syms.append((int(p[0], 16), p[2]))
syms.sort()
addrs = [a for a, _ in syms]
lm_report = [a for a, n in syms if n == "lm_report"][0]


def name_of(a):
    i = bisect.bisect_right(addrs, a) - 1
    return syms[i][1] if i >= 0 else "?"


rows = []
block = 0
pending = []
for raw in open(src, encoding="utf-8", errors="replace"):
    line = raw.rstrip("\n")
    if line.startswith("GAP_RECORD"):
        pending.append(line)
    elif line.startswith("GAPS used="):
        block += 1
        for k, rec in enumerate(pending, 1):
            m_len = re.search(r"len=(\d+)", rec)
            m_name = re.search(r"name:(.*?)(?= ALLOC| structure| value| characters|$)", rec)
            m_alloc = re.search(r"ALLOC n=(\d+)((?: -?\d+)*)", rec)
            m_struct = re.search(r"structure length=(\d+) parent_reached=(-?\d+)(?: cell0_reached=(-?\d+))?", rec)
            m_value = re.search(r"value bytes=(\d+)", rec)
            kind = "structure" if m_struct else ("value" if m_value else "other")
            frames = []
            if m_alloc:
                for d in m_alloc.group(2).split():
                    frames.append(name_of(lm_report + int(d)))
            rows.append([block, k, int(m_len.group(1)) if m_len else -1, kind,
                         int(m_struct.group(1)) if m_struct else "", int(m_struct.group(2)) if m_struct else "",
                         (m_struct.group(3) if m_struct and m_struct.group(3) is not None else ""),
                         (m_name.group(1).strip() if m_name else ""), (m_alloc.group(1) if m_alloc else ""),
                         " <- ".join(frames[:4])])
        pending = []
with open(out, "w", encoding="utf-8") as f:
    f.write("block\tk\tbytes_len\tkind\tcells\tparent_reached\tcell0_reached\tname\talloc_n\talloc_frames\n")
    for r in rows:
        f.write("\t".join(str(x) for x in r) + "\n")
print("blocks %d, records %d" % (block, len(rows)))
for b in range(1, block + 1):
    part = [r for r in rows if r[0] == b]
    kinds = {}
    for r in part:
        kinds[r[3]] = kinds.get(r[3], 0) + 1
    sites = {}
    for r in part:
        sites[r[9].split(" <- ")[0] if r[9] else "-"] = sites.get(r[9].split(" <- ")[0] if r[9] else "-", 0) + 1
    print("block %d: %d records, kinds %s, parent_reached %s, cell0_reached %s" % (
        b, len(part), kinds, {x: sum(1 for r in part if str(r[5]) == x) for x in ("0", "1")},
        {x: sum(1 for r in part if str(r[6]) == x) for x in ("0", "1")}))
    print("   allocation (first frame): %s" % sorted(sites.items(), key=lambda t: -t[1])[:6])
