"""Write the expected files of the K3n part 2 fixtures from the exploration run on the candidate.

    python k3n2_take_expected.py EXPLORE_DIR

The AFTER block of the interpreter is the expected file (the dumper's form); before it is written: (1) the AFTER blocks
of the three modes must be equal, (2) the interpreter's exit letter must be the one derived by hand, (3) the lines
derived by hand must be in the AFTER block (compared without indentation). The files go to the package (out/), the
stage and the repository tree.
"""
import hashlib
import io
import os
import re
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
PKG = CF + "/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k3-structure-coder-2/out/selfbuild/tests/graph"
TARGETS = (PKG, CF + "/coder-k3n2-build-01/tests/graph", "C:/Nyasha_Planet/LMX/selfbuild/tests/graph")
# name: (exit letter, the lines derived by hand that must be in AFTER)
HAND = {
    "sc_tail_fields": (0, ["int: observed 79"]),
    "sc_tail_three": (0, ["int: observed 123"]),
    "sc_tail_order": (0, ["int: observed 12", "int: seen 12"]),
    "sc_tail_local_name": (0, ["int: observed 67"]),
    "sc_tail_independent": (0, ["int: observed 100079"]),
    "sc_tail_statement": (0, ["int: r 5", "@: result 0"]),
    "sc_tail_short": (5, ["int: seen 0", "@: result 0"]),
    "sc_tail_extra": (5, ["int: seen 0", "@: result 0"]),
    "sc_tail_wrong_type": (4, ["int: seen 0", "@: result 0"]),
    "sc_tail_no_description": (5, ["int: seen 0", "@: result 0"]),
    "sc_tail_scalar_description": (5, ["int: seen 0", "@: result 0"]),
}


def after(path):
    text = io.open(path, encoding="utf-8", errors="strict").read()
    match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", text, re.S)
    if not match:
        raise SystemExit("no AFTER block in " + path)
    return match.group(1)


def exit_letter(path):
    with io.open(path, encoding="utf-8", errors="strict") as handle:
        for line in handle:
            match = re.match(r"l2_eternal_driver: exit (\d+), expected", line)
            if match:
                return int(match.group(1))
            if line.startswith("l2_eternal_driver: 42 checks"):
                return 0
    raise SystemExit("no driver line in " + path)


def main():
    explore = sys.argv[1]
    for name, (code, lines) in sorted(HAND.items()):
        row = "%s/cand-%s" % (explore, name)
        blocks = [after(os.path.join(row, part)) for part in ("interp.log", "native/run.log", "forced/run.log")]
        if not (blocks[0] == blocks[1] == blocks[2]):
            raise SystemExit("the AFTER blocks differ between the modes: " + name)
        letter = exit_letter(os.path.join(row, "interp.log"))
        if letter != code:
            raise SystemExit("%s: the interpreter answers %d, derived by hand %d" % (name, letter, code))
        stripped = [text.strip() for text in blocks[0].split("\n")]
        for line in lines:
            if line not in stripped:
                raise SystemExit("%s: the line derived by hand is not in AFTER: %s" % (name, line))
        data = blocks[0].encode("utf-8")
        assert b"\r" not in data and data.endswith(b"\n")
        for target in TARGETS:
            with io.open("%s/%s.expected" % (target, name), "wb") as handle:
                handle.write(data)
        print("%s  %s  exit %d" % (hashlib.sha256(data).hexdigest()[:16], name, code))


if __name__ == "__main__":
    main()
