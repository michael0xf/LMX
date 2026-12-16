"""syncheck.py WT BASE FILE...: the verdict of the JavaScript syntax check of lmx-dev/js-parser (check.mjs) for each FILE, as it is at BASE (git show) and in the tree of WT; prints
`FILE base (status, errors, unsupported) now (status, errors, unsupported) SAME|CHANGED`. A change that only adds sources of a kind the check already reads leaves the verdict SAME; a
CHANGED verdict is a syntax the check did not read before, or stopped reading. Needs `node` and lmx-dev/js-parser/check.mjs in WT."""
import json, subprocess, sys, pathlib
wt = pathlib.Path(sys.argv[1]); base = sys.argv[2]; files = sys.argv[3:]
def run(root, rel):
    p = root / rel
    text = p.read_text(encoding="utf-8")
    req = json.dumps({"sources": [{"text": text, "source": rel}]})
    out = subprocess.run(["node", str(wt / "lmx-dev/js-parser/check.mjs")], input=req, capture_output=True, text=True, encoding="utf-8")
    r = json.loads(out.stdout)["results"][0]
    return r["status"], len(r.get("errors", [])), len(r.get("unsupported", []))
# base tree: a git worktree of the base commit is not available; compare against git show
import tempfile, os
for rel in files:
    new = run(wt, rel)
    t = subprocess.run(["git", "-C", str(wt), "show", "%s:%s" % (base, rel)], capture_output=True, text=True, encoding="utf-8").stdout
    req = json.dumps({"sources": [{"text": t, "source": rel}]})
    out = subprocess.run(["node", str(wt / "lmx-dev/js-parser/check.mjs")], input=req, capture_output=True, text=True, encoding="utf-8")
    r = json.loads(out.stdout)["results"][0]
    old = (r["status"], len(r.get("errors", [])), len(r.get("unsupported", [])))
    print("%-48s base %s  now %s  %s" % (rel, old, new, "SAME" if old == new else "DIFFERENT"))
