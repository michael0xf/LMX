#!/usr/bin/env python3
# debug8.py (mac-haiku, 26 December 2026): the eight library paths of the code-14 rows, each translated ONCE by the instrumented tool
# (instrument_walk.py: walk.lm2 prints `SITE <line> <procedure>` before every origin of a silent way-out). The last SITE line before the
# tool's own final words names the origin where the walk gave up; the SITE lines before it are the walk's ordinary way. No probe is minimized.
#   python3 -B debug8.py TOOL [TAG]   (outputs build/mac-haiku/debug8-TAG, table hunt14/debug8-TAG.tsv)
import pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
LIB = ROOT / "docs/spec/patterns/LMX_Fn_Receivers"
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
TAG = sys.argv[2] if len(sys.argv) > 2 else "a"
OUT = ROOT / f"build/mac-haiku/debug8-{TAG}"
sys.path.insert(0, str(LIB / "tools"))
import kernel_status as ks  # noqa: E402  (the script's declarations, closure, recipe, probe and entry)

PATHS = [r"FxProfileRange\range", r"FxSeqConcat\concat", r"FxStdJoin\join", r"FxTextJoin\join",
         r"FxStdCycle\cycle", r"FxTextCycle\cycle", r"FxTextPad\padLeft", r"FxTextPad\padRight"]

def closure_names(groups, deps, root):
    needed, pending = set(), [root]
    while pending:
        g = pending.pop()
        if g not in needed:
            needed.add(g)
            pending.extend(deps[g] - needed)
    return [g for g in groups if g in needed]

def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    groups, deps = ks.declarations()
    rows = ["path\tSITE lines\tlast SITE line\tthe three last SITE lines\tthe tool's words after them\texit"]
    for path in PATHS:
        group = path.split("\\", 1)[0]
        names = closure_names(groups, deps, group)
        probe = ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY
        text = "\n".join(groups[g] for g in names) + "\n" + probe
        name = path.replace("\\", "_")
        with tempfile.TemporaryDirectory(prefix="lmx-debug8-") as tmp:
            root = pathlib.Path(tmp)
            (root / "examples").mkdir()
            (root / "product").mkdir()
            recipe = root / "recipe.lm2"
            recipe.write_text(ks.RECIPE, encoding="utf-8")
            program = root / "case.lm2"
            program.write_text(text, encoding="utf-8")
            with open(OUT / f"{name}.out", "w", encoding="utf-8") as f:
                code = subprocess.run([str(tool), str(recipe), str(root), str(program), str(root / "product")],
                                      cwd=root, stdout=f, stderr=subprocess.STDOUT, timeout=900).returncode
        lines = (OUT / f"{name}.out").read_text(encoding="utf-8", errors="replace").splitlines()
        sites = [x for x in lines if x.startswith("SITE ")]
        rest = [x for x in lines if not x.startswith("SITE ") and x.strip()]
        rows.append("\t".join([path, str(len(sites)), sites[-1] if sites else "(none)", " | ".join(sites[-3:]),
                               (" / ".join(rest[-2:]))[:220], str(code)]))
        print(f"{path}: {len(sites)} SITE lines; last: {sites[-1] if sites else '(none)'}; exit {code}", flush=True)
    (HERE / f"debug8-{TAG}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
