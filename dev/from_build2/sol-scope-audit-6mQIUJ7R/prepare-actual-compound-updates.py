"""Probe the same receiving slots for compound assignments and unary updates."""

from pathlib import Path


job = Path(__file__).resolve().parent
path = Path("src/l2src/lmx_graph_run.lm2")
body = (job / "tree-required-actual-writes" / path).read_text(encoding="utf-8")


def edit(text, old, new):
    if text.count(old) != 1:
        raise ValueError("Cannot locate edit: " + old[:110])
    return text.replace(old, new)


def function(name, marker):
    start = body.index(f"fn: {name} (")
    end = body.index(marker, start)
    return start, end, body[start:end]


start, end, part = function("lmx_graph_update_write", "end: lmx_graph_update_write")
first = part.index("    if: rhs = 0\n")
last = part.index("    if: status != 0\n        return: status\n    if: element != 0\n", first)
compute = r"""# The ordinary operation computes the update before any write to the selected place.
fn: lmx_graph_update_result (c.LmxGraph@: g; c.Lmx@: scope; char@: op; @: rhs; c.LmxWalkValue@: old; c.LmxWalkValue@: result) int
    c.LmxWalkValue: operand
    int: status 0
    if: rhs = 0
        if: c.lmx_walk_value_lit(@ operand, (cast: (ullong) 1), 0, 0) != c.LMX_WALK_OK
            return: 4
        ---
    else:
        status := lmx_graph_eval_record(g, scope, rhs, @ operand)
        if: status != 0
            return: status
        ---
    ---
    return: c.lmx_expr_apply(op, old, @ operand, result)
end: lmx_graph_update_result

"""
part = part[:first] + "    status := lmx_graph_update_result(g, scope, op, rhs, @ old, @ result)\n" + part[last:]
part = edit(part, "    c.LmxWalkValue: supplied\n", "")
body = body[:start] + compute + part + body[end:]

helpers = r"""# A prepared DATA place is selected by the receiving scope and formal ordinal.
fn: lmx_graph_prepared_actual_place (c.LmxGraph@: g; c.Lmx@: scope; char@: name; size_t@: slot) c.LmxGraphActualWrites@
    c.LmxGraphActualWrites@: writes (cast: (c.LmxGraphActualWrites@) g\actual_writes)
    if: writes = 0 || name = 0 || scope != writes\scope || (cast: (c.LmxActivation@) g\arena\activation) != writes\activation
        return: 0
    slot[0] := lmx_graph_formal_ordinal(g, (cast: (c.Lmx@) writes\data), name)
    if: slot[0] >= writes\width
        return: 0
    return: writes
end: lmx_graph_prepared_actual_place

fn: lmx_graph_write_prepared_actual (c.LmxGraph@: g; c.LmxGraphActualWrites@: writes; size_t: slot; c.LmxWalkValue@: value) int
    if: c.lmx_walk_scalar_snapshot(g\arena, value) != c.LMX_WALK_OK
        return: 4
    c.memcpy((cast: (@) (writes\values + slot)), (cast: (const: @) value), c.sizeof(c.LmxWalkValue))
    writes\supplied[slot] := 1
    return: 0
end: lmx_graph_write_prepared_actual

# Update an already admitted formal, or demand its ordinary stored default.
# A computed default uses the receiving frame's normal loader.
fn: lmx_graph_prepared_actual_value (c.LmxGraph@: g; c.LmxGraphActualWrites@: writes; size_t: slot; c.LmxWalkValue@: out) int
    c.Lmx@: code (cast: (c.Lmx@) writes\code)
    c.Lmx@: data (cast: (c.Lmx@) writes\data)
    c.Lmx@: block code
    c.LmxActivation: activation
    c.LmxGraphFrame: frame
    c.LmxGraphWork@: row 0
    c.LmxWalkValue@: payload 0
    char@: name 0
    char@: field 0
    @: raw void 0
    size_t: i 0U
    size_t: ordinal 0U
    int: status 0
    if: writes\supplied[slot] != 0
        c.memcpy((cast: (@) out), (cast: (const: @) (writes\values + slot)), c.sizeof(c.LmxWalkValue))
        return: 0
    raw := lmx_graph_formal_raw(g, data, slot)
    if: c.lmx_graph_kind(g, raw) = 10
        return: lmx_graph_store_source(g, raw, out)
    if: c.lmx_graph_method(g, code) != 0
        block := c.lmx_graph_method_code(g, code)
    status := c.lmx_activation_push(g\arena, @ activation, 2, code, 0, (cast: (@) writes\values), (cast: (size_t) writes\width), 0)
    if: status != 0
        return: status
    status := lmx_graph_work_open_parts(g, code, data, block, 0, 0, @ frame)
    if: status = 0
        name := lmx_graph_formal_name_at(g, data, slot)
        row := lmx_graph_work_row(g, @ frame, name)
        status := lmx_graph_work_load(g, @ row)
        if: status = 0
            payload := (cast: (c.LmxWalkValue@) (@ row\value))
            status := lmx_graph_work_value(g, row, payload, out)
        ---
        while: status = 0 && i < frame\count
            row := lmx_graph_work_target(frame\rows + i)
            if: row != 0 && (row\loaded & 1) != 0
                field := (cast: (char@) row\name)
                ordinal := lmx_graph_formal_ordinal(g, data, field)
                payload := (cast: (c.LmxWalkValue@) (@ row\value))
                if: ordinal < writes\width && writes\supplied[ordinal] = 0 && payload\present != 0
                    status := lmx_graph_write_prepared_actual(g, writes, ordinal, payload)
                ---
            ---
            i := i + 1U
        ---
        if: status = 0 && out\present != 0
            if: writes\supplied[slot] = 0
                status := lmx_graph_write_prepared_actual(g, writes, slot, out)
            else:
                c.memcpy((cast: (@) out), (cast: (const: @) (writes\values + slot)), c.sizeof(c.LmxWalkValue))
            ---
        ---
        status := lmx_graph_work_finish(g, @ frame, status)
    ---
    c.lmx_activation_pop(g\arena, @ activation)
    return: status
end: lmx_graph_prepared_actual_value

fn: lmx_graph_update_prepared_actual (c.LmxGraph@: g; c.Lmx@: scope; c.LmxGraphActualWrites@: writes; size_t: slot; char@: op; @: rhs; int: suffix; c.LmxWalkValue@: out) int
    c.Lmx@: code (cast: (c.Lmx@) writes\code)
    c.Lmx@: data (cast: (c.Lmx@) writes\data)
    c.LmxWalkValue: old
    c.LmxWalkValue: result
    c.LmxWalkValue: stored
    c.LmxWalkValue@: wanted 0
    int: status lmx_graph_prepared_actual_value(g, writes, slot, @ old)
    if: status != 0
        return: status
    if: old\present = 0
        return: 5
    if: suffix != 0 && out != 0 && c.lmx_walk_scalar_snapshot(g\arena, @ old) != c.LMX_WALK_OK
        return: 4
    status := lmx_graph_update_result(g, scope, op, rhs, @ old, @ result)
    if: status = 0
        status := lmx_graph_admit_value(g, code, data, slot, @ result, @ stored)
    if: status = 0
        status := lmx_graph_write_prepared_actual(g, writes, slot, @ stored)
    if: status = 0 && out != 0
        wanted := @ stored
        if: suffix != 0
            wanted := @ old
        ---
        c.memcpy((cast: (@) out), (cast: (const: @) wanted), c.sizeof(c.LmxWalkValue))
    return: status
end: lmx_graph_update_prepared_actual

"""
body = edit(body, "fn: lmx_graph_eval_update (", helpers + "fn: lmx_graph_eval_update (")
start, end, part = function("lmx_graph_eval_update", "end: lmx_graph_eval_update")
part = edit(part, "    if: mode < 0\n", r"""    c.LmxGraphActualWrites@: writes lmx_graph_prepared_actual_place(g, scope, name, @ slot)
    if: writes != 0
        return: lmx_graph_update_prepared_actual(g, scope, writes, slot, op, rhs, suffix, out)
    if: mode < 0
""")
body = body[:start] + part + body[end:]

start, end, part = function("lmx_graph_actual_assignment", "end: lmx_graph_actual_assignment")
first = part.index("    c.LmxGraphActualWrites@: writes ")
last = part.index("    matched[0] := 1\n", first)
part = part[:first] + r"""    size_t: slot 0U
    c.LmxGraphActualWrites@: writes lmx_graph_prepared_actual_place(g, scope, name, @ slot)
    int: status 0
    matched[0] := 0
    if: writes = 0
        return: 0
    c.Lmx@: data (cast: (c.Lmx@) writes\data)
    c.Lmx@: code (cast: (c.Lmx@) writes\code)
""" + part[last:]
first = part.index("    if: c.lmx_walk_scalar_snapshot(g\\arena, out)")
part = part[:first] + "    return: lmx_graph_write_prepared_actual(g, writes, slot, out)\n"
body = body[:start] + part + body[end:]

start, end, part = function("lmx_graph_actual_may_assign", "end: lmx_graph_actual_may_assign")
part = edit(part, "    count := c.lmx_graph_count(record)\n", r"""    if: name = 0 && c.lmx_expr_update_form(g, raw, 0) != 0
        return: 1
    count := c.lmx_graph_count(record)
""")
part = edit(part, "        if: word != 0 && c.lmx_expr_compound_base(word) != 0\n", """        if: word != 0 && c.lmx_expr_compound_base(word) != 0
            if: name = 0 && middle != 0
                return: 1
            ---
""")
body = body[:start] + part + body[end:]

target = job / "overlay-actual-compound-updates" / path
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(body, encoding="utf-8", newline="\n")
