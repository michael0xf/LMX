from pathlib import Path

root = Path(__file__).resolve().parent
path = Path("src/l2src/lmx_graph_run.lm2")
typed = (root / "overlay-reference-admission-probe" / path).read_text(encoding="utf-8")
output = root / "overlay-admission-combined" / path
source = output.read_text(encoding="utf-8")


def change(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return text.replace(old, new)


start = source.index("# One reference source field.")
end = source.index("# An explicit new-graph construction", start)
typed_start = typed.index("# Test a written interface against the selected graph.")
typed_end = typed.index("# An explicit new-graph construction", typed_start)
reference = typed[typed_start:typed_end]
reference = change(reference,
    "    @: model_operand void c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 1U)\n",
    "    char@: name c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 0U))\n"
    "    if: name = 0 || lmx_graph_language_word(state, name) != 0\n"
    "        return: 0\n"
    "    @: model_operand void c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 1U)\n")
source = source[:start] + reference + source[end:]
source = change(source,
    "        current := statements[at]\n        at := at + 1U\n        head := c.lmx_graph_name_of(g, (cast: (@) current))\n",
    "        current := statements[at]\n        at := at + 1U\n        if: entry_graph != 0\n"
    "            status := lmx_graph_written_reference_check(g, 0, body, (cast: (@) current))\n"
    "            if: status != 0\n"
    "                break\n"
    "            ---\n"
    "        ---\n"
    "        head := c.lmx_graph_name_of(g, (cast: (@) current))\n")
source = change(source,
    "        # s5: a type_form-3 carrier (computed head) or a declaration record is a\n",
    "        status := lmx_graph_written_reference_check(g, code, 0, raw)\n"
    "        if: status != 0\n"
    "            return: status\n"
    "        # s5: a type_form-3 carrier (computed head) or a declaration record is a\n")
start = source.index("fn: lmx_graph_block_declaration ")
end = source.index("# The record of the place selected", start)
func = change(source[start:end], "    if: c.lmx_graph_type_form(g, raw) = 3\n",
    "    if: declared != 0\n"
    "        status := lmx_graph_written_reference_check(g, code, 0, raw)\n"
    "        if: status != 0\n"
    "            return: status\n"
    "        ---\n"
    "    ---\n"
    "    if: c.lmx_graph_type_form(g, raw) = 3\n")
source = source[:start] + func + source[end:]
output.write_text(source, encoding="utf-8", newline="\n")
