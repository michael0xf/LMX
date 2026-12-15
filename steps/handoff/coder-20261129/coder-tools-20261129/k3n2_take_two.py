"""Write the expected files of the two fixtures added after the review (a refusal of a LATER item of a tail) from an
exploration run on the candidate set.

    python k3n2_take_two.py EXPLORE_DIR

EXPLORE_DIR holds NAME.lm3 (a copy of the repository's) and NAME.expected (empty) and the rows cand-NAME of
row_on_set.py. The AFTER block of the interpreter is the expected file (the dumper's form); before it is written:
(1) the AFTER blocks of the three modes must be equal, (2) the interpreter's answer must be the one derived by hand,
(3) the lines derived by hand must be in the AFTER block (compared without indentation). The files go to the package
(out/), the stage and the repository tree.
"""
import hashlib
import io
import os
import re
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
PKG = CF + "/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k3-structure-coder-2/out/selfbuild/tests/graph"
TARGETS = (PKG, CF + "/coder-k3n2-build-01/tests/graph", "C:/Nyasha_Planet/LMX/selfbuild/tests/graph")
# name: (answer, the lines derived by hand that must be in AFTER)
HAND = {
    "sc_tail_later_wrong": (4, ["@: result 0", "int: seen 1"]),
    "sc_tail_later_unknown": (3, ["@: result 0", "int: seen 1"]),
}


def after(path):
    text = io.open(path, encoding="utf-8", errors="strict").read()
    match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", text, re.S)
    if not match:
        raise SystemExit("no AFTER block in " + path)
    return match.group(1)


def answer(path):
    with io.open(path, encoding="utf-8", errors="strict") as handle:
        for line in handle:
            match = re.match(r"graph: run answered (\d+)", line)
            if match:
                return int(match.group(1))
    raise SystemExit("no refused launch in " + path)


def main():
    explore = sys.argv[1]
    for name, (code, lines) in sorted(HAND.items()):
        row = "%s/cand-%s" % (explore, name)
        blocks = [after(os.path.join(row, part)) for part in ("interp.log", "native/run.log", "forced/run.log")]
        if not (blocks[0] == blocks[1] == blocks[2]):
            raise SystemExit("the AFTER blocks differ between the modes: " + name)
        got = answer(os.path.join(row, "interp.log"))
        if got != code:
            raise SystemExit("%s: the interpreter answers %d, derived by hand %d" % (name, got, code))
        stripped = [text.strip() for text in blocks[0].split("\n")]
        for line in lines:
            if line not in stripped:
                raise SystemExit("%s: the line derived by hand is not in AFTER: %s" % (name, line))
        data = blocks[0].encode("utf-8")
        assert b"\r" not in data and data.endswith(b"\n")
        for target in TARGETS:
            with io.open("%s/%s.expected" % (target, name), "wb") as handle:
                handle.write(data)
        print("%s  %s  answer %d" % (hashlib.sha256(data).hexdigest()[:16], name, code))


if __name__ == "__main__":
    main()
