#!/usr/bin/env python3
# rows.py (mac-haiku, 27 December 2026): the form of FxTextJoin\join, `return: (FxStdJoin\join(parts separator))@`, cut by hand from
# docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx:80-86 and coreStandardFunctional.lmx:193-202. The callee returns a bare
# `@` (return: @). Variant A keeps the bare `@`; variant B declares the callee's model (return: @[]char). Each runs on the patched
# tool and on the patched tool with the examples' array-result overlay (product 2 of each generation).
#   python3 -B rows.py       (writes rows.tsv, outputs under build/mac-haiku/arrayresult225/)
import pathlib
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/arrayresult225"
sys.path.insert(0, str(ROOT / "dev/k3-work/mac-haiku/hunt14"))
import eight225 as e  # noqa: E402
import kernel_status as ks  # noqa: E402

PATH = r"FxTextJoinLike\join"
PROBE = ks.PROBE.format(body=f"        method :@ @({PATH})\n        return: method != 0") + ks.ENTRY
CALLEE = """FxStdJoinLike:
    @: parts
    return: @
    join:
        return: parts
"""
CALLEE_MODEL = CALLEE.replace("    return: @\n", "    return: @[]char\n", 1)
CALLER = """FxTextJoinLike:
    parts :@
    return: []char
    join:
        return: (FxStdJoinLike\\join(parts))@
"""
PROGRAMS = {
    "A_bare_callee": CALLEE + CALLER + PROBE,
    "B_declared_model": CALLEE_MODEL + CALLER + PROBE,
}
TOOLS = {
    "patched225": ROOT / "build/mac-haiku/k225p-gen/b/3/lmx",
    "overlay225": ROOT / "build/mac-haiku/k225pa-gen/b/3/lmx",
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ["program\ttool\texit\tsilent14\tlabels\tfirst reason"]
    for name, text in PROGRAMS.items():
        (HERE / f"{name}.lm2").write_text(text, encoding="utf-8")
        for tool_name, tool in TOOLS.items():
            out = OUT / f"{tool_name}-{name}.out"
            code = e.run(tool, text, out)
            lines = out.read_text(encoding="utf-8", errors="replace").splitlines()
            found = e.blocks(lines)
            first = next((r for _, reasons in found for r in reasons if r), "-")
            labels = ", ".join(label for label, _ in found) or "-"
            rows.append("\t".join([name, tool_name, str(code), "yes" if any(x == e.SILENT for x in lines) else "no",
                                   labels, first[:160]]))
            print(f"{name} / {tool_name}: exit {code}; first: {first[:120]}", flush=True)
    (HERE / "rows.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
