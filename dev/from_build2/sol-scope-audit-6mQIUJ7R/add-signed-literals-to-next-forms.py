"""Recover signed literal admission after reading the operator as its own token."""
from pathlib import Path

job=Path(__file__).resolve().parent
name=Path("src/l2src/l2_graph_build.lm2")
base=job/"overlay-next-expression-forms"
overlay=job/"overlay-next-expression-forms-signed"
data=(base/name).read_text(encoding="utf-8")


def replace(old,new):
    global data
    if data.count(old)!=1:
        raise ValueError(f"Expected one occurrence of {old!r}")
    data=data.replace(old,new)


replace("# A decimal ordinal keeps its literal WORD.", """fn: lm_graph_literal_sign (c.LmP0Field@: field) int
    if: lm_graph_build_atom_is(field, 45) != 0
        return: -1
    if: lm_graph_build_atom_is(field, 43) != 0
        return: 1
    return: 0
end: lm_graph_literal_sign

# A value written as one literal or one prefix sign applied to a literal.
# The sign is an operation in P0. A separator would end its own expression.
fn: lm_graph_literal_fields (c.LmP0Field@: first; size_t: count; int@: sign) c.LmP0Text@
    c.LmP0Field@: field first
    c.LmP0Node@: item 0
    sign[0] := 0
    if: first = 0 || (count != 1U && count != 2U)
        return: 0
    if: count = 2U
        sign[0] := lm_graph_literal_sign(first)
        item := lm_graph_p0_value(first)
        if: sign[0] = 0 || (item\\flags & c.LM_P0_NODE_SEPARATOR_AFTER) != 0U
            return: 0
        field := lm_graph_next_active(lm_graph_p0_next(first))
    ---
    if: field = 0
        return: 0
    item := lm_graph_p0_value(field)
    if: item\\kind != c.LM_P0_NODE_ATOM
        return: 0
    return: lm_graph_p0_atom(item)
end: lm_graph_literal_fields

fn: lm_graph_read_scalar_fields (c.LmP0Field@: first; size_t: count; c.LmxScalarLiteral@: literal) int
    int: sign 0
    c.LmP0Text@: written lm_graph_literal_fields(first, count, @ sign)
    int: status 0
    if: written = 0
        return: 2
    status := c.lmx_graph_literal_read(lm_graph_p0_data(written), lm_graph_p0_length(written), literal)
    if: status != 0
        return: status
    if: sign != 0 && literal\\kind = 3
        return: 2
    if: sign < 0
        literal\\negative := (cast: (int) (literal\\negative = 0))
    return: 0
end: lm_graph_read_scalar_fields

fn: lm_graph_read_int_fields (c.LmP0Field@: first; size_t: count; int@: out) int
    int: sign 0
    c.LmP0Text@: written lm_graph_literal_fields(first, count, @ sign)
    if: lm_graph_int_literal(written, out) = 0
        return: 0
    if: sign < 0
        out[0] := 0 - out[0]
    return: 1
end: lm_graph_read_int_fields

# A decimal ordinal keeps its literal WORD.""")
replace("""fn: lm_graph_build_leaf (c.LmxGraph@: g; c.LmP0Frame@: fr; char@: head; @@: out) int
    c.LmP0Field@: f1 0
    c.LmP0Field@: f2 0
    c.LmP0Text@: name 0
    c.LmP0Text@: written 0""", """fn: lm_graph_build_leaf (c.LmxGraph@: g; c.LmP0Frame@: fr; char@: head; @@: out) int
    c.LmP0Field@: f1 0
    c.LmP0Field@: f2 0
    c.LmP0Text@: name 0""")
a=data.index("fn: lm_graph_build_leaf ")
b=data.index("end: lm_graph_build_leaf",a)
leaf=data[a:b]
old="""    if: n < 1U || n > 2U || f1 = 0 || f1\\value\\kind != c.LM_P0_NODE_ATOM
        return: 0"""
new="""    if: n < 1U || n > 3U || f1 = 0 || f1\\value\\kind != c.LM_P0_NODE_ATOM || lm_graph_literal_sign(f1) != 0
        return: 0"""
assert leaf.count(old)==1
leaf=leaf.replace(old,new)
a1=leaf.index("    if: n = 2U")
b1=leaf.index("    status := c.lmx_graph_leaf_write",a1)
leaf=leaf[:a1]+"""    if: n > 1U
        f2 := lm_graph_next_active(lm_graph_p0_next(f1))
        if: f2 = 0
            return: 0
        if: n != 2U || lm_graph_nil_item(lm_graph_p0_value(f2)) = 0
            status := lm_graph_read_scalar_fields(f2, n - 1U, @ literal)
            if: status = 1
                return: 2
            if: status = 2
                return: 0
            if: status != 0
                return: 1
            given := @ literal
        ---
    ---
"""+leaf[b1:]
data=data[:a]+leaf+data[b:]
replace("""    if: item\\kind != c.LM_P0_NODE_ATOM || lm_graph_int_literal(lm_graph_p0_atom(item), @ v) != 0
        return: 0
    return: 1
end: lm_graph_declaring""",
        """    if: item\\kind != c.LM_P0_NODE_ATOM || lm_graph_literal_sign(first) != 0 || lm_graph_int_literal(lm_graph_p0_atom(item), @ v) != 0
        return: 0
    return: 1
end: lm_graph_declaring""")
replace("""        if: head = state\\w_int && lm_graph_count_active(lm_graph_p0_body(frame)) = 1U
            literal := lm_graph_next_active(lm_graph_p0_first(lm_graph_p0_body(frame)))
            if: literal != 0 && literal\\value\\kind = c.LM_P0_NODE_ATOM && lm_graph_int_literal(lm_graph_p0_atom(lm_graph_p0_value(literal)), @ number) != 0""",
        """        if: head = state\\w_int
            literal := lm_graph_next_active(lm_graph_p0_first(lm_graph_p0_body(frame)))
            if: lm_graph_read_int_fields(literal, lm_graph_count_active(lm_graph_p0_body(frame)), @ number) != 0""")
replace(
    "fn: lm_graph_build_pointer (c.LmxGraph@: g; c.Lmx@: description; c.LmP0Text@: name; c.LmP0Node@: item; @@: out) int\n    c.LmP0Text@: written 0",
    "fn: lm_graph_build_pointer (c.LmxGraph@: g; c.Lmx@: description; c.LmP0Text@: name; c.LmP0Field@: first; size_t: count; @@: out) int")
replace(
    """    if: item != 0 && lm_graph_nil_item(item) = 0
        if: item\\kind != c.LM_P0_NODE_ATOM
            return: 0
        written := lm_graph_p0_atom(item)
        status := c.lmx_graph_literal_read(lm_graph_p0_data(written), lm_graph_p0_length(written), @ literal)""",
    """    if: first != 0 && (count != 1U || lm_graph_nil_item(lm_graph_p0_value(first)) = 0)
        status := lm_graph_read_scalar_fields(first, count, @ literal)""")
s=data.index("fn: lm_graph_build_place ")
e=data.index("end: lm_graph_build_place",s)
place=data[s:e]
place=place.replace("    c.LmP0Node@: item 0\n","").replace("n > 2U","n > 3U").replace("if: n = 2U","if: n > 1U")
old="""        if: f2 = 0
            return: 0
        item := lm_graph_p0_value(f2)
    return: lm_graph_build_pointer(g, c.lmx_types_pointer_of(g\\arena, 0, 1U), lm_graph_p0_atom(lm_graph_p0_value(f1)), item, out)"""
new="""    ---
    c.Lmx@: description c.lmx_types_pointer_of(g\\arena, 0, 1U)
    c.LmP0Text@: name lm_graph_p0_atom(lm_graph_p0_value(f1))
    return: lm_graph_build_pointer(g, description, name, f2, n - 1U, out)"""
assert place.count(old)==1
place=place.replace(old,new)
data=data[:s]+place+data[e:]
replace(
    """        if: field = 0 || lm_graph_next_active(lm_graph_p0_next(field)) = 0
            rejected := lm_graph_build_pointer(g, reference, name, item, out)
            if: rejected != 0 || out[0] != 0
                return: rejected
            ---
        ---""",
    """        size_t: count lm_graph_count_active(lm_graph_p0_body(frame))
        rejected := lm_graph_build_pointer(g, reference, name, field, count - 1U, out)
        if: rejected != 0 || out[0] != 0
            return: rejected
        ---""")

target=overlay/name
target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(data,encoding="utf-8",newline="\n")

