#!/usr/bin/env python3
# rows225.py (mac-haiku, 27 December 2026): the rows of the silent-stop mend on kernel 225, run on the unpatched tool (mac's copy)
# and on the patched product 2 (build/mac-haiku/k225p-gen/b/3/lmx). Each program is cut BY HAND from the library's own text
# (docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx:32-40 for FxSeqAllocate, sequence_profiles.lmx:4-16 for FxRangeProfile
# and FxProfileRange); the lines that were cut are named in the comment above each program. Row M is ddmin's minimal text, kept for
# comparison (it is not a library text: its FxSeqAllocate has no return and its call passes two actuals to one input).
#   python3 -B rows225.py      (writes rows/<name>.lm2, build/mac-haiku/silent14-rows/<tool>-<name>.out and rows/rows-225.tsv)
import pathlib
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/silent14/rows"
OUT = ROOT / "build/mac-haiku/silent14-rows"
sys.path.insert(0, str(ROOT / "dev/k3-work/mac-haiku/hunt14"))
import eight225 as e  # noqa: E402  (run, blocks, SILENT; it puts the kernel_status tools on sys.path)
import kernel_status as ks  # noqa: E402

PATH = r"FxProfileRange\range"


def probe():
    return ks.PROBE.format(body=f"        method :@ @({PATH})\n        return: method != 0") + ks.ENTRY


# S-A: the shape. FxSeqAllocate keeps arrayType, count, return and the make body except its FxKernel link (cut: the
# `info := FxSeqInfo\get(out)` part of sequences_core.lmx:40, the throws and the count test of make: cut, the names of throws
# are bare words that the walk refuses separately). FxRangeProfile keeps arrayType :@ and the rest of its declarations.
# FxProfileRange keeps profile :@FxRangeProfile, return: @ and the first statement of range; cut: the direction test, the
# validate call and the while loop (sequence_profiles.lmx:12-16), which reach methods outside the shape.
SHAPE_GROUPS = """FxSeqAllocate:
    arrayType :lmx
    count :int
    return: @
    make:
        @: out := (arrayType: [])
FxRangeProfile:
    arrayType :@
    direction :int
    advance :@, order :@, validate :@
FxProfileRange:
    @: start stop step
    profile :@FxRangeProfile
    return: @
    range:
        @: out := FxSeqAllocate\\make(profile\\arrayType 0), current := start
"""

# S-A-plain: control, the argument is a plain value instead of a step into the field of the pointer.
PLAIN = SHAPE_GROUPS.replace("FxSeqAllocate\\make(profile\\arrayType 0)", "FxSeqAllocate\\make(7 0)")

# S-A-name: control, the input does not bear the name of the field (kind instead of arrayType).
NAMED = (SHAPE_GROUPS.replace("    arrayType :lmx\n", "    kind :lmx\n")
         .replace("(arrayType: [])", "(kind: [])"))

# S-B: the shape with the library's own throws on range (sequence_profiles.lmx:13 kept as copy(@(FxThrows\\traversal)) only),
# and the group FxThrows with its traversal as the library declares it (a name, SequenceSize).
THROWS = ("FxThrows:\n    traversal:\n        SequenceSize\n"
          + SHAPE_GROUPS.replace("    range:\n        @: out",
                                 "    range:\n        throws: copy(@(FxThrows\\traversal))\n        @: out"))

PROGRAMS = {
    "S-A_shape": SHAPE_GROUPS + probe(),
    "S-A-plain_control": PLAIN + probe(),
    "S-A-name_control": NAMED + probe(),
    "S-B_shape_with_throws": THROWS + probe(),
    "M_ddmin_minimal": (ROOT / "dev/k3-work/mac-haiku/hunt14/min/FxProfileRange_range.lm2").read_text(encoding="utf-8"),
}

TOOLS = {
    "unpatched225": ROOT / "build/mac-haiku/tool225/lmx",
    "patched225": ROOT / "build/mac-haiku/k225p-gen/b/3/lmx",
}


def main():
    HERE.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ["program\ttool\texit\tsilent14\tlabels\tfirst reason"]
    for name, text in PROGRAMS.items():
        (HERE / f"{name}.lm2").write_text(text, encoding="utf-8")
        for tool_name, tool in TOOLS.items():
            out = OUT / f"{tool_name}-{name}.out"
            code = e.run(tool, text, out)
            lines = out.read_text(encoding="utf-8", errors="replace").splitlines()
            found = e.blocks(lines)
            silent = any(line == e.SILENT for line in lines)
            first = next((r for label, reasons in found for r in reasons if r), "-")
            labels = ", ".join(label for label, _ in found) or "-"
            rows.append("\t".join([name, tool_name, str(code), "yes" if silent else "no", labels, first[:160]]))
            print(f"{name} / {tool_name}: exit {code}; silent14 {'yes' if silent else 'no'}; first: {first[:110]}", flush=True)
    (HERE / "rows-225.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
