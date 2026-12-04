from pathlib import Path

job = Path(__file__).resolve().parent
relative = Path("src/l2src/lmx_graph_run.lm2")
source = (job / "overlay-admission-combined" / relative).read_text(encoding="utf-8")


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return text.replace(old, new)


start = source.index("fn: lmx_graph_written_reference_check ")
end = source.index("end: lmx_graph_written_reference_check", start)
check = source[start:end]
first = check.index("    @: declaration void")
last = check.index("    @: model void 0\n", first)
check = check[:first] + """    @: declaration void c.lmx_graph_binding_leaf(g, raw)
    @: model_operand void 0
    @: value_operand void 0
    if: c.lmx_graph_type_form(g, declaration) = 3
        # A written @Model receives an address by its TypeRef at execution.
        # Before emission only a direct, passive address proves a candidate.
        if: body = 0
            return: 0
        c.Lmx@: pieces (cast: (c.Lmx@) c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 0U))
        c.Lmx@: actuals (cast: (c.Lmx@) c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 2U))
        if: c.lmx_graph_count(pieces) != 2U || c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, pieces, 0U)) != state\\w_at || c.lmx_graph_count(actuals) != 2U
            return: 0
        model_operand := c.lmx_graph_get_in(g, pieces, 1U)
        c.Lmx@: address (cast: (c.Lmx@) lmx_graph_ungroup(g, c.lmx_graph_get_in(g, actuals, 1U)))
        if: c.lmx_graph_kind(g, address) != 4 || c.lmx_graph_name_of(g, address) != 0 || c.lmx_graph_count(address) != 2U || c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, address, 0U)) != state\\w_at
            return: 0
        value_operand := c.lmx_graph_get_in(g, address, 1U)
    else:
        if: c.lmx_graph_kind(g, declaration) != 4 || c.lmx_graph_name_of(g, declaration) != state\\w_at || c.lmx_graph_count((cast: (c.Lmx@) declaration)) != 3U
            return: 0
        char@: name c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 0U))
        if: name = 0 || lmx_graph_language_word(state, name) != 0
            return: 0
        model_operand := c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 1U)
        value_operand := c.lmx_graph_get_in(g, (cast: (c.Lmx@) declaration), 2U)
    ---
""" + check[last:]
source = source[:start] + check + source[end:]

start = source.index("# A declaration of a pointer TYPE composed at the reach")
source = source[:start] + """# A depth-one model pointer describes a Structure interface by its model.
fn: lmx_graph_pointer_model (c.LmxGraph@: g; c.Lmx@: reference) c.Lmx@
    c.LmxArena@: arena (cast: (c.LmxArena@) g\\arena)
    c.Lmx@: element 0
    c.Lmx@: model 0
    int: ctor 0
    size_t: depth 0U
    if: c.lmx_types_level(arena, reference, @ ctor, @ depth, 0, @ element) = 0 || ctor != c.LMX_TYPE_CTOR_POINTER || depth != 1U
        return: 0
    if: c.lmx_types_level(arena, element, @ ctor, 0, 0, @ model) = 0 || ctor != c.LMX_TYPE_CTOR_MODEL
        return: 0
    return: model
end: lmx_graph_pointer_model

""" + source[start:]
start = source.index("fn: lmx_graph_pointer_declared ")
end = source.index("end: lmx_graph_pointer_declared", start)
place = replace_once(source[start:end],
    "    status := c.lmx_graph_leaf_with_value(g, reference, @ walked, @ fresh)\n",
    """    c.Lmx@: required lmx_graph_pointer_model(g, reference)
    c.Lmx@: offered 0
    if: required != 0 && walked\\present != 0 && walked\\kind = c.LMX_WALK_VALUE_REFERENCE && walked\\ref != 0
        offered := lmx_graph_pointer_model(g, (cast: (c.Lmx@) walked\\source_type))
    ---
    if: offered != 0 && offered != required
        # The source TypeRef supplies the interface. Its payload stays the same
        # address, and the receiving leaf keeps its declared TypeRef.
        int: answer c.LMX_IMPLEMENTS_UNKNOWN
        status := lmx_graph_source_interface(g, offered, required, @ answer)
        if: status != c.LMX_WALK_OK || answer != c.LMX_IMPLEMENTS_YES
            return: 4
        fresh := c.lmx_graph_pointer_holding(g, reference, walked\\ref)
        if: fresh = 0
            return: 3
        ---
    else:
        status := c.lmx_graph_leaf_with_value(g, reference, @ walked, @ fresh)
    ---
""")
# The interface query returns LMX_WALK_OK, so it joins the ordinary success path.
source = source[:start] + place + source[end:]
output = job / "overlay-model-head-admission" / relative
output.write_text(source, encoding="utf-8", newline="\n")
