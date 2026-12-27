#!/usr/bin/env python3
# probe_names_test.py (mac-haiku, 26 December 2026): the probe form of kernel_status.py (the method taken by address, `method :@ @(PATH)`) around
# small groups: a control; an undeclared name in the throws list of the method; an undeclared name in its body; two names in the throws list.
# The judge is the tool's exit code and its first words, as in root_test.py. Shows where the 14 comes from in the minimal FxProfileRange program.
#   python3 -B probe_names_test.py TOOL
import pathlib, sys, tempfile
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

def probe(path):
    return ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY

GROUPS = {
    "V0_control_plain": "Holder:\n    make:\n        return: 1\n",
    "V1_throws_undeclared": "Holder:\n    make:\n        throws: Missing\n        return: 1\n",
    "V2_body_undeclared": "Holder:\n    make:\n        return: Missing\n",
    "V3_throws_two_undeclared": "Holder:\n    make:\n        throws: Missing Other\n        return: 1\n",
}

def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    rows = ["program\texit\tfirst line of the tool"]
    (HERE / "probe-names-tests").mkdir(exist_ok=True)
    for name, group in GROUPS.items():
        source = group + probe("Holder\\make")
        (HERE / "probe-names-tests" / f"{name}.lm2").write_text(source, encoding="utf-8")
        with tempfile.TemporaryDirectory(prefix="lmx-probe-names-") as tmp:
            root = pathlib.Path(tmp)
            (root / "examples").mkdir()
            (root / "product").mkdir()
            recipe = root / "recipe.lm2"
            recipe.write_text(ks.RECIPE, encoding="utf-8")
            program = root / "case.lm2"
            program.write_text(source, encoding="utf-8")
            code, out = ks.run([str(tool), str(recipe), str(root), str(program), str(root / "product")], root, 300)
        first = ks.first_refusal(out)
        rows.append("\t".join([name, code, first[:150]]))
        print(f"{name}: exit {code}: {first[:110]}", flush=True)
    (HERE / "probe-names-test.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
