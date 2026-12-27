#!/usr/bin/env python3
# measure_empty.py (mac-haiku, 27 December 2026): the results of the empty text default, by both roads (opus's letter, item 2). Two sets:
#   fix  `buf :[4]char ""`: nothing given -> buf[0] = 0 and length 4; given "abc" -> buf[0] = 'a' (97)
#   sep  `separator :[]char ""`: nothing given -> length 0; given ", " -> length 2
# Each set is one program on each road: the COMPILED road (the root prints the results with c.printf; run through run_case_full: translate,
# clang, run) and the INTERPRETED road (a twin root calls the interpreter on each caller; it prints the flow and the value's magnitude, as
# dev/k3-work/mac-haiku/endturn225/endturn_past_catch_in_v2.lm2 does). The tools: plain (677f60eed, build/mac-haiku/tool225/lmx, kernel
# k225-pristine) and mended (product 2 of the v2 generations, build/mac-haiku/gen227/b/3/lmx, kernel k227-root).
#   python3 -B dev/k3-work/mac-haiku/empty-text-227/measure_empty.py plain      (or: mended, or: both)
# Outputs: build/mac-haiku/measure227/<tool>/<set>_<road>/ and rows-measure-227.tsv beside this file.
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/measure227"
RUN = ROOT / "dev/k3-work/mac-haiku/block-l2/run_case_full.py"
TOOLS = {
    "plain": (ROOT / "build/mac-haiku/k225-pristine", ROOT / "build/mac-haiku/tool225/lmx"),
    "mended": (ROOT / "build/mac-haiku/k227-root", ROOT / "build/mac-haiku/gen227/b/3/lmx"),
}
INCLUDES = 'include: "<stddef.h>"\ninclude: "<stdio.h>"\ninclude: "<stdlib.h>"\ninclude: "<string.h>"\n\n'

FIX_CASES = r'''FixStore:
    buf :[4]char ""
    return: int
    first_char:
        return: (cast: (int) (buf[0]))
    len:
        return: (cast: (int) (length(buf)))
FixNothing:
    import: @layout
    return: int
    run:
        return: FixStore\first_char()
FixGiven:
    import: @layout
    return: int
    run:
        return: FixStore\first_char("abc")
FixLenNothing:
    import: @layout
    return: int
    run:
        return: FixStore\len()
'''
SEP_CASES = r'''SepStore:
    separator :[]char ""
    return: int
    length_of:
        return: (cast: (int) (length(separator)))
SepNothing:
    import: @layout
    return: int
    run:
        return: SepStore\length_of()
SepGiven:
    import: @layout
    return: int
    run:
        return: SepStore\length_of(", ")
'''
FIX_COMPILED = r'''Report:
    import: @layout
    return: int
    run:
        first_nothing :int FixNothing\run()
        first_given :int FixGiven\run()
        length_nothing :int FixLenNothing\run()
        c.printf("fix first, nothing given: %d\n" first_nothing)
        c.printf("fix first, abc given: %d\n" first_given)
        c.printf("fix length, nothing given: %d\n" length_nothing)
        return: 0
end: Report
'''
SEP_COMPILED = r'''Report:
    import: @layout
    return: int
    run:
        length_nothing :int SepNothing\run()
        length_given :int SepGiven\run()
        c.printf("sep length, nothing given: %d\n" length_nothing)
        c.printf("sep length, comma space given: %d\n" length_given)
        return: 0
end: Report
'''
FIX_CHECKS = r'''        first_nothing :int ReportIn\own\flow_of("FixNothing" "run")
        first_given :int ReportIn\own\flow_of("FixGiven" "run")
        length_nothing :int ReportIn\own\flow_of("FixLenNothing" "run")
        return: 0
'''
SEP_CHECKS = r'''        length_nothing :int ReportIn\own\flow_of("SepNothing" "run")
        length_given :int ReportIn\own\flow_of("SepGiven" "run")
        return: 0
'''
EXPECTED = {
    "fix": {"FixNothing": 0, "FixGiven": 97, "FixLenNothing": 4},
    "sep": {"SepNothing": 0, "SepGiven": 2},
}
SETS = {
    "fix": (FIX_CASES, FIX_COMPILED, FIX_CHECKS),
    "sep": (SEP_CASES, SEP_COMPILED, SEP_CHECKS),
}


def twin_body():
    """The interpreter's flow_of of the endturn twin (v2), renamed: the same program code, so the interpreted road is the same road."""
    v2 = (HERE.parent / "endturn225/endturn_past_catch_in_v2.lm2").read_text(encoding="utf-8")
    end = v2.index("    return: int\n    check:")
    body = v2[v2.index("EndturnTwinIn:"):end].replace("EndturnTwinIn:", "ReportIn:", 1)
    # the words of a refusal: the interpreter's rule text, printed by the twin (a flow of refused is 2); printed after the flow line
    rule_print = r'''            if: rule != 0
                c.printf("rule: %s\n" rule)
            return: flow
'''
    assert body.count("            return: flow\n") == 1, body.count("            return: flow\n")
    return body.replace("            return: flow\n", rule_print, 1)


def interpreted_root(checks):
    return twin_body() + "    return: int\n    check:\n" + checks + "end: ReportIn\n"


def run_one(tool_label, set_name, road):
    kernel, tool = TOOLS[tool_label]
    cases, compiled, checks = SETS[set_name]
    if road == "compiled":
        text, entry = INCLUDES + cases + compiled, "Report\\run"
    else:
        text, entry = INCLUDES + cases + interpreted_root(checks), "ReportIn\\check"
    folder = OUT / tool_label / f"{set_name}_{road}"
    folder.mkdir(parents=True, exist_ok=True)
    source = folder / "program.lm2"
    source.write_text(text, encoding="utf-8")
    run = subprocess.run([sys.executable, "-B", str(RUN), str(kernel), str(tool), str(source), entry, str(folder / "out")],
                         cwd=str(ROOT), capture_output=True, text=True)
    log = run.stdout + run.stderr
    (folder / "run.log").write_text(log, encoding="utf-8")
    tool_line = next((line for line in log.splitlines() if line.startswith("tool:")), "tool: ? (no line)")
    output_file = folder / "out" / "program.out"
    output = output_file.read_text(encoding="utf-8", errors="replace") if output_file.is_file() else ""
    return tool_line[:160], output


def values(set_name, road, output):
    """The value per case: from the printed lines (compiled) or the magnitude of the flow lines (interpreted)."""
    found = {}
    if road == "compiled":
        for line in output.splitlines():
            match = re.search(r"(nothing given|abc given|comma space given|length, nothing given): (-?\d+)", line)
            if match:
                key = {"nothing given": None, "abc given": "FixGiven", "comma space given": "SepGiven"}
                if "sep length, nothing given" in line:
                    found["SepNothing"] = int(match.group(2))
                elif "fix first, nothing given" in line:
                    found["FixNothing"] = int(match.group(2))
                elif "fix length, nothing given" in line:
                    found["FixLenNothing"] = int(match.group(2))
                elif "abc given" in line:
                    found["FixGiven"] = int(match.group(2))
                elif "comma space given" in line:
                    found["SepGiven"] = int(match.group(2))
    else:
        for line in output.splitlines():
            match = re.match(r"(\w+) run: flow (-?\d+), turn ended (\d+), value state (\d+), negative (\d+), magnitude (\d+)", line)
            if match:
                found[match.group(1)] = (int(match.group(2)), int(match.group(4)), int(match.group(5)), int(match.group(6)))
    return found


def main():
    labels = list(TOOLS) if len(sys.argv) < 2 or sys.argv[1] == "both" else [sys.argv[1]]
    rows = ["tool\tset\troad\tcase\texpected\tgot\tverdict\tnote"]
    for tool_label in labels:
        for set_name in SETS:
            for road in ("compiled", "interpreted"):
                tool_line, output = run_one(tool_label, set_name, road)
                print(f"[{tool_label} {set_name} {road}] {tool_line}", flush=True)
                got = values(set_name, road, output)
                for case, expected in EXPECTED[set_name].items():
                    if road == "compiled":
                        value = got.get(case)
                        note = "-"
                        verdict = "match" if value == expected else ("missing" if value is None else "differs")
                    else:
                        flow = got.get(case)
                        if flow is None:
                            value, note, verdict = None, "no flow line", "missing"
                        else:
                            fl, state, negative, magnitude = flow
                            value = -magnitude if negative else magnitude
                            note = f"flow {fl}, state {state}"
                            verdict = "match" if (value == expected and fl == 1) else "differs"
                    rows.append(f"{tool_label}\t{set_name}\t{road}\t{case}\t{expected}\t{value}\t{verdict}\t{note if (value is not None or road == 'interpreted') else tool_line}")
                    print(f"   {case}: expected {expected}, got {value} ({verdict})", flush=True)
                if not got:
                    print(f"   nothing printed; {tool_line}", flush=True)
    (HERE / "rows-measure-227.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
