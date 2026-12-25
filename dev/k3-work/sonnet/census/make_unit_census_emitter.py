"""make_census_emitter.py SRC DST (haiku, 24 December 2026, for the SLJIT census).

Writes DST, a copy of the SLJIT emitter SRC (sljit_emit.lm2 of the kernel's tests), with three changes that only the census uses:

1. the first refusal of a compile is kept: every node writer that returns 15 for the first time stores its slot in s[207]
   (expression: written -> inner; statement: written -> inner). Only the innermost refusal is kept, because the walk returns
   the innermost one first and the outer writers see s[207] already set.
2. compile sets s[207] to 0 with the other state of the compile.
3. at the end of compile, a method whose result is 15 prints its first refused form before the census prints the method's line:
   `form <name> kind <K>`, or `form (method)` where no node writer refused. The kernel is not changed; this copy is the census's own.

Every anchor must occur exactly once in SRC; a missing or repeated anchor stops the script with the anchor's text.
"""
import io
import sys


def main(src, dst):
    text = io.open(src, encoding="utf-8", newline="").read()
    assert "\r" not in text, "the emitter is expected with LF endings"

    def once(old, new):
        nonlocal text
        count = text.count(old)
        assert count == 1, "anchor found %d times: %r" % (count, old[:90])
        text = text.replace(old, new)

    # 0. stdio for the census's own printing
    once('include: "<sljitLir.c>"\n', 'include: "<sljitLir.c>"\ninclude: "<stdio.h>"\n')

    # 1a. expression: the dispatcher keeps the first refusal of its own form
    once(
        "        written:\n"
        "            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n"
        "            if: depth >= 32\n",
        "        written:\n"
        "            # census (haiku): the first refusal of the compile is kept in s[207]; the inner writer is the old body\n"
        "            result :int SljitEmit\\expression\\inner(s n slot depth typed)\n"
        "            if: result = 15 && s[207] = 0\n"
        "                s[207] := (cast: (@KernelLmx) slot)\n"
        "            return: result\n"
        "        inner:\n"
        "            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n"
        "            if: depth >= 32\n",
    )

    # 1b. statement: the same, for the statement dispatcher
    once(
        "        written:\n"
        "            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n"
        "            field :int Printer\\arena_place\\field(arena slot)\n"
        "            name :@KernelLmx Names\\arena_slot\\lookup(arena slot)\n"
        "            if: s[203] != 0 && other = 0 && field = Printer\\field\\frame\n",
        "        written:\n"
        "            # census (haiku): as the expression writer, for the statement writer\n"
        "            result :int SljitEmit\\statement\\inner(s n slot other)\n"
        "            if: result = 15 && s[207] = 0\n"
        "                s[207] := (cast: (@KernelLmx) slot)\n"
        "            return: result\n"
        "        inner:\n"
        "            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n"
        "            field :int Printer\\arena_place\\field(arena slot)\n"
        "            name :@KernelLmx Names\\arena_slot\\lookup(arena slot)\n"
        "            if: s[203] != 0 && other = 0 && field = Printer\\field\\frame\n",
    )

    # 2. compile: the state starts with no refusal
    once("                s[203] := 0\n", "                s[203] := 0\n                s[207] := 0\n")

    # 3. compile: a result of 15 names its first refused form before the state is freed
    once(
        "            Memory\\address\\free(n)\n"
        "            Memory\\address\\free(s)\n"
        "            return: code\n",
        "            if: s != 0 && fault@ = 15\n"
        "                # census (haiku): the form that gave 15 first, by its name and its cell kind\n"
        "                refused :@@ (cast: (@@) s[207])\n"
        "                if: s[207] = 0\n"
        "                    c.printf(\"form (method)\\n\")\n"
        "                else:\n"
        "                    refused_name :@KernelLmx Names\\arena_slot\\lookup(arena refused)\n"
        "                    refused_kind :int Printer\\arena_place\\field(arena refused)\n"
        "                    if: refused_name = 0\n"
        "                        c.printf(\"form (unnamed) kind %d\\n\" refused_kind)\n"
        "                    else:\n"
        "                        refused_text :@char Tool\\word\\text(refused_name)\n"
        "                        c.printf(\"form %s kind %d\\n\" refused_text refused_kind)\n"
        "            Memory\\address\\free(n)\n"
        "            Memory\\address\\free(s)\n"
        "            return: code\n",
    )

    once(
        "                c.sljit_free_compiler(compiler)\n            fault@ := written\n",
        "                c.sljit_free_compiler(compiler)\n"
        "            if: s != 0 && written = 15\n"
        "                shown :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n"
        "                refused :@@ (cast: (@@) s[207])\n"
        "                if: s[207] = 0\n"
        "                    c.printf(\"form (method)\\n\")\n"
        "                else:\n"
        "                    refused_name :@KernelLmx Names\\arena_slot\\lookup(shown refused)\n"
        "                    refused_kind :int Printer\\arena_place\\field(shown refused)\n"
        "                    if: refused_name = 0\n"
        "                        c.printf(\"form (unnamed) kind %d\\n\" refused_kind)\n"
        "                    else:\n"
        "                        c.printf(\"form %s kind %d\\n\" Tool\\word\\text(refused_name) refused_kind)\n"
        "            fault@ := written\n",
    )
    io.open(dst, "w", encoding="utf-8", newline="\n").write(text)
    print("wrote", dst, len(text), "bytes")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: make_census_emitter.py SRC DST")
    main(sys.argv[1], sys.argv[2])
