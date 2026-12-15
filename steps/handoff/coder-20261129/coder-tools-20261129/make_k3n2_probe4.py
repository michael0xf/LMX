"""k3n_probe4.lm2: the four bodies of k3n_probe3.lm2 in the other order -- the tail first, then the statement, the
scalar and the block. The first body runs on the smallest name table, so its two halves give the cost of the tail
itself (k3n_probe3 runs the tail last, on a table of 60000 rows).

    python make_k3n2_probe4.py
"""
import io

TMP = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/"
TAIL = (
    '    data := (cast: (@: c.Lmx) gsp_named(g, program, "T"))\n'
    '    code := (cast: (@: c.Lmx) gsp_named(g, data, "C"))\n'
    '    status := gsp_calls(g, code, @ arena, "tail return: 2 items    ")\n'
    '    if: status != 0\n'
    '        failed := failed + 4\n'
    '    ---\n')
STATEMENT = '    status := gsp_calls(g, code, @ arena, "statement (no return part)")\n'
# After the tail block `code` is the code of T: the statement body is looked up again before its call.
LOOKUP = (
    '    data := (cast: (@: c.Lmx) gsp_named(g, program, "S"))\n'
    '    code := (cast: (@: c.Lmx) gsp_named(g, data, "C"))\n')


def main():
    text = io.open(TMP + "k3n_probe3.lm2", encoding="utf-8", newline="").read()
    assert text.count(TAIL) == 1 and text.count(STATEMENT) == 1
    text = text.replace(TAIL, "")
    text = text.replace(STATEMENT, TAIL + LOOKUP + STATEMENT)
    io.open(TMP + "k3n_probe4.lm2", "w", encoding="utf-8", newline="").write(text)
    print("k3n_probe4.lm2 written")


if __name__ == "__main__":
    main()
