#!/usr/bin/env python3
# member_test.py (mac-haiku, 26 December 2026): the shape of the minimal FxProfileRange program in small. The walk looks up the member
# `arrayType` through a pointer whose group (FxRangeProfile) is empty, while `arrayType` is declared in a sibling group. The probe form is that of
# kernel_status.py (the method taken by address). M0 is the control (the member is in the pointer's group); M1 has no member anywhere; M2 has the
# member only in a sibling group. The judge is the tool's exit code and first words.
#   python3 -B member_test.py TOOL
import pathlib, sys, tempfile
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

def probe(path):
    return ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY

PROGS = {
    "M0_control_member_in_group": "Empty:\n    missing :int 1\nHolder:\n    return: int\n    p :@Empty\n    m:\n        return: (cast: (int) p\\missing)\n",
    "M1_member_nowhere": "Empty:\nHolder:\n    return: int\n    p :@Empty\n    m:\n        return: (cast: (int) p\\missing)\n",
    "M2_member_in_sibling_group": "Other:\n    arrayType :int 1\nEmpty:\nHolder:\n    return: int\n    p :@Empty\n    m:\n        return: (cast: (int) p\\arrayType)\n",
}

def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    rows = ["program\texit\tfirst line of the tool"]
    (HERE / "member-tests").mkdir(exist_ok=True)
    for name, group in PROGS.items():
        source = group + probe("Holder\\m")
        (HERE / "member-tests" / f"{name}.lm2").write_text(source, encoding="utf-8")
        with tempfile.TemporaryDirectory(prefix="lmx-member-") as tmp:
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
    (HERE / "member-test.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
