#!/usr/bin/env python3
# minimize_fn14.py (mac-haiku, 26 December 2026): the smallest program that stops the translator of clean a705e6c4e with exit 14 and the
# words of a silent stop, for one library path (opus's hunt). The program is the probe of docs/spec/patterns/LMX_Fn_Receivers/tools/
# kernel_status.py exactly: the closure of the path's group as one text (ks.closure order), then ks.PROBE with the address of the method
# and ks.ENTRY. Cut first by groups, then by lines (ddmin), then one line at a time (1-minimal); the probe stays. The tool is run as
# kernel_status.py runs it (its recipe, an empty examples folder, its exit code).
#   python3 -B minimize_fn14.py 'FxStdJoin\join' TOOL     (CHECK_ONLY=1: only the full closure, then stop)
# Output: min/<name>.lm2 here; build/mac-haiku/hunt14/<name>.log (every candidate, disposable).
import os, pathlib, sys, tempfile
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
LIB = ROOT / "docs/spec/patterns/LMX_Fn_Receivers"
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
LOGS = ROOT / "build/mac-haiku/hunt14"
WORDS = "the translator stopped without a reason and wrote no unit"
sys.path.insert(0, str(LIB / "tools"))
import kernel_status as ks  # noqa: E402  (the script's own declarations, closure, recipe, probe and runner of the tool)

count = 0

def judge(text, tool, log, name):
    global count
    count += 1
    with tempfile.TemporaryDirectory(prefix="lmx-hunt14-") as tmp:
        root = pathlib.Path(tmp)
        (root / "examples").mkdir()
        (root / "product").mkdir()
        recipe = root / "recipe.lm2"
        recipe.write_text(ks.RECIPE, encoding="utf-8")
        program = root / "case.lm2"
        program.write_text(text, encoding="utf-8")
        code, out = ks.run([str(tool), str(recipe), str(root), str(program), str(root / "product")], root, 300)
    first = ks.first_refusal(out)
    ok = code == "14" and WORDS in first
    log.write(f"{'YES' if ok else 'no '} {count:5d} {len(text.splitlines()):5d} lines  {code}: {first[:150]}\n")
    log.flush()
    return ok, code, first

def closure_names(groups, deps, root):
    needed, pending = set(), [root]
    while pending:
        g = pending.pop()
        if g not in needed:
            needed.add(g)
            pending.extend(deps[g] - needed)
    return [g for g in groups if g in needed]

def ddmin(items, test):
    n = 2
    while len(items) >= 2:
        size = -(-len(items) // n)
        chunks = [items[i:i + size] for i in range(0, len(items), size)]
        reduced = False
        for i in range(len(chunks)):
            rest = [x for j, c in enumerate(chunks) if j != i for x in c]
            if rest and test(rest):
                items, n, reduced = rest, max(n - 1, 2), True
                break
        if not reduced:
            if n >= len(items):
                break
            n = min(len(items), 2 * n)
    return items

if __name__ == "__main__":
    path, tool = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
    name = path.replace("\\", "_")
    group = path.split("\\", 1)[0]
    groups, deps = ks.declarations()
    names = closure_names(groups, deps, group)
    units = [groups[g] for g in names]
    probe = ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY
    LOGS.mkdir(parents=True, exist_ok=True)
    (HERE / "min").mkdir(parents=True, exist_ok=True)
    with open(LOGS / f"{name}.log", "w", encoding="utf-8") as log:
        log.write(f"path {path}; groups in the closure: {len(names)}: {', '.join(names)}\n")
        ok, code, first = judge("\n".join(units) + "\n" + probe, tool, log, name)
        if not ok:
            log.write(f"the closure does not stop so: code {code}: {first[:200]}\n")
            print(f"{path}: the closure gives {code}: {first[:120]}")
            sys.exit(3)
        if os.environ.get("CHECK_ONLY") == "1":
            print(f"{path}: closure of {len(names)} groups, {len(units)} units: code {code}: {first[:120]}")
            sys.exit(0)
        units = ddmin(units, lambda us: judge("\n".join(us) + "\n" + probe, tool, log, name)[0])
        lines = ddmin("\n".join(units).splitlines(), lambda ls: judge("\n".join(ls) + "\n" + probe, tool, log, name)[0])
        i = 0
        while i < len(lines):
            cand = lines[:i] + lines[i + 1:]
            if cand and judge("\n".join(cand) + "\n" + probe, tool, log, name)[0]:
                lines = cand
            else:
                i += 1
        text = "\n".join(lines) + "\n" + probe
        ok, code, first = judge(text, tool, log, name)
        (HERE / "min" / f"{name}.lm2").write_text(text, encoding="utf-8")
        log.write(f"minimal: {len(lines)} lines in {len(units)} groups; {count} runs; final {code}: {first[:200]}\n")
    print(f"{path}: minimal {len(lines)} lines, {count} runs, final {code}: {first[:100]}")
