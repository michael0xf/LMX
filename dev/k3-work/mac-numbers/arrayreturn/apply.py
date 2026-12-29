"""`return:` of an Array result with written extents checks the returned Array (233; the fixed length of 12.1.3; found 29 December while writing `u@`).

The translator wrote `return: x` with no check: an Array of two elements left a method whose result is `[3]int` silently, on the
translated road only; the interpreter refused it by words. A shape known to differ is now refused at translation by the same words, and a
count known only when the program runs is checked before the result is returned: the implicit failure `interpreter`, which a `catch`
above may take.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel)
"""

import pathlib
import shutil
import sys

root = pathlib.Path(sys.argv[1])
walk = root / "lmx-dev" / "kernel-3" / "kernel" / "walk.lm2"
text = walk.read_text()


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


anchor = lines(28,
    "LowerOut\\text_count_to_int\\spaces(text indent)",
    'if: LowerOut\\text_word_to_int\\add(text "return: ") != 0',
    "    return: 2",
    "if: returned_name != 0")
assert text.count(anchor) == 1, text.count(anchor)

said = '"\\"interpreter: the Array does not take that shape: its written extents and the source\'s differ\\\\n\\""'
added = lines(28,
    "# the written extents of the result are asked of the returned Array (LMX_semantics 12.1.3), as an assignment asks them",
    "returned_admitted :int 0",
    "if: returned_name = 0",
    "    returned_admitted := Walk\\state_array_lengths_to_int\\admits(state result_listed Walk\\state_array_of_to_ref_lmx\\of(state inner) 0 0)",
    "if: returned_admitted = 1",
    '    return: Walk\\state_rule_to_int\\refuse(state "the Array does not take that shape: its written extents and the source\'s differ")',
    "size_t: result_product := 0U, result_unknown := 0U",
    "if: returned_admitted = 2 && Arrays\\arena_description_product_unknown\\read(arena result_listed @result_product @result_unknown) = 0 && result_unknown = 0U",
    "    state\\array_serial := state\\array_serial + 1U",
    "    checked_serial :size_t state\\array_serial",
    "    LowerOut\\text_count_to_int\\spaces(text indent)",
    '    if: LowerOut\\text_word_to_int\\add(text "lm_result") != 0 || LowerOut\\text_number_to_int\\write(text checked_serial) != 0 || LowerOut\\text_word_to_int\\add(text " :@KernelLmx ") != 0',
    "        return: 2",
    "    checked_part :int Walk\\state_slot_indent_text_to_int\\expression(state inner indent text)",
    "    if: checked_part != 0",
    "        return: checked_part",
    "    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0 || LowerOut\\text_count_to_int\\spaces(text indent) != 0",
    "        return: 2",
    '    if: LowerOut\\text_word_to_int\\add(text "if: lm_result") != 0 || LowerOut\\text_number_to_int\\write(text checked_serial) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\length != ") != 0',
    "        return: 2",
    "    if: LowerOut\\text_number_to_int\\write(text result_product) != 0 || LowerOut\\text_word_to_int\\add(text \"U\\n\") != 0",
    "        return: 2",
    "    guarding :@KernelLmx Walk\\state_covering_to_ref_lmx\\taker(state)",
    "    if: guarding != 0",
    "        if: Walk\\state_taker_indent_text_to_int\\jumped(state guarding indent + 4U text) != 0",
    "            return: 2",
    "    else:",
    "        said_short :int Walk\\state_failing_text_to_int\\opened(state indent + 4U text)",
    "        if: said_short = 0 && (LowerOut\\text_word_to_int\\add(text " + said + ") != 0)",
    "            said_short := 2",
    "        if: said_short = 0",
    "            said_short := Walk\\state_failing_text_to_int\\closed(state indent + 4U text)",
    "        if: said_short != 0",
    "            return: said_short",
    "    LowerOut\\text_count_to_int\\spaces(text indent)",
    '    if: LowerOut\\text_word_to_int\\add(text "return: lm_result") != 0 || LowerOut\\text_number_to_int\\write(text checked_serial) != 0 || LowerOut\\text_char_to_int\\put(text \'\\n\') != 0',
    "        return: 2",
    "    return: 0")
text = text.replace(anchor, added + anchor)
walk.write_text(text)
print("return: of an Array checks the written extents of the result")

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
