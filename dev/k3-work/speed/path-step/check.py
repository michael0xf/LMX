import sys, re, collections
s = open(sys.argv[1], encoding="utf-8", errors="replace").read(); n = collections.Counter(); p = 0
for line in s.split("\n"):
    if line.startswith("static ") or line.startswith("/*"): continue
    t = re.sub(r'"(\\.|[^"\\])*"', '""', line)
    for m in re.findall(r"\blm_([a-z][A-Za-z0-9_]*?)\[0[U]?\]", t): n[m] += 1
    p += len(re.findall(r"\blm_cx\d+\b|lm_piece", t))
print(n.most_common(25)); print("pieces lines:", p)
