#!/usr/bin/env python3
# show_output.py (mac-haiku, 27 December 2026): the whole answer of a tool for one case (shortest, or one of the eight paths), not the first line
# only: the words of a patched tool are several lines. Writes build/mac-haiku/show/<name>.out and prints its first lines.
#   python3 -B show_output.py TOOL NAME
import pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

def closure_names(groups, deps, root):
    needed, pending = set(), [root]
    while pending:
        g = pending.pop()
        if g not in needed:
            needed.add(g)
            pending.extend(deps[g] - needed)
    return [g for g in groups if g in needed]

def case_text(name):
    if name == "shortest":
        return (HERE / "min/FxProfileRange_range.lm2").read_text(encoding="utf-8")
    path = name.replace("_", "\\", 1)
    groups, deps = ks.declarations()
    names = closure_names(groups, deps, path.split("\\", 1)[0])
    probe = ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY
    return "\n".join(groups[g] for g in names) + "\n" + probe

def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    name = sys.argv[2]
    out_dir = ROOT / "build/mac-haiku/show"
    out_dir.mkdir(parents=True, exist_ok=True)
    text = case_text(name)
    with tempfile.TemporaryDirectory(prefix="lmx-show-") as tmp:
        root = pathlib.Path(tmp)
        (root / "examples").mkdir()
        (root / "product").mkdir()
        (root / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
        (root / "case.lm2").write_text(text, encoding="utf-8")
        with open(out_dir / f"{name}.out", "w", encoding="utf-8") as f:
            code = subprocess.run([str(tool), str(root / "recipe.lm2"), str(root), str(root / "case.lm2"), str(root / "product")],
                                  cwd=root, stdout=f, stderr=subprocess.STDOUT, timeout=900).returncode
    lines = (out_dir / f"{name}.out").read_text(encoding="utf-8", errors="replace").splitlines()
    print(f"exit {code}; {len(lines)} lines")
    for x in lines[:40]:
        print("  " + x[:200])

if __name__ == "__main__":
    main()
