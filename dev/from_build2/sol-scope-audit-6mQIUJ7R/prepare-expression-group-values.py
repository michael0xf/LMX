from pathlib import Path

job = Path(__file__).resolve().parent
relative = Path("src/l2src/lmx_graph_run.lm2")
source = (job / "overlay-model-head-admission" / relative).read_text(encoding="utf-8")


def change(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return text.replace(old, new)


start = source.index("# A bare int name reads the current working value")
source = source[:start] + """# A numeric receiver obtains one value from the linked Structure. The common
# grouper reads its own fields and scope before the enclosing operation resumes.
fn: lmx_graph_number_from_group (c.LmxGraph@: g; c.Lmx@: source; int@: out) int
    c.LmxWalkValue: value
    int: matched 0
    if: c.lmx_graph_kind(g, source) != 4 || c.lmx_graph_dense_array(g, source) != 0 || c.lmx_graph_method(g, source) != 0
        return: 4
    c.lmx_walk_value_clear(@ value)
    return: lmx_graph_consume_stream(g, source, source, 0U, c.lmx_graph_count(source), source, @ value, 0, out, @ matched)
end: lmx_graph_number_from_group

""" + source[start:]
start = source.index("fn: lmx_graph_named_int ")
end = source.index("end: lmx_graph_named_int", start)
read = source[start:end]
for spaces in (12, 8):
    indent = " " * spaces
    read = change(read,
        indent + "if: leaf_value\\kind != c.LMX_WALK_VALUE_NUMBER\n" + indent + "    return: 4\n",
        indent + "if: leaf_value\\kind != c.LMX_WALK_VALUE_NUMBER\n"
        + indent + "    if: c.lmx_type_base(leaf_value\\type) = c.LMX_TYPE_LMX\n"
        + indent + "        return: lmx_graph_result_int(g, @ leaf_value, out)\n"
        + indent + "    return: 4\n")
read = change(read, "    return: c.lmx_graph_value_int(g, value, out)\n", "    if: c.lmx_graph_kind(g, value) = 4\n        return: lmx_graph_number_from_group(g, (cast: (c.Lmx@) value), out)\n    return: c.lmx_graph_value_int(g, value, out)\n")
source = source[:start] + read + source[end:]
source = change(source,
    "    if: value\\kind != c.LMX_WALK_VALUE_NUMBER || c.lmx_type_base(value\\type) != c.LMX_TYPE_INT\n        return: 4\n    out[0] := value\\number\n",
    "    if: value\\kind = c.LMX_WALK_VALUE_REFERENCE && c.lmx_type_base(value\\type) = c.LMX_TYPE_LMX\n"
    "        return: lmx_graph_number_from_group(g, (cast: (c.Lmx@) value\\ref), out)\n"
    "    if: value\\kind != c.LMX_WALK_VALUE_NUMBER || c.lmx_type_base(value\\type) != c.LMX_TYPE_INT\n"
    "        return: 4\n"
    "    out[0] := value\\number\n")
(job / "overlay-expression-group-values" / relative).write_text(source, encoding="utf-8", newline="\n")
