#!/usr/bin/env python3
# p1_isolate2.py (mac-haiku, 27 December 2026): the next cut of the join refusal. The variant that passed (B_declared_model.lm2, rows.py B: one
# input, model @[]char, the names FxStdJoinLike and FxTextJoinLike) gets, one thing at a time, what the real join has and it has not:
#   X5_separator_default   the caller declares `separator :[]char ""` (the real join's line; the call does not pass it)
#   X7_separator_plain     the same line without the default: `separator :[]char`
#   X8_two_inputs          the callee takes two inputs, `@: parts separator`; the caller declares the separator and passes both
# Each runs on the patched tool through the runner of eight225.py. Rows: rows-p1-isolate2.tsv; outputs under build/mac-haiku/p1isolate2-225/.
import pathlib
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/p1isolate2-225"
TOOL = ROOT / "build/mac-haiku/k225p-gen/b/3/lmx"
sys.path.insert(0, str(ROOT / "dev/k3-work/mac-haiku/hunt14"))
import eight225 as e  # noqa: E402

B = (HERE / "B_declared_model.lm2").read_text(encoding="utf-8")
PARTS = "    parts :@\n    return: []char\n"
CALLEE_SHAPE = "    @: parts\n"
CALLER_CALL = "FxStdJoinLike\\join(parts)"
for piece in (PARTS, CALLEE_SHAPE, CALLER_CALL):
    assert B.count(piece) == 1, (piece, B.count(piece))
SEP_DEFAULT = '    parts :@\n    separator :[]char ""\n    return: []char\n'
VARIANTS = {
    "X5_separator_default": B.replace(PARTS, SEP_DEFAULT),
    "X7_separator_plain": B.replace(PARTS, "    parts :@\n    separator :[]char\n    return: []char\n"),
    "X8_two_inputs": B.replace(PARTS, SEP_DEFAULT)
                      .replace(CALLEE_SHAPE, "    @: parts separator\n")
                      .replace(CALLER_CALL, "FxStdJoinLike\\join(parts separator)"),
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
    (HERE / "rows-p1-isolate2.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
