"""Write the expected files of the K3n slice 1 fixtures from the exploration run on the candidate.

    python k3n_take_expected.py EXPLORE_DIR

For every fixture the AFTER block of the interpreter is taken as the expected file (the dumper's form); before it is
written, (1) the AFTER blocks of the three modes must be equal, (2) the interpreter's exit letter must be the one
derived by hand, (3) the lines derived by hand must be in the AFTER block. The files go to the package (out/) and to
the stage (tests/graph/). LF, no BOM, final LF.
"""
import hashlib
import io
import os
import re
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
PKG = CF + "/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k3-structure-coder"
STAGE = CF + "/coder-k3n-build-01"
# name: (exit letter, the lines derived by hand that must be in AFTER)
HAND = {
    "sc_nested_identity": (0, ["@: result Box", "int: observed 7", "int: first 7", "int: second 11"]),
    "sc_nested_emitted_body": (0, ["@: result Box", "int: r 7", "int: first 7", "int: second 11"]),
    "sc_nested_extra_field": (0, ["@: result Box", "int: observed 5", "int: second 11", "int: extra 5"]),
    "sc_nested_explicit_call": (0, ["@: result Box", "int: observed 7", "int: second 11"]),
    "sc_nested_one_field": (0, ["@: result Solo", "int: observed 7", "int: first 11"]),
    "sc_nested_statement": (0, ["@: result 0", "int: seen 1", "int: first 7", "int: second 9"]),
    "sc_nested_missing_field": (4, ["@: result 0", "int: seen 1"]),
    "sc_nested_number": (4, ["@: result 0", "int: seen 1"]),
    "sc_nested_statement_mismatch": (4, ["int: seen 1"]),
    "sc_nested_one_field_number": (4, ["@: result 0", "int: first 7"]),
    "sc_nested_bare_return": (5, ["@: result 0", "int: seen 1"]),
    "sc_nested_end_of_body": (5, ["@: result 0", "int: seen 1"]),
}


def after(path):
    with io.open(path, encoding="utf-8", errors="strict") as handle:
        text = handle.read()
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
        blocks = [after(os.path.join(row, mode)) for mode in ("interp.log", "native/run.log", "forced/run.log")]
        if not (blocks[0] == blocks[1] == blocks[2]):
            raise SystemExit("the AFTER blocks differ between the modes: " + name)
        letter = exit_letter(os.path.join(row, "interp.log"))
        if letter != code:
            raise SystemExit("%s: the interpreter answers %d, derived by hand %d" % (name, letter, code))
        # a line derived by hand is compared without its indentation
        stripped = [text.strip() for text in blocks[0].split("\n")]
        for line in lines:
            if line not in stripped:
                raise SystemExit("%s: the line derived by hand is not in AFTER: %s" % (name, line))
        data = blocks[0].encode("utf-8")
        assert b"\r" not in data and data.endswith(b"\n")
        for target in (PKG + "/out/selfbuild/tests/graph/%s.expected" % name, STAGE + "/tests/graph/%s.expected" % name):
            with io.open(target, "wb") as handle:
                handle.write(data)
        print("%s  %s  exit %d" % (hashlib.sha256(data).hexdigest()[:16], name, code))


if __name__ == "__main__":
    main()
