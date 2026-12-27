#!/usr/bin/env python3
# bare_callee_B.py (mac-haiku, 27 December 2026): variant B of the four bare-callee programs (bare_callee_rows.py, P1-P4): the callee
# declares its model, `return: @[]char`, in place of the bare `return: @`; the caller and the probe are unchanged. Variant B of P1 is the
# A/B pair of rows.py. Run on the patched tool and on the overlay tool. The row is the exit code: 0 means the library text is the cure.
#   python3 -B bare_callee_B.py      (writes P1B-P4B .lm2 here and rows-bare-B.tsv; outputs under build/mac-haiku/barecallee225/)
import pathlib
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/barecallee225"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "dev/k3-work/mac-haiku/hunt14"))
import bare_callee_rows as base  # noqa: E402  (the four programs P1-P4 of the bare callee)
import eight225 as e  # noqa: E402

PROGRAMS = {}
for name, (text, _path) in base.PROGRAMS.items():
    assert text.count("    return: @\n") == 1, (name, text.count("    return: @\n"))
    PROGRAMS[name.replace("_", "B_", 1)] = text.replace("    return: @\n", "    return: @[]char\n", 1)
TOOLS = base.TOOLS


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ["program\ttool\texit\tlabels\tfirst reason"]
    for name, text in PROGRAMS.items():
        (HERE / f"{name}.lm2").write_text(text, encoding="utf-8")
        for tool_name, tool in TOOLS.items():
            out = OUT / f"B-{tool_name}-{name}.out"
            code = e.run(tool, text, out)
            lines = out.read_text(encoding="utf-8", errors="replace").splitlines()
            found = e.blocks(lines)
            first = next((r for _, reasons in found for r in reasons if r), "-")
            labels = ", ".join(label for label, _ in found) or "-"
            rows.append("\t".join([name, tool_name, str(code), labels, first[:160]]))
            print(f"{name} / {tool_name}: exit {code}; first: {first[:120]}", flush=True)
    (HERE / "rows-bare-B.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
