#!/usr/bin/env python3
# p1_isolate.py (mac-haiku, 27 December 2026): which part of the library's real join shape makes the translator refuse P1B (two inputs on the
# `@:` line, the declared model `return: @[]char`) with 'a block needs its condition cells and a vertical body' (l1_emit_stmt.lm2, block_form).
# Two variants of P1B, each changes one thing, run on the patched tool with the runner of eight225.py:
#   X2_one_input      the callee has one input, `@: parts`; the call passes one actual (the shape of rows.py's B, which passed: exit 0)
#   X4_group_inputs   the two inputs are declared on the group's level, `parts :@` and `separator :@`, not on the `@:` line
# Rows: the exit code and the words the tool printed. Outputs under build/mac-haiku/p1isolate225/; the variant programs beside this file.
import pathlib
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/p1isolate225"
TOOL = ROOT / "build/mac-haiku/k225p-gen/b/3/lmx"
sys.path.insert(0, str(ROOT / "dev/k3-work/mac-haiku/hunt14"))
import eight225 as e  # noqa: E402

P1B = (HERE / "P1B_join.lm2").read_text(encoding="utf-8")
SHAPE = "    @: parts separator\n"
CALL = "FxStdJoin\\join(parts separator)"
assert P1B.count(SHAPE) == 1, P1B.count(SHAPE)
assert P1B.count(CALL) == 1, P1B.count(CALL)
VARIANTS = {
    "X2_one_input": P1B.replace(SHAPE, "    @: parts\n").replace(CALL, "FxStdJoin\\join(parts)"),
    "X4_group_inputs": P1B.replace(SHAPE, "    parts :@\n    separator :@\n"),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ["variant\texit\twords"]
    for name, text in VARIANTS.items():
        (HERE / f"P1-{name}.lm2").write_text(text, encoding="utf-8")
        out = OUT / f"{name}.out"
        code = e.run(TOOL, text, out)
        lines = [line for line in out.read_text(encoding="utf-8", errors="replace").splitlines()
                 if line and not line.startswith("tool:")]
        words = " | ".join(lines)[:220] or "-"
        rows.append(f"{name}\t{code}\t{words}")
        print(f"{name}: exit {code}; words: {words}", flush=True)
    (HERE / "rows-p1-isolate.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
