#!/usr/bin/env python3
# timeouts12.py (mac-haiku, 26 December 2026): the twelve library paths whose Tool column says `timeout: 20s elapsed` in KERNEL-STATUS.md
# (opus's list). Each path is translated ALONE on clean a705e6c4e: its closure as one program, then the probe of kernel_status.py (the
# same recipe, the same entry), with 300 s. The list says for each path whether it finished (its exit code and the seconds it took) or
# did not end within 300 s. A list only; nothing is fixed here.
#   python3 -B timeouts12.py TOOL
# Output: timeouts12.tsv here.
import pathlib, sys, tempfile, time
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
LIB = ROOT / "docs/spec/patterns/LMX_Fn_Receivers"
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
sys.path.insert(0, str(LIB / "tools"))
import kernel_status as ks  # noqa: E402

PATHS = [
    r"RxRepeated\repeated", r"RxUtf8Text\utf8Text", r"RxByteText\byteText",
    r"RxRepeatOperands\times", r"RxRepeatOperands\atLeast", r"RxRepeatOperands\atMost",
    r"RxOptionalOperand\optional", r"FxSetProperty\setProperty", r"FxRemoveProperty\removeProperty",
    r"FxAsOperand\asOperand", r"FxTranslate\translate", r"RxArrayView\arrayView",
]

def closure_names(groups, deps, root):
    needed, pending = set(), [root]
    while pending:
        g = pending.pop()
        if g not in needed:
            needed.add(g)
            pending.extend(deps[g] - needed)
    return [g for g in groups if g in needed]

def translate_alone(path, tool, groups, deps):
    group = path.split("\\", 1)[0]
    names = closure_names(groups, deps, group)
    probe = ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY
    text = "\n".join(groups[g] for g in names) + "\n" + probe
    with tempfile.TemporaryDirectory(prefix="lmx-timeout12-") as tmp:
        root = pathlib.Path(tmp)
        (root / "examples").mkdir()
        (root / "product").mkdir()
        recipe = root / "recipe.lm2"
        recipe.write_text(ks.RECIPE, encoding="utf-8")
        program = root / "case.lm2"
        program.write_text(text, encoding="utf-8")
        start = time.monotonic()
        code, out = ks.run([str(tool), str(recipe), str(root), str(program), str(root / "product")], root, 300)
        seconds = round(time.monotonic() - start)
    return len(names), len(text.splitlines()), code, seconds, ks.first_refusal(out)

if __name__ == "__main__":
    tool = pathlib.Path(sys.argv[1]).resolve()
    groups, deps = ks.declarations()
    rows = ["path\tgroups\tlines\tresult\tseconds\tfirst line of the tool"]
    for path in PATHS:
        n_groups, n_lines, code, seconds, first = translate_alone(path, tool, groups, deps)
        if code == "timeout":
            result = "does not end within 300 s"
        else:
            result = f"finished, exit {code}"
        rows.append("\t".join([path, str(n_groups), str(n_lines), result, str(seconds), first[:150]]))
        print(f"{path}: {result} after {seconds} s", flush=True)
    (HERE / "timeouts12.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
