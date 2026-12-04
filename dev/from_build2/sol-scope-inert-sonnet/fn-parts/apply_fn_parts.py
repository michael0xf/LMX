"""SOL-SONNET-FN-PARTS-20261203-05: the edit of fn-parts.patch, applied to a copy of lmx_graph_run.lm2 of the read base
(build2/sol-scope-audit-6mQIUJ7R/tree-exports).

    python -I -B apply_fn_parts.py FILE        # FILE is the base src/l2src/lmx_graph_run.lm2

In the L2 texts below `~` stands for the backslash of a field access.
"""
import sys
from pathlib import Path


def l2(text):
    return text.replace("~", chr(92))


def replace_once(text, old, new):
    count = text.count(old)
    if count != 1:
        raise SystemExit("expected one %r, found %d" % (old[:80], count))
    return text.replace(old, new)


# ---- 1. The checks of the constructor, before any allocation ---------------------------------------------------------

MAKE_HEAD = l2("""    out[0] := 0
    if: g = 0 || state = 0 || decl = 0 || name = 0 || (args != 0 && c.lmx_graph_kind(g, (cast: (@) args)) != 4)
        return: 5
    if: (body != 0 && c.lmx_graph_kind(g, (cast: (@) body)) != 4) || (written != 0 && c.lmx_graph_kind(g, (cast: (@) written)) != 4)
        return: 5
    # Validate user args before allocating F or constructing its data. The receiver catalog's pseudoformals and
    # generic data-field name projections remain unchanged; defaults and model contents are not executed here.
    while: at < lmx_graph_formal_width(g, args)
        char@: formal_name lmx_graph_formal_name_at(g, args, at)
        if: formal_name = 0 || formal_name = state~w_node
            return: 5
        at := at + 1U
    ---
    at := 0U
    if: with_result != 0
        count := count + 1U
        if: c.lmx_graph_kind(g, result) != 2 && c.lmx_graph_kind(g, result) != 4
            return: 5
        ---
    ---
    if: body != 0
        count := count + 1U
""")

MAKE_HEAD_NEW = l2("""    out[0] := 0
    status := lmx_graph_fn_check(g, decl, name, args, result, written, body, with_result)
    if: status != 0
        return: status
    ---
    if: with_result != 0
        count := count + 1U
    if: body != 0
        count := count + 1U
""")

FN_CHECK = l2("""# What lmx_graph_fn_make requires of its parts, before it creates anything: a graph and a Frame, a name, args, written
# and body Structures (or 0), every formal of args named and not `node`, a result of a fn that is a word or a Structure.
# Allocates and changes nothing. 0 or 5. What the copy of the data (lmx_graph_fn_data) finds while copying is not here.
fn: lmx_graph_fn_check (c.LmxGraph@: g; c.Lmx@: decl; char@: name; c.Lmx@: args; @: result; c.Lmx@: written; c.Lmx@: body; int: with_result) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    size_t: at 0U
    if: g = 0 || state = 0 || decl = 0 || name = 0 || (args != 0 && c.lmx_graph_kind(g, (cast: (@) args)) != 4)
        return: 5
    if: (body != 0 && c.lmx_graph_kind(g, (cast: (@) body)) != 4) || (written != 0 && c.lmx_graph_kind(g, (cast: (@) written)) != 4)
        return: 5
    # Validate user args before allocating F or constructing its data. The receiver catalog's pseudoformals and
    # generic data-field name projections remain unchanged; defaults and model contents are not executed here.
    while: at < lmx_graph_formal_width(g, args)
        char@: formal_name lmx_graph_formal_name_at(g, args, at)
        if: formal_name = 0 || formal_name = state~w_node
            return: 5
        at := at + 1U
    ---
    if: with_result != 0
        if: c.lmx_graph_kind(g, result) != 2 && c.lmx_graph_kind(g, result) != 4
            return: 5
        ---
    ---
    return: 0
end: lmx_graph_fn_check

""")

# ---- 2. The reading of the parts of a bound form ---------------------------------------------------------------------

PARTS_HEAD = l2("""fn: lmx_graph_receiver_make (c.LmxGraph@: g; c.Lmx@: decl; c.Lmx@: form; @@: values; c.Lmx@@: out; char@@: name_out) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    char@: w_name c.lmx_graph_intern("name", 4U)
    char@: w_parts c.lmx_graph_intern("parts", 5U)
    char@: head 0
    c.Lmx@: parts 0
    char@: name 0
    char@: field 0
    c.Lmx@: args 0
    @: result void 0
    c.Lmx@: written 0
    c.Lmx@: body 0
    size_t: width 0U
    size_t: slot 0U
    size_t: i 0U
    int: with_result 0
    out[0] := 0
    name_out[0] := 0
    if: g = 0 || state = 0 || form = 0 || values = 0 || w_name = 0 || w_parts = 0
        return: 5
""")

PARTS_HEAD_NEW = l2("""fn: lmx_graph_receiver_parts (c.LmxGraph@: g; c.Lmx@: form; @@: values; char@@: name_out; c.Lmx@@: args_out; @@: result_out; c.Lmx@@: written_out; c.Lmx@@: body_out; int@: with_result_out) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    char@: w_name c.lmx_graph_intern("name", 4U)
    char@: w_parts c.lmx_graph_intern("parts", 5U)
    char@: head 0
    c.Lmx@: parts 0
    char@: name 0
    char@: field 0
    c.Lmx@: args 0
    @: result void 0
    c.Lmx@: written 0
    c.Lmx@: body 0
    size_t: width 0U
    size_t: slot 0U
    size_t: i 0U
    int: with_result 0
    name_out[0] := 0
    if: g = 0 || state = 0 || form = 0 || values = 0 || w_name = 0 || w_parts = 0
        return: 5
""")

PARTS_TAIL = """    if: name = 0 || (with_result != 0 && result = 0)
        return: 5
    result := lmx_graph_description_value(g, result)
    name_out[0] := name
    return: lmx_graph_fn_make(g, decl, name, args, result, written, body, with_result, out)
end: lmx_graph_receiver_make
"""

PARTS_TAIL_NEW = l2("""    if: name = 0 || (with_result != 0 && result = 0)
        return: 5
    name_out[0] := name
    args_out[0] := args
    result_out[0] := lmx_graph_description_value(g, result)
    written_out[0] := written
    body_out[0] := body
    with_result_out[0] := with_result
    return: 0
end: lmx_graph_receiver_parts

fn: lmx_graph_receiver_make (c.LmxGraph@: g; c.Lmx@: decl; c.Lmx@: form; @@: values; c.Lmx@@: out; char@@: name_out) int
    char@: name 0
    c.Lmx@: args 0
    @: result void 0
    c.Lmx@: written 0
    c.Lmx@: body 0
    int: with_result 0
    int: status 0
    out[0] := 0
    name_out[0] := 0
    status := lmx_graph_receiver_parts(g, form, values, @ name, @ args, @ result, @ written, @ body, @ with_result)
    if: status != 0
        return: status
    ---
    name_out[0] := name
    return: lmx_graph_fn_make(g, decl, name, args, result, written, body, with_result, out)
end: lmx_graph_receiver_make

# The written fn or sub Frame decl of block scope against the graph as it is now, by the same steps as its construction
# (lmx_graph_space_declare) and creating nothing: the binder without evaluation (lmx_graph_receiver_bind), the parts of
# the bound form (lmx_graph_receiver_parts), the requirements of the constructor (lmx_graph_fn_check). It reads no made
# Structure and remembers nothing. The traversal namespace is open (the contracts of fn and sub). 0 a form binds and its
# parts are valid; -1 an actual needs evaluation; -2 no form binds; 4 without memory; 5 a bound form with a missing or
# unsuitable part. The copy of the data is not performed, so what it answers while copying (1, 5) is not predicted.
fn: lmx_graph_fn_declaration_check (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: decl) int
    @@: values void 0
    c.Lmx@: form 0
    char@: name 0
    c.Lmx@: args 0
    @: result void 0
    c.Lmx@: written 0
    c.Lmx@: body 0
    int: with_result 0
    int: status 4
    values := (cast: (@@) c.calloc(6U, sizeof(@)))
    if: values != 0
        status := lmx_graph_receiver_bind(g, scope, decl, 0, values, @ form)
    if: status = 5
        status := -2
    if: status = 0
        status := lmx_graph_receiver_parts(g, form, values, @ name, @ args, @ result, @ written, @ body, @ with_result)
        if: status = 0
            status := lmx_graph_fn_check(g, decl, name, args, result, written, body, with_result)
        ---
    c.free((cast: (@) values))
    return: status
end: lmx_graph_fn_declaration_check
""")


def main():
    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    # fn_check goes before the comment block of fn_make.
    at = text.index("fn: lmx_graph_fn_make (")
    start = at
    while True:
        line_start = text.rfind("\n", 0, start - 1) + 1
        if not text[line_start:start].startswith("#"):
            break
        start = line_start
    text = text[:start] + FN_CHECK + text[start:]
    text = replace_once(text, MAKE_HEAD, MAKE_HEAD_NEW)
    # fn_make no longer walks the formals itself: its local `at` still places the parts of F and starts at 0.
    text = replace_once(text, PARTS_HEAD, PARTS_HEAD_NEW)
    text = replace_once(text, PARTS_TAIL, PARTS_TAIL_NEW)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("applied")


main()
