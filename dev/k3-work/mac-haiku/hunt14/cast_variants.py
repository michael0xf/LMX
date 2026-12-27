#!/usr/bin/env python3
# cast_variants.py (mac-haiku, 26 December 2026): the cast `(TYPE: value)` that the library writes in FxSeqAllocate\make (sequences_core.lmx:40,
# `@: out := (arrayType: []), ...`) with a TYPE that is a value of the program: a control with a real TYPE; the value name as the TYPE of a
# field; an undeclared name as the TYPE. Each is taken by address like kernel_status.py does. Then the renamings of the minimal program (input or
# step) on the clean tool, for their words. The judge is the tool's exit code and its first words (minimize_fn14.judge).
#   python3 -B cast_variants.py TOOL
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

CASTS = {
    "K0_control_int_type": "Holder:\n    return: int\n    m:\n        @: out := (int: [])\n        return: 1\n",
    "K1_value_name_as_type": "Holder:\n    return: int\n    kind :lmx\n    m:\n        @: out := (kind: [])\n        return: 1\n",
    "K2_undeclared_type": "Holder:\n    return: int\n    m:\n        @: out := (kind: [])\n        return: 1\n",
}
base = (HERE / "min/FxProfileRange_range.lm2").read_text(encoding="utf-8")
RENAMES = {
    "I1_input_renamed": base.replace("    arrayType :lmx\n", "    kind :lmx\n").replace("(arrayType: [])", "(kind: [])"),
    "S1_step_renamed": base.replace("profile\\arrayType 0", "profile\\kind 0"),
    "A1_both_renamed": base.replace("    arrayType :lmx\n", "    kind :lmx\n").replace("(arrayType: [])", "(kind: [])").replace("profile\\arrayType 0", "profile\\kind 0"),
}

def main():
    LOGS.mkdir(parents=True, exist_ok=True)
    rows = ["program\texit\tfirst line of the tool"]
    (HERE / "cast-tests").mkdir(exist_ok=True)
    with open(LOGS / "cast-variants.log", "w", encoding="utf-8") as log:
        for name, group in CASTS.items():
            source = group + probe("Holder\\m")
            (HERE / "cast-tests" / f"{name}.lm2").write_text(source, encoding="utf-8")
            ok, code, first = m.judge(source, TOOL, log, name)
            rows.append("\t".join([name, code, first[:150]]))
            print(f"{name}: exit {code}: {first[:110]}", flush=True)
        for name, text in RENAMES.items():
            (HERE / "cast-tests" / f"{name}.lm2").write_text(text, encoding="utf-8")
            ok, code, first = m.judge(text, TOOL, log, name)
            rows.append("\t".join([name, code, first[:150]]))
            print(f"{name}: exit {code}: {first[:110]}", flush=True)
    TAG = sys.argv[2] if len(sys.argv) > 2 else ""
    (HERE / f"cast-test{TAG}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
