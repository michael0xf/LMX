"""battery-str09 item 4 -- the emitted value rows of the block fixtures
(helper, 5 Dec 2026).  Extracts the fixture's `lmx_graph_word(l2_g, "...", NU)`
span from the native and forced p.lm1 of both stages -- from the row's opening
quote to the FIRST following `", <n>U)` terminator (the value text spans raw
lines; the L1-text printer escapes nothing) -- and writes the comparison table
with the byte lengths.
"""
import os
import re
import sys

TERM = re.compile(r"\", *(\d+)U\)")


def fixture_row(path):
    if not os.path.exists(path):
        return None, None
    with open(path, "rb") as f:
        text = f.read().decode("utf-8", "replace")
    i = text.find("lmx_graph_word(l2_g, \"")
    if i < 0:
        return None, None
    seg = text[i + len("lmx_graph_word(l2_g, \""):]
    m = TERM.search(seg)
    if not m:
        return None, None
    return seg[:m.start()], m.group(1) + "U"


def main():
    s514, str09, out = sys.argv[1], sys.argv[2], sys.argv[3]
    fixtures = ["quotes_block_n3", "quotes_block_n4", "quotes_block_n80", "str2_block_reduction"]
    with open(out, "w", encoding="utf-8") as t, open(out + ".hex.txt", "w", encoding="utf-8") as h:
        t.write("fixture\troute\ts5-14 bytes\ts5-14 emitted\ts5-14 value head\tstr09 bytes\tstr09 emitted\tstr09 value head\tbyte-equal\n")
        for fx in fixtures:
            for mode in ("native", "forced"):
                a, au = fixture_row(os.path.join(s514, fx, mode, "p.lm1"))
                b, bu = fixture_row(os.path.join(str09, fx, mode, "p.lm1"))
                sa = repr(a[:40]) if a is not None else "(no row)"
                sb = repr(b[:40]) if b is not None else "(no row)"
                eq = "yes" if (a is not None and a == b) else "NO"
                t.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (
                    fx, mode,
                    len(a) if a is not None else "-", au or "-",
                    sa.replace("\t", "\\t").replace("\n", "\\n"),
                    len(b) if b is not None else "-", bu or "-",
                    sb.replace("\t", "\\t").replace("\n", "\\n"),
                    eq))
                h.write("===== %s %s\n--- s5-14 (%s): %r\n--- str09 (%s): %r\n" % (
                    fx, mode, au, a, bu, b))
    print(open(out, encoding="utf-8").read())


if __name__ == "__main__":
    main()
