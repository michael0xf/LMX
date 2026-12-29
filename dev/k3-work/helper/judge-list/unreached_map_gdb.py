# unreached_map_gdb.py (helper, 29 December 2026; sonnet's question, on TinyCC -g): as unreached_map.py, but the names come from gdb: the TinyCC binary has no
# nm table. `info address lm_report` gives its link address; the allocation's return address is that address plus the printed delta; `info symbol` names it.
import re
import subprocess
import sys

walk, src, out = sys.argv[1], sys.argv[2], sys.argv[3]


def gdb_out(commands):
    args = ["gdb", "-batch"]
    for c in commands:
        args += ["-ex", c]
    return subprocess.run(args + [walk], capture_output=True, text=True).stdout


m = re.search(r"0x([0-9a-fA-F]+)", gdb_out(["info address lm_report"]))
if not m:
    sys.exit("no lm_report in the binary (build with -g)")
lm_report_link = int(m.group(1), 16)
cache = {}


def name_of(delta):
    addr = lm_report_link + delta
    if addr not in cache:
        s = gdb_out(["info symbol 0x%x" % addr]).strip()
        mm = re.match(r"(\S+)(?: \+ \d+)? in section", s)
        cache[addr] = mm.group(1) if mm else (s[:60] or "?")
    return cache[addr]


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
            frames = [name_of(int(d)) for d in (m_alloc.group(2).split() if m_alloc else [])]
            rows.append([block, k, int(m_len.group(1)) if m_len else -1, kind,
                         int(m_struct.group(1)) if m_struct else "", int(m_struct.group(2)) if m_struct else "",
                         (m_struct.group(3) if m_struct and m_struct.group(3) is not None else ""),
                         (m_name.group(1).strip() if m_name else ""), (m_alloc.group(1) if m_alloc else ""),
                         " <- ".join(frames[:5])])
        pending = []
with open(out, "w", encoding="utf-8") as f:
    f.write("block\tk\tbytes_len\tkind\tcells\tparent_reached\tcell0_reached\tname\talloc_n\talloc_frames\n")
    for r in rows:
        f.write("\t".join(str(x) for x in r) + "\n")
print("blocks %d, records %d" % (block, len(rows)))
for b in range(1, block + 1):
    part = [r for r in rows if r[0] == b]
    sites = {}
    for r in part:
        key = r[9].split(" <- ")[1] if r[9] and " <- " in r[9] else (r[9] or "-")
        sites[key] = sites.get(key, 0) + 1
    print("block %d: %d records; allocation callers (second frame): %s" % (b, len(part), sorted(sites.items(), key=lambda t: -t[1])[:6]))
