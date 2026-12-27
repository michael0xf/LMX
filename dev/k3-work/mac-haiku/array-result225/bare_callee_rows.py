#!/usr/bin/env python3
# bare_callee_rows.py (mac-haiku, 27 December 2026): one short program for each of the four paths whose result is a dereferenced call
# that returns a bare `@` (no Model): FxTextJoin\join, FxTextCycle\cycle, FxTextPad\padLeft, FxTextPad\padRight. The declarations of the
# caller and of the callee are the library's own (coreStandardFunctional.lmx:193-196 and 367-370; coreStandardText.lmx:162-167;
# sequence_profiles.lmx:68-94). The bodies are cut to the return of the input, and the throws lines are cut (their names are other
# refusals, the bare words of FxThrows). Each program keeps the probe of kernel_status for its own path. Run on the patched tool and on
# the patched tool with the examples' array-result overlay: the refusal is the row, its words are the form.
#   python3 -B bare_callee_rows.py      (writes the four .lm2 files here and rows-bare.tsv; outputs under build/mac-haiku/barecallee225/)
import pathlib
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/barecallee225"
sys.path.insert(0, str(ROOT / "dev/k3-work/mac-haiku/hunt14"))
import eight225 as e  # noqa: E402
import kernel_status as ks  # noqa: E402


def probe(path):
    return ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY


JOIN = """FxStdJoin:
    @: parts separator
    return: @
    join:
        return: parts
FxTextJoin:
    parts :@
    separator :[]char ""
    return: []char
    join:
        return: (FxStdJoin\\join(parts separator))@
"""
CYCLE = """FxStdCycle:
    items :@
    int: count rejectNegative := 0
    return: @
    cycle:
        return: items
FxTextCycle:
    items :[]char
    int: count rejectNegative := 0
    return: []char
    cycle:
        return: (FxStdCycle\\cycle(items count rejectNegative))@
"""
PAD = """FxSequencePad:
    text :@
    width :int
    fill :@
    right :int
    return: @
    pad:
        return: text
FxTextPad:
    text :[]char
    width :int
    fill :[]char " "
    return: []char
    padLeft:
        return: (FxSequencePad\\pad(text width fill 0))@
    padRight:
        return: (FxSequencePad\\pad(text width fill 1))@
"""
PROGRAMS = {
    "P1_join": (JOIN + probe(r"FxTextJoin\join"), r"FxTextJoin\join"),
    "P2_cycle": (CYCLE + probe(r"FxTextCycle\cycle"), r"FxTextCycle\cycle"),
    "P3_padLeft": (PAD + probe(r"FxTextPad\padLeft"), r"FxTextPad\padLeft"),
    "P4_padRight": (PAD + probe(r"FxTextPad\padRight"), r"FxTextPad\padRight"),
}
TOOLS = {
    "patched225": ROOT / "build/mac-haiku/k225p-gen/b/3/lmx",
    "overlay225": ROOT / "build/mac-haiku/k225pa-gen/b/3/lmx",
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ["program\ttool\texit\tlabels\tfirst reason"]
    for name, (text, _path) in PROGRAMS.items():
        (HERE / f"{name}.lm2").write_text(text, encoding="utf-8")
        for tool_name, tool in TOOLS.items():
            out = OUT / f"{tool_name}-{name}.out"
            code = e.run(tool, text, out)
            lines = out.read_text(encoding="utf-8", errors="replace").splitlines()
            found = e.blocks(lines)
            first = next((r for _, reasons in found for r in reasons if r), "-")
            labels = ", ".join(label for label, _ in found) or "-"
            rows.append("\t".join([name, tool_name, str(code), labels, first[:160]]))
            print(f"{name} / {tool_name}: exit {code}; first: {first[:120]}", flush=True)
    (HERE / "rows-bare.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
