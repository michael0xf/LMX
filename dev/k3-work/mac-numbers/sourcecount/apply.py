"""How many sources `copy` and `merge` take, said on both roads (234; opus, 29 December; found by haiku).

The book: «`copy` takes one, `merge` at least two» (LMX_semantics :1220, :2532); an empty group counts as a source, `merge(@S ())`. The
translator refused a wrong count only where something was written, so `copy()` and `merge()` passed it; the interpreter took every wrong
count to the ordinary call and said nothing. Both now refuse with the same words. A method or a Structure of the program that bears the
name is what it was. `import` with no source (`import:` alone) passed both roads in silence: it is
refused too; nowhere in the project is it written so.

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
text = text.replace(old, 'if: Walk\\lmx_text_to_int\\among(name "copy merge") != 0 && Walk\\state_name_to_ref_lmx\\structure(state name) = 0')
# the pass of types sent `copy()` to the call of a method («This word of the language is not written yet. copy»)
typed = 'if: label != 0 && Walk\\lmx_text_to_int\\among(label "copy merge") != 0 && Walk\\state_name_to_ref_lmx\\structure(state label) = 0 && length((cast: (@KernelLmx) slot@)) != 0U'
assert text.count(typed) == 1, text.count(typed)
walk.write_text(text.replace(typed, typed[:-len(' && length((cast: (@KernelLmx) slot@)) != 0U')]))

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

# `import:` with no source: nothing was asked of it, on either road
unit = kernel / "unit.lm2"
text = unit.read_text()
listed = 'label != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena label "import") != 0 && Unit\\arena_node_child_to_int_import\\directive(arena node child) != 0'
assert text.count(listed) == 1, text.count(listed)
at = text.index("\n", text.index(listed)) + 1
text = text[:at] + lines(28,
    'if: length(child) = 0U',
    '    empty_rule :@LowerText LowerOut\\to_ref_text\\new()',
    '    if: empty_rule = 0',
    '        return: 1',
    '    LowerOut\\text_word_to_int\\add(empty_rule "import takes at least one source")',
    '    empty_noted :int Unit\\arena_refused_text_node_to_int\\note(arena refused empty_rule node)',
    '    LowerOut\\text_to_int\\release(empty_rule)',
    '    if: empty_noted != 0',
    '        return: 1') + text[at:]
unit.write_text(text)
text = interp.read_text()
skipped = 'if: state\\frame != 0 && word != 0 && cell_kind = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "import") != 0'
assert text.count(skipped) == 1, text.count(skipped)
at = text.index("\n", text.index(skipped)) + 1
indent = text.index(skipped) - (text.rfind("\n", 0, text.index(skipped)) + 1)
text = text[:at] + lines(indent + 4,
    'if: length((cast: (@KernelLmx) slot@)) = 0U',
    '    return: Interpreter\\state_rule_to_int\\refuse(state "import takes at least one source")') + text[at:]
interp.write_text(text)
print("copy, merge and import refuse a wrong count of sources on both roads")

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
