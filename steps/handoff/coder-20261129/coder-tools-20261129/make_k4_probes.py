"""Write the probe sources of the K4 package (never through a heredoc: they hold backslashes).

    python make_k4_probes.py OUT_DIR [NAME ...]
"""
import io
import os
import sys

HEAD = r'''int: r 0
D:
    int: seen 0
    return: int
    C:
        node\seen := node\seen + 1
        return: 7
    end: C
end: D
'''
MAIN = r'''---
Main:
    node\r := Bridge()
'''
FILES = {
    # A proven ordinary fn (base) and a structural call (D\C) consumed in one expression of an emitted body.
    "bridge_fn_dispatch.lm3": HEAD + r'''fn: base () int
    return: 3
---
fn: Bridge () int
    return: base() + D\C()
''' + MAIN,
    # The structural result is the actual of an ordinary fn called from an emitted body.
    "bridge_result_as_actual.lm3": HEAD + r'''fn: twice (int: a) int
    return: a * 2
---
fn: Bridge () int
    return: twice(D\C())
''' + MAIN,
    # A statement call of a Structure inside an emitted body: no result is asked.
    "bridge_statement_no_result.lm3": HEAD + r'''fn: Bridge () int
    D\C()
    return: 5
''' + MAIN,
    # Candidate: the head is a reference local of the native frame's working storage, written when the code runs.
    "bridge_local_head.lm3": HEAD + r'''fn: Bridge () int (
    @: c 0
)
    c := D\C
    return: c() + 1
''' + MAIN,
}


def main():
    out = sys.argv[1]
    names = sys.argv[2:] or sorted(FILES)
    for name in names:
        text = FILES[name]
        assert "\r" not in text and text.endswith("\n")
        with io.open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        print("%s %d bytes" % (name, len(text.encode("utf-8"))))


if __name__ == "__main__":
    main()
