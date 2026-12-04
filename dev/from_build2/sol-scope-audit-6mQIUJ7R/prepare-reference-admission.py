from pathlib import Path

root = Path(__file__).resolve().parent
relative = Path("src/l2src/lmx_graph_run.lm2")
source = (root / "overlay-selected-emission" / relative).read_text(encoding="utf-8")


def replace_once(section, old, new):
    if section.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return section.replace(old, new)


root_fn = "fn: lmx_graph_construct_field "
start = source.index(root_fn)
end = source.index("end: lmx_graph_construct_field", start)
construct = source[start:end]
construct = replace_once(construct, "    @: model void 0\n", "")
construct = replace_once(construct, "    int: answer c.LMX_IMPLEMENTS_UNKNOWN\n    int: status\n", "")
construct = replace_once(construct, "    if: count != 2U && count != 3U\n", "    if: count != 2U\n")
first = construct.index("    if: count = 3U\n")
last = construct.index("    if: c.lmx_graph_kind(g, c.lmx_graph_target(g, value))", first)
source = source[:start] + construct[:first] + construct[last:] + source[end:]

start = source.index("# One reference source field.")
query = """# Test a written interface against the selected graph. Unready values keep their
# ordinary receiver, which can evaluate them when they are needed.
fn: lmx_graph_written_reference_check (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: body; @: raw) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    @: declaration void c.lmx_graph_binding_leaf(g, raw)
    if: c.lmx_graph_kind(g, declaration) != 4 || c.lmx_graph_name_of(g, declaration) != state\\w_at || c.lmx_graph_count((cast: (c.Lmx@) declaration)) != 3U
        return: 0
    @: model_operand void c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 1U)
    @: value_operand void c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 2U)
    @: model void 0
    @: value void 0
    if: body != 0
        if: lmx_graph_call_unchanged(g, body, (cast: (c.Lmx@) raw), 0) = 0
            return: 0
        model := lmx_graph_call_written_head(g, body, (cast: (c.Lmx@) raw), model_operand, 1)
        value := lmx_graph_call_written_head(g, body, (cast: (c.Lmx@) raw), value_operand, 1)
    else:
        model := c.lmx_graph_target(g, lmx_graph_ready_path(g, scope, model_operand))
        value := c.lmx_graph_target(g, lmx_graph_ready_path(g, scope, value_operand))
    ---
    if: c.lmx_graph_kind(g, model) != 4 || c.lmx_graph_kind(g, value) != 4
        return: 0
    int: answer c.LMX_IMPLEMENTS_UNKNOWN
    int: status lmx_graph_source_interface(g, (cast: (c.Lmx@) value), (cast: (c.Lmx@) model), @ answer)
    if: status != c.LMX_WALK_OK || answer = c.LMX_IMPLEMENTS_NO
        return: 4
    return: 0
end: lmx_graph_written_reference_check

"""
source = source[:start] + query + source[start:]
source = replace_once(source,
    "        current := statements[at]\n        at := at + 1U\n        head := c.lmx_graph_name_of(g, (cast: (@) current))\n",
    "        current := statements[at]\n        at := at + 1U\n        if: entry_graph != 0\n            status := lmx_graph_written_reference_check(g, 0, body, (cast: (@) current))\n            if: status != 0\n                break\n            ---\n        ---\n        head := c.lmx_graph_name_of(g, (cast: (@) current))\n")
source = replace_once(source,
    "        raw := c.lmx_graph_get_in(g, body, i)\n        # `required:` over names first:",
    "        raw := c.lmx_graph_get_in(g, body, i)\n        status := lmx_graph_written_reference_check(g, code, 0, raw)\n        if: status != 0\n            return: status\n        # `required:` over names first:")

output = root / "overlay-reference-admission-probe" / relative
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(source, encoding="utf-8", newline="\n")
