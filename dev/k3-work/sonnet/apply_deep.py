#!/usr/bin/env python3
"""apply_deep.py TREE (haiku, 28 December 2026; sonnet's request: the row sljit_int of 230 is red because of the level change).

apply_levels (sonnet) lifts the limit of brackets: a declaration of 33 levels is written now. The test still expects its refusal:
`if: code_deep33 != 0 || fault != 15` -> return 103. This script replaces that check by the acceptance: the code is written and the
fault is 0. The answer is checked the same way as deep31 above it: the machine code, the C road and the interpreter, on the six pairs
of inputs of the deep31 block, which is copied under deep33 with new return codes (112 live group and method, 113 machine code against
C, 114 interpreter against C; the check that the code is written returns 111).

Only TREE/lmx-dev/kernel-3/tests/sljit_int.lm2 is edited, by exact replacements with asserts. The line ends of the file are kept (CRLF or
LF). g_big (return 102) is not touched. The codes 111 to 114 are asserted to be unused in the file before the edit (107 to 110 are used
at lines 335 to 350 of the file, so they are not taken).
"""
import io
import os
import re
import sys

TEST = os.path.join("lmx-dev", "kernel-3", "tests", "sljit_int.lm2")

OLD_CHECK = (
    "        if: code_deep33 != 0 || fault != 15\n"
    "            return: 103\n"
)
NEW_CHECK = (
    "        if: code_deep33 = 0 || fault != 0\n"
    "            return: 111\n"
)
BLOCK_START = "        f_deep31 :@S code_deep31\n"
BLOCK_END = "        group_five :@KernelLmx SljitInt\\node_word\\named(probe \"g_five\")\n"


def main(argv):
    if len(argv) != 2:
        print("usage: apply_deep.py TREE")
        return 2
    path = os.path.join(argv[1], TEST)
    assert os.path.isfile(path), "no test file: " + path
    raw = io.open(path, "rb").read()
    crlf = raw.count(b"\r\n")
    lf = raw.count(b"\n")
    assert crlf == 0 or crlf == lf, "mixed line ends in the test file"
    newline = "\r\n" if crlf else "\n"
    text = raw.decode("utf-8").replace("\r\n", "\n")

    # the anchors: each exactly once
    assert text.count(OLD_CHECK) == 1, "the deep33 refusal check is not found exactly once"
    assert text.count(BLOCK_START) == 1, "the start of the deep31 block is not found exactly once"
    assert text.count(BLOCK_END) == 1, "the end of the deep31 block is not found exactly once"
    for code in ("111", "112", "113", "114"):
        assert re.search(r"return: " + code + r"\b", text) is None, "return code " + code + " is used in the file"

    # the deep31 block, as it stands: six pairs; its checks 82 (live), 83 (machine code), 84 (interpreter)
    start = text.index(BLOCK_START)
    end = text.index(BLOCK_END)
    assert start < end, "the deep31 block is out of order"
    block31 = text[start:end]
    assert block31.count("if: SljitInt\\walked\\asked(live_deep31") == 6, "the deep31 block is not six pairs"
    assert block31.count("            return: 82\n") == 1, "the live check of deep31 is not as expected"
    assert block31.count("            return: 83\n") == 6, "the machine check of deep31 is not as expected"
    assert block31.count("            return: 84\n") == 6, "the interpreter check of deep31 is not as expected"
    assert "deep33" not in block31, "the deep31 block already names deep33"

    # the copy under deep33: names renamed, the codes new
    block33 = block31.replace("deep31", "deep33")
    block33 = block33.replace("            return: 82\n", "            return: 112\n")
    block33 = block33.replace("            return: 83\n", "            return: 113\n")
    block33 = block33.replace("            return: 84\n", "            return: 114\n")
    assert block33.count("deep33") == block31.count("deep31"), "the renaming does not cover the block"
    assert block33.count("deep31") == 0, "a deep31 name is left in the copy"

    new_text = text.replace(OLD_CHECK, NEW_CHECK + block33, 1)
    assert new_text.count("code_deep33 != 0") == 0, "the refusal of deep33 is still there"
    assert new_text.count("return: 103\n") == text.count("return: 103\n") - 1, "the old code 103 is not the one replaced"
    assert new_text.count("return: 102\n") == text.count("return: 102\n"), "g_big (102) would change"

    out = new_text.replace("\n", newline) if newline == "\r\n" else new_text
    with io.open(path, "wb") as handle:
        handle.write(out.encode("utf-8"))
    print("sljit_int: the refusal of deep33 (103) is replaced by the acceptance (111)")
    print("sljit_int: the deep31 block is copied under deep33: six pairs; codes 112 (live), 113 (machine code), 114 (interpreter)")
    print("written: " + path + " (line ends: " + ("CRLF" if newline == "\r\n" else "LF") + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
