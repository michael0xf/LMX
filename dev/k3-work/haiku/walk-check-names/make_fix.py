"""make_fix.py SRC DST (haiku, 27 Dec 2026): the test walk_check.lm2 with its form names copied (Opus, 27 Dec: the test keeps the walk's pointer
to a form text, and prints it at the end, when the text may be released). Two edits, each must match exactly once or the script stops:
1. where the test takes a new form name (the fill of `forms`, walk_check.lm2 line 289): the text is copied into a block of its own, the copy is
   ended by a zero and kept in `forms`, as text_bytes_to_int copies a text (line 485);
2. before the lists are freed: every copy is freed.
The test's behaviour is otherwise unchanged. Usage: python3 -I -B make_fix.py <root>/lmx-dev/kernel-3/tests/walk_check.lm2 walk_check.lm2"""
import sys

src, dst = sys.argv[1], sys.argv[2]
text = open(src, encoding="utf-8").read()

OLD_FILL = "                forms[row] := (cast: (@) form)\n"
NEW_FILL = (
    "                copy :@char (cast: (@char) Memory\\count_size\\allocate(size + 1U 1U))\n"
    "                if: copy = 0\n"
    "                    return: 1\n"
    "                Memory\\destination_source_count\\copy(copy form size)\n"
    "                copy[size] := 0\n"
    "                forms[row] := (cast: (@) copy)\n"
)
OLD_FREE = "            Memory\\address\\free(stats)\n            Memory\\address\\free(forms)\n"
NEW_FREE = (
    "            row := 0U\n"
    "            while: row < stats[15]\n"
    "                Memory\\address\\free(forms[row])\n"
    "                row := row + 1U\n"
    "            Memory\\address\\free(stats)\n"
    "            Memory\\address\\free(forms)\n"
)

for old in (OLD_FILL, OLD_FREE):
    n = text.count(old)
    if n != 1:
        sys.exit("refused: %r occurs %d times, expected 1" % (old[:60], n))
text = text.replace(OLD_FILL, NEW_FILL).replace(OLD_FREE, NEW_FREE)
open(dst, "w", encoding="utf-8").write(text)
print("written", dst, "; lines", text.count("\n"))
