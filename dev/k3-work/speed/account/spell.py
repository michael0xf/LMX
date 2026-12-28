# spell.py DIR BINARY: the byte records held again, by makers
import sys, subprocess, collections, re
W = sys.argv[1]; rows = [l.split("\t") for l in open(W + "/spell.tsv").read().split("\n") if l]
addrs = sorted({a for r in rows for a in r[2:7] if a not in ("(nil)", "0")})
out = subprocess.run(["addr2line", "-f", "-e", sys.argv[2]] + addrs, capture_output=True, text=True).stdout.split("\n")
name = {a: re.sub(r"_[0-9a-f]{16}$", "", out[2 * i])[2:] for i, a in enumerate(addrs)}
def chain(r): return " < ".join([x for x in (name.get(a, "") for a in r[2:7]) if x and not re.match("(Arena_arena_count|Records_arena_description)", x)][:2])
al = collections.Counter(chain(r) for r in rows); ag = collections.Counter(chain(r) for r in rows if r[0] == "1")
print("makers of byte records: all, of them held again"); [print("%7d %7d  %s" % (v, ag[k], k)) for k, v in al.most_common(12)]
