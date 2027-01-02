#!/usr/bin/env python3
# apply_translate_bodies_one.py TREE (haiku, 2 January 2027; the test translate_bodies with ONE pair, over d17032612, as opus asked).
# The base file must be the release 233 file (its SHA-256 is checked); then it is replaced by the new file. Nothing else is written.
# The earlier two-chain version is apply_translate_bodies.py (kept for the history). Its second pair is dropped here, and why is in the test's comment.
import hashlib
import io
import os
import sys

BASE = "36fc4ceefbc7e7d603e0873e7ec27b2e06ef71d8ddd5e159b5b65cd89b751662"

NEW = r'''# A selected Structure calls methods of the kernel that the running product was built without: the unit carries their bodies (kernel/unit.lm2, written), and the
# machine code calls them there. The product must lack them, or the test says nothing: it asks its own tables first.
# One pair travels: Clock\deadline_now_to_size_t\milliseconds calls Clock\deadline_now_to_int\passed. The former third link, Clock\size_t\half, is held by the
# product now (the mail of Astra uses it), so passed calls the held method, and the test does not ask for it.
# The second pair of the earlier version, Scan\text_end_index_start_to_size_t\protected_end calls Scan\text_index_to_int\index_is_line_start, is not asked here:
# the product of the tree gn234 holds protected_end (run.out: "the product holds this method"), so the test would return before any body is checked.
# The difference of the kernel's method names and the product's C functions gives no other pair (opus, 2 January 2027), so the one pair stays.
# GraphTool\structure_kind\number is asked as before: the product must lack it too.
# Values worked out by hand. The chain at now = 3: passed(deadline, now) is true when now - deadline, as a size_t, is below the half of the range (size_t
# half is 2^63 on this machine), and milliseconds is 0 when passed, else deadline - now. left(10): 3 - 10 wraps above the half, not passed, so 10 - 3 = 7.
# left(3): 3 - 3 = 0 is below the half, passed, 0. left(1): 3 - 1 = 2 is below the half, passed, 0. Expected 7, 0, 0.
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
        if: lacks\one("Clock\\deadline_now_to_size_t\\milliseconds") != 0 || lacks\one("Clock\\deadline_now_to_int\\passed") != 0 || lacks\one("GraphTool\\structure_kind\\number") != 0
            return: 1
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        source :@char "Probe:\n    import: @layout\n    asked:\n        x :int\n        return: int\n        left:\n            return: (cast: (int) Clock\\deadline_now_to_size_t\\milliseconds((cast: (size_t) x) 3U))\n        held:\n            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n            return: x + GraphTool\\structure_kind\\number(arena)\n    ---\nProbe\\asked\\left(1)\nProbe\\asked\\held(1)\n"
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
        # one chain of two methods: milliseconds calls passed
        left :@Asked SljitUnit\compile\made(lowered, "Probe\\asked\\left", @fault)
        if: left = 0 || fault != 0
            return: 6
        if: left(10) != 7 || left(3) != 0 || left(1) != 0
            return: 7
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
        raise SystemExit("usage: apply_translate_bodies_one.py TREE")
    path = os.path.join(sys.argv[1], "lmx-dev", "kernel-3", "tests", "translate_bodies.lm2")
    data = io.open(path, "rb").read()
    if hashlib.sha256(data).hexdigest() != BASE:
        raise SystemExit("the base differs from d17032612: %s" % path)
    io.open(path, "w", encoding="utf-8", newline="\n").write(NEW)
    print("ok translate_bodies: one pair")


if __name__ == "__main__":
    main()
