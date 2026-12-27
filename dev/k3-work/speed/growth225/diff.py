import sys, collections
def read(p):
    c = collections.Counter()
    for l in open(p):
        n, v = l.split(); c[n] += int(v)
    return c
a, b = read(sys.argv[1]), read(sys.argv[2])
rows = sorted(((b[n] - a[n], a[n], b[n], n) for n in set(a) | set(b)), reverse=True)
for d, x, y, n in rows[:14]: print("+%.1f M  %.1f -> %.1f  %s" % (d / 1e6, x / 1e6, y / 1e6, n[:70]))
print("new in 225, over 1 M:", ", ".join("%s %.1f M" % (n[:50], y / 1e6) for d, x, y, n in rows if x == 0 and y > 1e6)[:900])
