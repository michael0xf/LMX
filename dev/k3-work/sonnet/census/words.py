import collections, re, runpy, contextlib, io, sys
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(sys.argv[1])
words = collections.defaultdict(collections.Counter)
typed = g["typed"]
def spy(t):
    r = typed(t)
    if r: words[r][t] += 1
    return r
g["needs"].__globals__["typed"] = spy
import glob, os
for name, path, written, need in g["methods"]:
    l1 = open("/tmp/k3-sonnet-census-l1/%s.l1" % name, encoding="utf-8", errors="replace").read()
    top = g["tree"](l1.split("\n")); parts = path.split("\\"); node = top
    for part in parts[:-1]: node = g["child"](node, part)
    before = {k: v.copy() for k, v in words.items()}
    g["needs"](node, g["child"](node, parts[-1]), set())
for k in ("integer widths", "other TYPE", "reals"):
    print(k, words[k].most_common(10))
