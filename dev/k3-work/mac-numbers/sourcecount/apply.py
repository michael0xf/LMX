"""How many sources `copy` and `merge` take, said on both roads (234; opus, 29 December; found by haiku).

The book: «`copy` takes one, `merge` at least two» (LMX_semantics :1220, :2532); an empty group counts as a source, `merge(@S ())`. The
translator refused a wrong count only where something was written, so `copy()` and `merge()` passed it; the interpreter took every wrong
count to the ordinary call and said nothing. Both now refuse with the same words. A method or a Structure of the program that bears the
name is what it was. `import` (at least one) is not touched here: its form is asked first.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over 233M)
"""

import pathlib
import shutil
import sys

root = pathlib.Path(sys.argv[1])
kernel = root / "lmx-dev" / "kernel-3" / "kernel"


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


walk = kernel / "walk.lm2"
text = walk.read_text()
old = 'if: Walk\\lmx_text_to_int\\among(name "copy merge") != 0 && Walk\\state_name_to_ref_lmx\\structure(state name) = 0 && length(holder) != 0U'
assert text.count(old) == 1, text.count(old)
walk.write_text(text.replace(old, 'if: Walk\\lmx_text_to_int\\among(name "copy merge") != 0 && Walk\\state_name_to_ref_lmx\\structure(state name) = 0'))

interp = kernel / "interpreter.lm2"
text = interp.read_text()
head = 'if: ((Printer\\arena_name_word\\equals(arena word "copy") != 0 && length(holder) = 1U) || (Printer\\arena_name_word\\equals(arena word "merge") != 0 && length(holder) >= 2U)) && Interpreter\\state_name_to_ref_lmx\\modeled(state word) = 0'
assert text.count(head) == 1, text.count(head)
at = text.rfind("\n", 0, text.index(head)) + 1
indent = text.index(head) - at
text = text[:at] + lines(indent,
    'if: ((Printer\\arena_name_word\\equals(arena word "copy") != 0 && length(holder) != 1U) || (Printer\\arena_name_word\\equals(arena word "merge") != 0 && length(holder) < 2U)) && Interpreter\\state_name_to_ref_lmx\\modeled(state word) = 0',
    '    if: Printer\\arena_name_word\\equals(arena word "copy") != 0',
    '        return: Interpreter\\state_rule_to_int\\refuse(state "copy takes one source")',
    '    return: Interpreter\\state_rule_to_int\\refuse(state "merge takes at least two sources")') + text[at:]
interp.write_text(text)
print("copy and merge refuse a wrong count of sources on both roads")

here = pathlib.Path(__file__).resolve().parent
if (here / "ACCEPTANCE-ROWS.tsv").exists() and (root / "lmx-dev/kernel-3/tests").is_dir():
    shutil.copytree(here / "tests", root / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = root / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
