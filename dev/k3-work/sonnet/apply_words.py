#!/usr/bin/env python3
"""apply_words.py TREE (haiku, 28 December 2026; sonnet's request for 231: each silent refusal of the emitter at its numeric bound says the words).

Run after apply_places.py and apply_levels.py (the tree is the 229 base with them). Seven places have s and n in scope (as formals of the method or
of its group) and get the words; the return value of each place is kept as it was:
  A. SljitBlocks\\new: 32 or more values held by their address (16 bytes each); the return -1 stays.
  B. framed\\placed: a result held by its address with 31 or more inputs before it; the return 15 stays.
  C. framed\\placed, the caller of signature\\read: the reader gives 0 at 32 inputs or more (count is what it read); the words are said here, where
     s and n are in scope; the return 15 stays.
  D. path\\address: a path of more than 33 steps.
  E. clause\\write: a name in 32 or more brackets (layers).
  F. c_value\\declared: a C value of more than 512 bytes; the return -1 stays, the size 0 gives no words.
  G. indexed\\address: an array of 63 or more indices (rank).
The other places of the catalogue have no s and n in scope (checked by walking up their groups): they are listed to sonnet, not written
(642, 2982, 3220, 3296, 3500, 3527, 5695 in the 229 numbers), since no words are invented for them.

Only TREE/lmx-dev/kernel-3/tests/sljit_emit.lm2 is edited, by exact replacements with asserts; the line ends of the file are kept (CRLF or LF).
"""
import io
import os
import sys

TEST = os.path.join("lmx-dev", "kernel-3", "tests", "sljit_emit.lm2")


def main(argv):
    if len(argv) != 2:
        print("usage: apply_words.py TREE")
        return 2
    path = os.path.join(argv[1], TEST)
    assert os.path.isfile(path), "no emitter: " + path
    raw = io.open(path, "rb").read()
    crlf = raw.count(b"\r\n")
    lf = raw.count(b"\n")
    assert crlf == 0 or crlf == lf, "mixed line ends in the emitter"
    newline = "\r\n" if crlf else "\n"
    text = raw.decode("utf-8").replace("\r\n", "\n")
    told_before = text.count("SljitRefusal\\reason\\told(")

    def once(old, new):
        nonlocal text
        assert text.count(old) == 1, ("the anchor is not exactly once", text.count(old), old[:140])
        text = text.replace(old, new)

    # A. SljitBlocks\new: the 33rd block of 16 bytes (32 are held); the return -1 is kept
    once(
        "            if: n[10] >= 32U\n"
        "                return: 0L - 1L\n",
        "            if: n[10] >= 32U\n"
        "                SljitRefusal\\reason\\told(s n \"more than 32 values held by their address in a method, 16 bytes each\")\n"
        "                return: 0L - 1L\n",
    )

    # B. framed\placed: a result held by its address, the hidden input past 31 inputs
    once(
        "            if: SljitEmit\\kind\\held(result_type) = 14\n"
        "                if: n[4] != 2U || count >= 31U\n"
        "                    return: 15\n",
        "            if: SljitEmit\\kind\\held(result_type) = 14\n"
        "                if: n[4] != 2U\n"
        "                    return: 15\n"
        "                if: count >= 31U\n"
        "                    return: SljitRefusal\\reason\\told(s n \"a result held by its address with 31 or more inputs before it\")\n",
    )

    # C. framed\placed, the caller of signature\read: the reader gives 0 at 32 inputs or more; the words are said here
    once(
        "            result_type :@KernelLmx SljitEmit\\signature\\read(n group (cast: (@@) s[135U]) (cast: (@@) s[3U]) @count lowered_of)\n"
        "            SljitIndirect\\marked\\written(s group lowered_of)\n"
        "            if: result_type = 0\n"
        "                return: 15\n",
        "            result_type :@KernelLmx SljitEmit\\signature\\read(n group (cast: (@@) s[135U]) (cast: (@@) s[3U]) @count lowered_of)\n"
        "            SljitIndirect\\marked\\written(s group lowered_of)\n"
        "            if: result_type = 0\n"
        "                # the reader gives 0 at 32 inputs or more (count is what it read): the words are said here, where s and n are in scope\n"
        "                if: count >= 32U\n"
        "                    return: SljitRefusal\\reason\\told(s n \"a method of 32 or more inputs\")\n"
        "                return: 15\n",
    )

    # D. path\address: the length bound of the chain; the other conditions keep the silent return 15
    once(
        "            if: n[4] != 1U || chain = 0 || length(chain) < 2U || length(chain) > 33U\n"
        "                return: 15\n",
        "            if: n[4] != 1U || chain = 0 || length(chain) < 2U\n"
        "                return: 15\n"
        "            if: length(chain) > 33U\n"
        "                return: SljitRefusal\\reason\\told(s n \"a path of more than 33 steps\")\n",
    )

    # E. clause\write: a name in 32 or more brackets (layers); the other condition keeps the silent return 15
    once(
        "                if: layers >= 32 || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @inside @spare) != 1U\n"
        "                    return: 15\n",
        "                if: layers >= 32\n"
        "                    return: SljitRefusal\\reason\\told(s n \"a name in 32 or more brackets\")\n"
        "                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) slot@) @inside @spare) != 1U\n"
        "                    return: 15\n",
    )

    # F. c_value\declared: a C value of more than 512 bytes; the return -1 is kept, the size 0 gives no words
    once(
        "            if: size = 0U || size > 512U\n"
        "                return: -1\n",
        "            if: size = 0U || size > 512U\n"
        "                if: size > 512U\n"
        "                    SljitRefusal\\reason\\told(s n \"a C value of more than 512 bytes\")\n"
        "                return: -1\n",
    )

    # G. indexed\address: an array of 63 or more indices (rank); the other condition keeps the silent return 15
    once(
        "                if: rank >= 63U || SljitEmit\\node_cells\\carried((cast: (@KernelLmx) head@) @base @last) != 2U\n"
        "                    return: 15\n",
        "                if: rank >= 63U\n"
        "                    return: SljitRefusal\\reason\\told(s n \"an array of 63 or more indices\")\n"
        "                if: SljitEmit\\node_cells\\carried((cast: (@KernelLmx) head@) @base @last) != 2U\n"
        "                    return: 15\n",
    )

    told_after = text.count("SljitRefusal\\reason\\told(")
    assert told_after == told_before + 7, ("the words added are not seven", told_before, told_after)

    out = text.replace("\n", newline) if newline == "\r\n" else text
    with io.open(path, "wb") as handle:
        handle.write(out.encode("utf-8"))
    print("words: 7 places written (A SljitBlocks\\new, B framed\\placed held result, C framed\\placed caller of signature\\read, D path\\address, E clause\\write, F c_value\\declared, G indexed\\address)")
    print("words: told calls %d -> %d" % (told_before, told_after))
    print("written: " + path + " (line ends: " + ("CRLF" if newline == "\r\n" else "LF") + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
