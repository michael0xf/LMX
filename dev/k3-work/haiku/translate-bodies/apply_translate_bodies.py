#!/usr/bin/env python3
# apply_translate_bodies.py TREE (haiku, 30 December 2026; the test translate_bodies on the stack of Commander 234, over d17032612).
# The base file must be the release 233 file (its SHA-256 is checked); then it is replaced by the new file. Nothing else is written.
# New: two chains of two methods, each calling the next. Clock\deadline_now_to_size_t\milliseconds calls Clock\deadline_now_to_int\passed; and
# Scan\text_end_index_start_to_size_t\protected_end calls Scan\text_index_to_int\index_is_line_start. The former third link, Clock\size_t\half,
# is held by the product now, so it is not asked for. GraphTool\structure_kind\number stays as it is.
import hashlib
import io
import os
import sys

BASE = "36fc4ceefbc7e7d603e0873e7ec27b2e06ef71d8ddd5e159b5b65cd89b751662"

NEW = r'''# A selected Structure calls methods of the kernel that the running product was built without: the unit carries their bodies (kernel/unit.lm2, written), and the
# machine code calls them there. The product must lack them, or the test says nothing: it asks its own tables first.
# Four bodies travel in two chains of two, each method calling the next: Clock\deadline_now_to_size_t\milliseconds calls Clock\deadline_now_to_int\passed, and
# Scan\text_end_index_start_to_size_t\protected_end calls Scan\text_index_to_int\index_is_line_start. The former third link, Clock\size_t\half, is held by the
# product now (the mail of Astra uses it), so passed calls the held method, and the test does not ask for it.
# Values worked out by hand. The first chain at now = 3: passed(deadline, now) is true when now - deadline, as a size_t, is below the half of the range (size_t
# half is 2^63 on this machine), and milliseconds is 0 when passed, else deadline - now. left(10): 3 - 10 wraps above the half, not passed, so 10 - 3 = 7.
# left(3): 3 - 3 = 0 is below the half, passed, 0. left(1): 3 - 1 = 2 is below the half, passed, 0. Expected 7, 0, 0.
# The second chain on the text "a=b" with end 3: protected_end gives the start when the byte there is neither a '=' nor a '###' fence.
# index_is_line_start is asked only where the byte is '=' or a fence. bound(0): the byte is 'a', nothing is asked, 0. bound(1): the byte is '=', and
# index_is_line_start(1) is false because the byte before is 'a' (not a line break), so the block is skipped and the result is 1. bound(2): the byte is 'b',
# nothing is asked, 2. Expected 0, 1, 2.
TranslateBodies:
    import: @layout
    ShapeAsked:
        x :int
        return: int
    Asked :: @ShapeAsked
    lacks:
        path :@char
        return: int
        one:
            known :int NativeRows\bytes_count_to_int\known(path Memory\text\measure(path))
            if: known != 0
                Platform\text\line("the product holds this method, and the test asks nothing; choose another")
                Platform\text\line(path)
            return: known
    ---
    return: int
    run:
        if: lacks\one("Clock\\deadline_now_to_size_t\\milliseconds") != 0 || lacks\one("Clock\\deadline_now_to_int\\passed") != 0 || lacks\one("Scan\\text_end_index_start_to_size_t\\protected_end") != 0 || lacks\one("Scan\\text_index_to_int\\index_is_line_start") != 0 || lacks\one("GraphTool\\structure_kind\\number") != 0
            return: 1
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        source :@char "Probe:\n    import: @layout\n    asked:\n        x :int\n        return: int\n        left:\n            return: (cast: (int) Clock\\deadline_now_to_size_t\\milliseconds((cast: (size_t) x) 3U))\n        held:\n            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n            return: x + GraphTool\\structure_kind\\number(arena)\n        bound:\n            return: (cast: (int) Scan\\text_end_index_start_to_size_t\\protected_end(\"a=b\" 3U (cast: (size_t) x)))\n    ---\nProbe\\asked\\left(1)\nProbe\\asked\\held(1)\nProbe\\asked\\bound(1)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
        made :@KernelLmx sys.translate(graph)
        if: made = 0
            return: 3
        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\storage)
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
        fault :int 0
        # two chains of two methods, each calling the next
        left :@Asked SljitUnit\compile\made(lowered, "Probe\\asked\\left", @fault)
        if: left = 0 || fault != 0
            return: 6
        if: left(10) != 7 || left(3) != 0 || left(1) != 0
            return: 7
        bound :@Asked SljitUnit\compile\made(lowered, "Probe\\asked\\bound", @fault)
        if: bound = 0 || fault != 0
            return: 10
        if: bound(0) != 0 || bound(1) != 1 || bound(2) != 2
            return: 11
        # one that calls a method the product has
        held :@Asked SljitUnit\compile\made(lowered, "Probe\\asked\\held", @fault)
        if: held = 0 || fault != 0
            return: 8
        if: held(41) != 41 + GraphTool\arena_item\kind(arena Types\arena_to_ref_lmx\structure(arena))
            return: 9
        return: 0
'''


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: apply_translate_bodies.py TREE")
    path = os.path.join(sys.argv[1], "lmx-dev", "kernel-3", "tests", "translate_bodies.lm2")
    data = io.open(path, "rb").read()
    if hashlib.sha256(data).hexdigest() != BASE:
        raise SystemExit("the base differs from d17032612: %s" % path)
    io.open(path, "w", encoding="utf-8", newline="\n").write(NEW)
    print("ok translate_bodies: two chains of two")


if __name__ == "__main__":
    main()
