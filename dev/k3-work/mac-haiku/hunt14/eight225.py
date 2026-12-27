#!/usr/bin/env python3
# eight225.py (mac-haiku, 27 December 2026): the eight paths of LMX_Fn_Receivers, each the kernel_status closure of its group with the probe,
# run on one tool. The whole answer of each case is kept in build/mac-haiku/eight-<TAG>/<case>.out. The table has, per case: the exit code,
# whether the answer holds the silent 14 line, whether the C-beside header is printed, the number of reason blocks, and the reason lines of
# the path's own method (the lines before its "in <Group\method>" line). The header lines are not reasons.
#   python3 -B eight225.py TOOL TAG      (writes hunt14/eight-TAG.tsv and prints the table)
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

PATHS = [r"FxProfileRange\range", r"FxSeqConcat\concat", r"FxStdJoin\join", r"FxTextJoin\join",
         r"FxStdCycle\cycle", r"FxTextCycle\cycle", r"FxTextPad\padLeft", r"FxTextPad\padRight"]
SILENT = "the translator stopped without a reason and wrote no unit (a fault of the translator, or no memory)"
HEADERS = {"every method is walked, for:", "the C beside the program was written by another kernel"}


def closure_names(groups, deps, root):
    needed, pending = set(), [root]
    while pending:
        g = pending.pop()
        if g not in needed:
            needed.add(g)
            pending.extend(deps[g] - needed)
    return [g for g in groups if g in needed]


def case_text(groups, deps, path):
    names = closure_names(groups, deps, path.split("\\", 1)[0])
    probe = ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY
    return "\n".join(groups[g] for g in names) + "\n" + probe


def blocks(lines):
    """Pairs (label, reasons): the reasons are the lines before each 'in <label>' line; the headers are left out."""
    found, reasons = [], []
    for line in lines:
        if line.startswith("in "):
            found.append((line[3:], [r for r in reasons if r not in HEADERS]))
            reasons = []
        elif line.startswith("tool:"):
            continue
        else:
            reasons.append(line)
    return found


def run(tool, text, out_file):
    with tempfile.TemporaryDirectory(prefix="lmx-eight-") as tmp:
        root = pathlib.Path(tmp)
        (root / "examples").mkdir()
        (root / "product").mkdir()
        (root / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
        (root / "case.lm2").write_text(text, encoding="utf-8")
        with open(out_file, "w", encoding="utf-8") as f:
            return subprocess.run([str(tool), str(root / "recipe.lm2"), str(root), str(root / "case.lm2"), str(root / "product")],
                                  cwd=root, stdout=f, stderr=subprocess.STDOUT, timeout=900).returncode


def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    tag = sys.argv[2]
    out_dir = ROOT / "build/mac-haiku" / f"eight-{tag}"
    out_dir.mkdir(parents=True, exist_ok=True)
    groups, deps = ks.declarations()
    rows = ["case\texit\tsilent14\tC beside line\tblocks\tthe path's own reasons\toutput"]
    for path in PATHS:
        name = path.replace("\\", "_")
        out_file = out_dir / f"{name}.out"
        code = run(tool, case_text(groups, deps, path), out_file)
        lines = out_file.read_text(encoding="utf-8", errors="replace").splitlines()
        found = blocks(lines)
        own = " || ".join(" | ".join(reasons) for label, reasons in found if label == path) or "-"
        silent = any(line == SILENT for line in lines)
        beside = any(line.startswith("the C beside") for line in lines)
        rows.append("\t".join([name, str(code), "yes" if silent else "no", "yes" if beside else "no",
                               str(len(found)), own, str(out_file)]))
        print(f"{name}: exit {code}; silent14 {'yes' if silent else 'no'}; C-beside {'yes' if beside else 'no'}; "
              f"blocks {len(found)}; own: {own[:150]}", flush=True)
    (HERE / f"eight-{tag}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
