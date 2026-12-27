#!/usr/bin/env python3
# undeclared_test.py (mac-haiku, 26 December 2026): tiny programs with one name nobody declares (a name, a path, a type), against a control with a declared name; the walk should refuse them with 11 'not declared' words, the place of the root answers no memory today that differ only in a name looked up at the root of the program. The walk
# gives the root the container 0 (walk.lm2:263); state_places_get returns 0 for container 0 (:7420) and state_places_ensure reports that as
# a memory refusal (:7535). If the lookup of a root name gives 14, the root is the place that the walk reports as no memory.
#   python3 -B root_test.py TOOL
import pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402  (the recipe of the status probes)
PROGS = {
    "U0_control_known_name": "Body:\n    a :int 10\nProbe:\n    return: int\n    run:\n        return: Body\\a\n",
    "U1_undeclared_name": "Probe:\n    return: int\n    run:\n        return: Missing\n",
    "U2_undeclared_path": "Probe:\n    return: int\n    run:\n        return: Missing\\value\n",
    "U3_undeclared_type": "Probe:\n    return: int\n    run:\n        x :Missing 0\n        return: 1\n",
}
def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    rows = ["program\texit\tfirst line of the tool"]
    for name, text in PROGS.items():
        source = text + "Probe\\run()\n"
        (HERE / "undeclared-tests" / f"{name}.lm2").write_text(source, encoding="utf-8")
        with tempfile.TemporaryDirectory(prefix="lmx-root-") as tmp:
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
    (HERE / "undeclared-test.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
