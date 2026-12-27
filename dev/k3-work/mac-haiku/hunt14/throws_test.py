#!/usr/bin/env python3
# throws_test.py (mac-haiku, 26 December 2026): the throws lists of the minimal program (make: `throws: FxKernelFailure FxTypeToken SequenceSize`;
# range: `throws: copy(@(FxThrows\traversal)) FxPredicate SequenceElement SequenceStep`) were cut at each change that moved the 14 (variants E and
# F). Here the same shapes in valid probes: every group declares `return: int` (the earlier V tests lacked it and gave 11 for that reason).
# A control without throws; undeclared names in throws; declared names in throws; a path into an undeclared group. The probe is kernel_status's form.
#   python3 -B throws_test.py TOOL
import pathlib, sys
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
TOOL = pathlib.Path(sys.argv[1]).resolve()
LOGS = ROOT / "build/mac-haiku/hunt14"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402
import minimize_fn14 as m  # noqa: E402

def probe(path):
    return ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY

PROGS = {
    "X0_control_no_throws": "Holder:\n    return: int\n    m:\n        return: 1\n",
    "X1_throws_undeclared": "Holder:\n    return: int\n    m:\n        throws: Missing\n        return: 1\n",
    "X2_throws_two_like_make": "Holder:\n    return: int\n    m:\n        throws: FxKernelFailure FxTypeToken\n        return: 1\n",
    "X3_throws_declared_group": "Other:\n    x :int 1\nHolder:\n    return: int\n    m:\n        throws: Other\n        return: 1\n",
    "X4_throws_copy_of_undeclared_path": "Holder:\n    return: int\n    m:\n        throws: copy(@(Missing\\traversal))\n        return: 1\n",
}

def main():
    LOGS.mkdir(parents=True, exist_ok=True)
    rows = ["program\texit\tfirst line of the tool"]
    (HERE / "throws-tests").mkdir(exist_ok=True)
    with open(LOGS / "throws-test.log", "w", encoding="utf-8") as log:
        for name, group in PROGS.items():
            source = group + probe("Holder\\m")
            (HERE / "throws-tests" / f"{name}.lm2").write_text(source, encoding="utf-8")
            ok, code, first = m.judge(source, TOOL, log, name)
            rows.append("\t".join([name, code, first[:150]]))
            print(f"{name}: exit {code}: {first[:110]}", flush=True)
    (HERE / "throws-test.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
