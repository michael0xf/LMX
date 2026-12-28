# report.py DIR BINARY: what stays, by askers
import sys, subprocess, collections, re
W = sys.argv[1]; lines = [l.split("\t") for l in open(W + "/acc.tsv").read().split("\n") if l]
ch = [int(x) for x in lines[0][1:]]; rows = lines[1:]
addrs = sorted({a for r in rows for a in r[5:11] if a != "(nil)"})
out = subprocess.run(["addr2line", "-f", "-e", sys.argv[2]] + addrs, capture_output=True, text=True).stdout.split("\n")
name = {a: re.sub(r"_[0-9a-f]{16}$", "", out[2 * i])[2:] for i, a in enumerate(addrs)}; name["(nil)"] = ""
tot = collections.defaultdict(lambda: [0, 0, 0, 0])
for r in rows:
    if r[4] != "0": continue
    chain = [name[a] for a in r[5:11]]
    chain = [x for x in chain if x and not re.match(r"(Arena_arena_count|Records_arena_description_bytes|Records_arena_description_source)", x)]
    k = " < ".join(chain[:3]); v = tot[k]
    for i in range(4): v[i] += int(r[i])
n, b, pad, own = [sum(v[i] for v in tot.values()) for i in range(4)]
print("live: %d allocations, requested %.1f MB, padding %.1f MB, owner entries %d = %.1f MB; chunks %d: capacity %.1f MB, used %.1f, free %.1f MB" % (n, b / 1e6, pad / 1e6, own, own * 24 / 1e6, ch[0], ch[1] / 1e6, ch[2] / 1e6, (ch[1] - ch[2] - ch[3] * 24) / 1e6))
print("askers\tcount\tbytes\tpadding\towned")
rest = [0, 0, 0, 0]
for i, (k, v) in enumerate(sorted(tot.items(), key=lambda kv: -(kv[1][1] + kv[1][2] + kv[1][3] * 24))):
    if i < 45: print("%s\t%d\t%d\t%d\t%d" % (k, v[0], v[1], v[2], v[3]))
    else:
        for j in range(4): rest[j] += v[j]
print("rest of the askers\t%d\t%d\t%d\t%d" % tuple(rest))

# the table of kinds, the guard: count, MB, and what the book asks for one
kinds = [("name rows", r"arena_association_row"), ("name tables", r"Names_arena_slots_to_ref_name_index|Names_arena_name_index_widen"), ("absent fillers", r"description_fresh < Graph_arena_parent_count_create"),
         ("Structures (header, storage)", r"parent_count_c[a-z_]* < Graph_arena_parent_count_create"), ("root rows of the Builder", r"Builder_arena_root_from_graph"), ("kernel tables", r"Tables_arena|NativeRows_arena")]
got = {k: [0, 0] for k, _ in kinds}; got["values, texts, type records, rest"] = [0, 0]
for k, v in tot.items():
    for name_, rx in kinds:
        if re.search(rx, k): break
    else: name_ = "values, texts, type records, rest"
    got[name_][0] += v[0]; got[name_][1] += v[1] + v[2] + v[3] * 24
print("== kinds"); [print("%-36s %9d %7.1f MB" % (k, v[0], v[1] / 1e6)) for k, v in got.items()]
print("%-36s %9d %7.1f MB" % ("all live", sum(v[0] for v in got.values()), sum(v[1] for v in got.values()) / 1e6))
