#!/usr/bin/env python3
# fix_check.py (mac-haiku, 27 December 2026): the checks of a patched tool: the shortest program, the argument-path shapes S0-S2, and the eight
# library paths (their closure and probe, as kernel_status makes them). Each is translated once; the table says the code and the first words.
#   python3 -B fix_check.py TOOL TAG      (writes hunt14/fix-check-TAG.tsv)
import pathlib, sys
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402
import minimize_fn14 as m  # noqa: E402
import argument_path_test as ap  # noqa: E402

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
    tag = sys.argv[2] if len(sys.argv) > 2 else "x"
    rows = ["check\texit\tfirst line of the tool"]
    cases = {"shortest": (HERE / "min/FxProfileRange_range.lm2").read_text(encoding="utf-8")}
    for name, group in ap.PROGS.items():
        cases["arg_" + name] = group + ap.probe("Holder\\m")
    groups, deps = ks.declarations()
    for path in PATHS:
        names = closure_names(groups, deps, path.split("\\", 1)[0])
        probe = ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY
        cases[path.replace("\\", "_")] = "\n".join(groups[g] for g in names) + "\n" + probe
    with open(ROOT / "build/mac-haiku/hunt14" / f"fix-check-{tag}.log", "w", encoding="utf-8") as log:
        for name, text in cases.items():
            ok, code, first = m.judge(text, tool, log, name)
            rows.append("\t".join([name, code, first[:150]]))
            print(f"{name}: exit {code}: {first[:105]}", flush=True)
    (HERE / f"fix-check-{tag}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
