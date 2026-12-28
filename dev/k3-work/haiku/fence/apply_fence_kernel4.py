#!/usr/bin/env python3
"""apply_fence_kernel4.py [--apply] TREE   (haiku, 28 December 2026; v4, base 230 = be5e0b91d; Opus's letter of 28 December: the kind of
the line says it once, `look`; the others ask the kind, not the sign)

The fence of `#` is recognised once, in `look`: a pure line of N signs `#` (3 <= N <= 80) in column zero (Reader\\state_first_to_int\\
raw_fence_at, the one predicate of the reader; fence_line does the count). `look` gives it a kind of its own, Reader\\shape\\raw_comment
(4), where it gave Reader\\shape\\comment (3) to every comment in v2 and v3. The ordinary comment keeps the kind comment.
Who asked for a comment (the line loop, marks_block, the two skips and the test beside them) asks for both kinds now.
`place` asks the kind that `look` gave the line, and no sign: in v2 an ordinary comment took the raw branch and copied the rest of the
file, the memory that grew without bound. The sign still stands in the predicate and in the opening fence, where it is a precondition.
The scanner keeps v3's dispatch: its fence_block_end asks fence_line itself, an ordinary comment is no block there.

Dry run by default. --apply writes the files (the tree has kernel/reader.lm2 and kernel/scan.lm2 under lmx-dev/kernel-3).
Exit 0 when every edit was found exactly as many times as it is written for, 3 when one was not (nothing is written then).
"""
import io
import os
import sys

NEW_GROUP = (
    "        state_first_to_int:\n"
    "            state :@ReadState\n"
    "            first :size_t\n"
    "            return: int\n"
    "            # a raw comment fence of `#` (LMX_grammar 2.7, the order of 28 December): a pure line of N signs `#`, 3 <= N <= 80, in\n"
    "            # column zero, spaces or tabs after them. Nothing else asks whether a line is a raw block: an ordinary `#` comment is not one\n"
    "            raw_fence_at:\n"
    "                text :@char state\\text\n"
    "                if: first >= state\\end || text[first] != '#'\n"
    "                    return: 0\n"
    "                if: first > 0U && text[first - 1U] != '\\n' && text[first - 1U] != '\\r'\n"
    "                    return: 0\n"
    "                count :size_t Scan\\text_end_index_start_to_size_t\\quote_run(text state\\end first)\n"
    "                own :size_t Scan\\text_end_index_start_to_size_t\\find_physical_line_end(text state\\end first)\n"
    "                if: Reader\\state_start_end_count_to_int\\fence_line(state first own count '#') != 0\n"
    "                    return: 1\n"
    "                return: 0\n"
    "        ---\n"
)

REPLACEMENTS = {
    "lmx-dev/kernel-3/kernel/scan.lm2": [
        ("if: (here = '=' || here = '*') && Scan\\text_index_to_int\\index_is_line_start(source first) != 0",
         "if: (here = '=' || (here = '#' && first + 2U < end && source[first + 1U] = '#' && source[first + 2U] = '#')) "
         "&& Scan\\text_index_to_int\\index_is_line_start(source first) != 0", 1),
        ("return: sign\\fence_line('*')", "return: sign\\fence_line('#')", 1),
    ],
    "lmx-dev/kernel-3/kernel/reader.lm2": [
        # the kind of a raw comment, beside the ordinary one
        ("            comment :int 3\n", "            comment :int 3\n            raw_comment :int 4\n", 1),
        # the predicate, a group of its own, before the group of the closing fence
        ("        ---\n        state_first_to_size_t:\n",
         "        ---\n" + NEW_GROUP + "        state_first_to_size_t:\n", 1),
        # the opening fence: the predicate is its precondition; its counts stay with fence_line
        ("if: first >= state\\end || text[first] != '*'",
         "if: first >= state\\end || Reader\\state_first_to_int\\raw_fence_at(state first) = 0", 1),
        ("fence_line(state first own count '*') = 0", "fence_line(state first own count '#') = 0", 1),
        ("fence_line(state line_start line_end count '*') != 0", "fence_line(state line_start line_end count '#') != 0", 1),
        # look: an ordinary comment is a comment unless the line is a raw fence; the raw fence is its own kind
        ("if: Scan\\text_end_index_start_to_int\\comment_at(text content p) != 0\n",
         "if: Scan\\text_end_index_start_to_int\\comment_at(text content p) != 0 "
         "&& Reader\\state_first_to_int\\raw_fence_at(state p) = 0\n", 1),
        ("if: width = 0U && text[p] = '*'", "if: Reader\\state_first_to_int\\raw_fence_at(state p) != 0", 1),
        ("end@ := Scan\\text_end_index_start_to_size_t\\find_physical_line_end(text state\\end closer)\n"
         "                        return: Reader\\shape\\comment\n",
         "end@ := Scan\\text_end_index_start_to_size_t\\find_physical_line_end(text state\\end closer)\n"
         "                        return: Reader\\shape\\raw_comment\n", 1),
        # place: the kind that look gave the line, and no sign
        ("                    Reader\\state_at_first_indent_stop_end_to_int\\look(state at @cfirst @cindent @cstop @cend)\n",
         "                    seen :int Reader\\state_at_first_indent_stop_end_to_int\\look(state at @cfirst @cindent @cstop @cend)\n", 1),
        ("                    if: state\\text[cfirst] = '*'\n",
         "                    if: seen = Reader\\shape\\raw_comment\n", 1),
        # the consumers of a comment: both kinds
        ("                while: seen = Reader\\shape\\comment\n",
         "                while: seen = Reader\\shape\\comment || seen = Reader\\shape\\raw_comment\n", 1),
        ("                    if: seen = Reader\\shape\\comment\n",
         "                    if: seen = Reader\\shape\\comment || seen = Reader\\shape\\raw_comment\n", 4),
        ("if: seen = Reader\\shape\\comment || (seen = Reader\\shape\\item && pf < ps",
         "if: seen = Reader\\shape\\comment || seen = Reader\\shape\\raw_comment || (seen = Reader\\shape\\item && pf < ps", 1),
        # the line-start run: the predicate, with the sign as its precondition only
        ("(state\\text[first] = '=' || state\\text[first] = '*') && state\\text[first + 1U]",
         "(state\\text[first] = '=' || (state\\text[first] = '#' && Reader\\state_first_to_int\\raw_fence_at(state first) != 0)) "
         "&& state\\text[first + 1U]", 1),
    ],
}


def apply(tree, apply_it):
    bad = 0
    for rel, edits in REPLACEMENTS.items():
        path = os.path.join(tree, *rel.split("/"))
        text = io.open(path, encoding="utf-8", newline="").read()
        new = text
        for old, replacement, count in edits:
            found = new.count(old)
            if found != count:
                print("%s: %d occurrences of an edit (wanted %d): %s" % (rel, found, count, old[:90].replace("\n", "\\n")))
                bad += 1
                continue
            new = new.replace(old, replacement)
        print("%s: %d edits" % (rel, len(edits)))
        if apply_it and bad == 0 and new != text:
            io.open(path, "w", encoding="utf-8", newline="").write(new)
            print("   written")
    if bad:
        print("nothing written: %d edit(s) not found as expected" % bad)
        return 3
    print("edits found; %s" % ("written" if apply_it else "dry run: nothing written"))
    return 0


def main(argv):
    apply_it = "--apply" in argv
    paths = [a for a in argv if a != "--apply"]
    if len(paths) != 1:
        print("usage: apply_fence_kernel4.py [--apply] TREE")
        return 2
    return apply(paths[0], apply_it)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
