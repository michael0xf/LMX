from pathlib import Path

job = Path(__file__).resolve().parent
base = job / "tree-expression-group-values"
overlay = job / "overlay-parser-and-groups-typed"


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return text.replace(old, new)


def write(path, text):
    target = overlay / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")


graph_path = Path("src/l2src/l2_graph_build.lm2")
graph = (base / graph_path).read_text(encoding="utf-8")
precedence = "# boundary is 1 for a P0 separator and 2 for a closed short frame on a new line."
graph = replace(
    graph, precedence,
    """# A compact signed atom at an infix boundary supplies the operator and then
# its magnitude. The right operand keeps the original field's separators and
# tail; this stack view does not modify the P0 tree.
fn: lm_graph_build_signed_rhs (c.LmxGraph@: g; c.Lmx@: scope; c.LmP0Field@@: cursor; int: least; int@: boundary; int: described; @@: out) int
    c.LmP0Field@: original cursor[0]
    c.LmP0Node@: node lm_graph_p0_value(original)
    c.LmP0Text@: token lm_graph_p0_atom(node)
    c.LmP0Field: field
    c.LmP0Node: operand
    c.LmP0NodeAs: payload
    c.LmP0Text: magnitude
    c.LmP0Span: span
    c.memcpy((cast: (@) (@ operand)), (cast: (@) node), c.sizeof(c.LmP0Node))
    c.memcpy((cast: (@) (@ span)), (cast: (@) node\\span), c.sizeof(c.LmP0Span))
    c.memset((cast: (@) (@ payload)), 0, c.sizeof(c.LmP0NodeAs))
    span\\offset := span\\offset + 1U
    span\\column := span\\column + 1U
    span\\length := span\\length - 1U
    magnitude\\data := lm_graph_p0_data(token) + 1U
    magnitude\\length := lm_graph_p0_length(token) - 1U
    payload\\atom := @ magnitude
    operand\\span := @ span
    operand\\as := @ payload
    field\\value := @ operand
    field\\next := lm_graph_p0_next(original)
    cursor[0] := @ field
    return: lm_graph_build_expression(g, scope, cursor, least, boundary, described, out)
end: lm_graph_build_signed_rhs

""" + precedence,
)
start = graph.index("fn: lm_graph_build_expression ")
end = graph.index("end: lm_graph_build_expression", start)
body = graph[start:end]
body = replace(
    body,
    """        token := lm_graph_p0_atom(nd)
        word := c.lmx_graph_intern(lm_graph_p0_data(token), lm_graph_p0_length(token))
        # The index of a Structure""",
    """        token := lm_graph_p0_atom(nd)
        const: (char@: spelling lm_graph_p0_data(token))
        size_t: op_size lm_graph_p0_length(token)
        int: signed_rhs 0
        if: op_size > 1U && (spelling[0] = '+' || spelling[0] = '-') && spelling[1] >= '0' && spelling[1] <= '9'
            signed_rhs := 1
            op_size := 1U
        ---
        word := c.lmx_graph_intern(spelling, op_size)
        # The index of a Structure""",
)
body = replace(
    body,
    """        if: (nd\\flags & c.LM_P0_NODE_SEPARATOR_AFTER) != 0U
            return: 2
        cursor[0] := lm_graph_next_active(lm_graph_p0_next(item))
        status := lm_graph_build_expression(g, scope, cursor, rhs_min, boundary, described, @ right)
        if: status != 0
            return: status
        expression := c.lmx_graph_lmx(g, 0, 3U)
        operator := c.lmx_graph_word(g, lm_graph_p0_data(token), lm_graph_p0_length(token))""",
    """        if: signed_rhs != 0
            status := lm_graph_build_signed_rhs(g, scope, cursor, rhs_min, boundary, described, @ right)
        else:
            if: (nd\\flags & c.LM_P0_NODE_SEPARATOR_AFTER) != 0U
                return: 2
            cursor[0] := lm_graph_next_active(lm_graph_p0_next(item))
            status := lm_graph_build_expression(g, scope, cursor, rhs_min, boundary, described, @ right)
        ---
        if: status != 0
            return: status
        expression := c.lmx_graph_lmx(g, 0, 3U)
        operator := c.lmx_graph_word(g, spelling, op_size)""",
)
# The parser emits operator tokens before graph construction.

runtime_path = Path("src/l2src/lmx_graph_run.lm2")
runtime = (base / runtime_path).read_text(encoding="utf-8")
runtime = replace(
    runtime,
    """    int: matched 0
    if: c.lmx_graph_kind(g, source) != 4 || c.lmx_graph_dense_array(g, source) != 0 || c.lmx_graph_method(g, source) != 0
        return: 4
    c.lmx_walk_value_clear(@ value)
    return: lmx_graph_consume_stream(g, source, source, 0U, c.lmx_graph_count(source), source, @ value, 0, out, @ matched)
end: lmx_graph_number_from_group""",
    """    c.LmxGraphGroupDemand: demand
    c.LmxGraphGroupDemand@: earlier (cast: (c.LmxGraphGroupDemand@) g\\group_demand)
    c.LmxActivation@: active c.lmx_activation_stand((cast: (c.LmxActivation@) g\\arena\\activation))
    int: matched 0
    int: status 0
    if: c.lmx_graph_kind(g, source) != 4 || c.lmx_graph_dense_array(g, source) != 0 || c.lmx_graph_method(g, source) != 0
        return: 4
    while: earlier != 0
        if: earlier\\source = source && earlier\\activation = active
            return: 4
        earlier := (cast: (c.LmxGraphGroupDemand@) earlier\\prior)
    ---
    demand\\source := source
    demand\\activation := active
    demand\\prior := g\\group_demand
    g\\group_demand := (cast: (@) (@ demand))
    c.lmx_walk_value_clear(@ value)
    status := lmx_graph_consume_stream(g, source, source, 0U, c.lmx_graph_count(source), source, @ value, 0, out, @ matched)
    g\\group_demand := demand\\prior
    return: status
end: lmx_graph_number_from_group""",
)
runtime = replace(
    runtime,
    """        if: lmx_graph_scalar_pool(g, (cast: (@) row\\cell)) != 0 || lmx_graph_own_kind(g, (cast: (@) row\\cell)) != 1
            return: 4
        out[0] := row\\number
        return: 0
    if: value = 0""",
    """        if: c.lmx_graph_kind(g, (cast: (@) row\\cell)) = 4
            return: lmx_graph_number_from_group(g, (cast: (c.Lmx@) row\\cell), out)
        if: lmx_graph_scalar_pool(g, (cast: (@) row\\cell)) != 0 || lmx_graph_own_kind(g, (cast: (@) row\\cell)) != 1
            return: 4
        out[0] := row\\number
        return: 0
    if: value = 0""",
)
runtime = replace(
    runtime,
    """# A preserved written group is data unless its root is an operator expression.""",
    """# Extra anonymous parentheses in Expression enclose the same data group.
# This selects the existing inner group and preserves its fields and parent.
fn: lmx_graph_expression_group (c.LmxGraph@: g; c.Lmx@: scope; @: raw) @
    @: inner void lmx_graph_ungroup(g, raw)
    if: inner != raw && c.lmx_graph_kind(g, inner) = 4 && c.lmx_graph_name_of(g, inner) = 0 && lmx_graph_group_expression(g, scope, inner) = 0 && c.lmx_graph_application_parts(g, inner, 0, 0, 0) = 0
        return: inner
    return: raw
end: lmx_graph_expression_group

# A preserved written group is data unless its root is an operator expression.""",
)
runtime = replace(
    runtime,
    """        return: lmx_graph_copy_group(g, scope, (cast: (c.Lmx@) raw), 0, out)
    return: lmx_graph_eval_value(g, scope, raw, out)

fn: lmx_graph_data_contract""",
    """        @: group void lmx_graph_expression_group(g, scope, raw)
        return: lmx_graph_copy_group(g, scope, (cast: (c.Lmx@) group), 0, out)
    return: lmx_graph_eval_value(g, scope, raw, out)

fn: lmx_graph_data_contract""",
)
runtime = replace(
    runtime,
    """    if: contract = 2 && lmx_graph_written_group(g, raw) != 0
        status := c.lmx_walk_value_cell(g\\arena, raw, out)""",
    """    if: contract = 2 && lmx_graph_written_group(g, raw) != 0
        form := lmx_graph_expression_group(g, scope, raw)
        status := c.lmx_walk_value_cell(g\\arena, form, out)""",
)
runtime = replace(
    runtime,
    """    c.Lmx@: expression 0
    @: value void raw
    char@: word 0
    c.LmxWalkValue: result""",
    """    c.Lmx@: expression 0
    @: value void lmx_graph_expression_group(g, scope, raw)
    char@: word 0
    c.LmxWalkValue: result""",
)
runtime = replace(
    runtime,
    """    size_t: count 0U
    int: kind (cast: (int) c.lmx_graph_kind(g, raw))
    int: number 0
    ullong: index_magnitude""",
    """    size_t: count 0U
    int: kind (cast: (int) c.lmx_graph_kind(g, value))
    int: number 0
    ullong: index_magnitude""",
)
runtime = replace(
    runtime,
    """    if: out = 0
        return: 2
    int: grouped 0
    if: lmx_graph_composition_field(g, raw) = 1""",
    """    if: out = 0
        return: 2
    raw := value
    int: grouped 0
    if: lmx_graph_composition_field(g, raw) = 1""",
)
runtime = replace(
    runtime,
    """                place[0] := raw
            else:
                status := lmx_graph_eval_value(g, scope, raw, place)""",
    """                place[0] := lmx_graph_expression_group(g, scope, raw)
            else:
                status := lmx_graph_eval_value(g, scope, raw, place)""",
)
write(runtime_path, runtime)

tools_path = Path("tools/build.lm2")
tool = (base / tools_path).read_text(encoding="utf-8")
tool = replace(
    tool,
    r"    @: void received_data\nend: LmxGraph\n",
    r"    @: void received_data\n    # Active numerical demands on LMX groups, restored on return.\n    @: void group_demand\nend: LmxGraph\n\nstruct: LmxGraphGroupDemand\n    @: Lmx source\n    @: LmxActivation activation\n    @: void prior\nend: LmxGraphGroupDemand\n",
)
write(tools_path, tool)

scanner_path = Path("src/l2src/p0_scan.lm2")
scanner = (base / scanner_path).read_text(encoding="utf-8")
scanner = replace(
    scanner,
    """    if: i < end_index && (text[i] = '+' || text[i] = '-')
        if: i + 1U < end_index && c.lm_p0_is_decimal_digit(text[i + 1U])
            i := i + 1U
        else:
            out_end[0] := start
            return: 0
        ---
""",
    "",
)
scanner = replace(scanner, "; int: allow_signed_number) size_t", ") size_t")
scanner = replace(
    scanner,
    """    if: c.lm_p0_is_decimal_digit(text[start]) || (allow_signed_number && start + 1U < end_index && (text[start] = '+' || text[start] = '-') && c.lm_p0_is_decimal_digit(text[start + 1U]))
""",
    """    # A leading sign is an operator. Only an exponent consumes its own sign.
    if: c.lm_p0_is_decimal_digit(text[start])
""",
)
scanner = replace(
    scanner,
    """    if: text[start] = 45 && text[start + 1U] = 45
        best := 2U
""",
    """    if: text[start] = 45 && (text[start + 1U] = 45 || text[start + 1U] = 62)
        best := 2U
""",
)
write(scanner_path, scanner)

parser_path = Path("src/l2src/p0_parser.lm2")
parser = (base / parser_path).read_text(encoding="utf-8")
parser = parser.replace("; int: allow_signed_number;", ";")
parser = parser.replace(", allow_signed_number", "").replace(", allow_signed)", ")")
parser = "\n".join(
    line for line in parser.split("\n")
    if not line.lstrip().startswith(("int: allow_signed", "allow_signed"))
)
for call in (
    "lm_p0_scan_compact_atom_piece(text, byte_count, index, 0)",
    "lm_p0_scan_compact_atom_piece(text, byte_count, i + 1U, 0)",
):
    parser = parser.replace(call, call.removesuffix(", 0)") + ")")
if "allow_signed" in parser:
    raise ValueError("Stale signed-number argument")
write(parser_path, parser)
