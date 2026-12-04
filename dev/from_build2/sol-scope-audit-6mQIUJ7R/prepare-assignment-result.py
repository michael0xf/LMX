"""Return a saved assigned value through the existing write paths."""
from pathlib import Path

job=Path(__file__).resolve().parent
base=job/"tree-next-forms-graph-retry"
overlay=job/"overlay-assignment-result"

def read(name):
    return (base/name).read_text(encoding="utf-8")

def write(name,data):
    target=overlay/name
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(data,encoding="utf-8",newline="\n")

def replace(text,old,new):
    if text.count(old)!=1:
        raise ValueError(f"Expected one occurrence of {old!r}")
    return text.replace(old,new)


name="src/l2src/lmx_graph_run.lm2"
data=read(name)
anchor="fn: lmx_graph_write_index_at ("
data=replace(data,anchor,"""# Capture the already selected cell. A typed scalar with foreign storage has
# to carry its own saved payload when a later operation modifies the place.
fn: lmx_graph_written_cell (c.LmxGraph@: g; @: cell; c.LmxWalkValue@: out; int: status) int
    if: status != 0 || out = 0
        return: status
    status := lmx_graph_store_source(g, cell, out)
    if: status != 0
        return: status
    if: c.lmx_walk_scalar_snapshot(g\\arena, out) != c.LMX_WALK_OK
        return: 4
    return: 0
end: lmx_graph_written_cell

fn: lmx_graph_write_index_result (""")
data=replace(data,"""size_t: magnitude; int: negative; @: operand) int
    c.LmxExecutionRoots: roots""",
             """size_t: magnitude; int: negative; @: operand; c.LmxWalkValue@: out) int
    c.LmxExecutionRoots: roots""") if "size_t: magnitude; int: negative; @: operand) int\n    c.LmxExecutionRoots: roots" in data else replace(
    data, """ullong: magnitude; int: negative; @: operand) int
    c.LmxExecutionRoots: roots""",
    """ullong: magnitude; int: negative; @: operand; c.LmxWalkValue@: out) int
    c.LmxExecutionRoots: roots""")
data=replace(data,"lmx_graph_write_index_received(g, code, base, magnitude, negative, operand)",
                  "lmx_graph_write_index_received(g, code, base, magnitude, negative, operand, out)")
data=replace(data,"end: lmx_graph_write_index_at", """end: lmx_graph_write_index_result

fn: lmx_graph_write_index_at (c.LmxGraph@: g; c.Lmx@: code; @: base; ullong: magnitude; int: negative; @: operand) int
    return: lmx_graph_write_index_result(g, code, base, magnitude, negative, operand, 0)
end: lmx_graph_write_index_at""")
data=replace(data,
    "fn: lmx_graph_eval_index_write (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: left; @: operand) int",
    "fn: lmx_graph_eval_index_write (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: left; @: operand; c.LmxWalkValue@: out) int")
data=replace(data,"    return: lmx_graph_write_index_at(g, code, base, magnitude, negative, operand)",
                  "    return: lmx_graph_write_index_result(g, code, base, magnitude, negative, operand, out)")
data=replace(data,
    "fn: lmx_graph_write_index_received (c.LmxGraph@: g; c.Lmx@: code; @: base; ullong: magnitude; int: negative; @: operand) int",
    "fn: lmx_graph_write_index_received (c.LmxGraph@: g; c.Lmx@: code; @: base; ullong: magnitude; int: negative; @: operand; c.LmxWalkValue@: out) int")
data=replace(data,
    "            return: c.lmx_graph_leaf_store_atom(g, element, rhs)",
    "            status := c.lmx_graph_leaf_store_atom(g, element, rhs)\n            return: lmx_graph_written_cell(g, element, out, status)")
data=replace(data,
    "            return: lmx_graph_scalar_store_cell(g, element, value)",
    "            status := lmx_graph_scalar_store_cell(g, element, value)\n            return: lmx_graph_written_cell(g, element, out, status)")
data=replace(data,
    """        if: c.lmx_walk_value_store_place(g\\arena, @ place, @ source, write, 1) != c.LMX_WALK_OK
            return: 4
        return: 0""",
    """        if: c.lmx_walk_value_store_place(g\\arena, @ place, @ source, write, 1) != c.LMX_WALK_OK
            return: 4
        if: out != 0
            if: c.lmx_walk_place_load(g\\arena, @ place, out) != c.LMX_WALK_OK || c.lmx_walk_scalar_snapshot(g\\arena, out) != c.LMX_WALK_OK
                return: 4
            ---
        ---
        return: 0""")
data=replace(data,
    "    return: c.lmx_graph_index_write_parts(g, base, magnitude, negative, value)\nend: lmx_graph_write_index_received",
    """    status := c.lmx_graph_index_write_parts(g, base, magnitude, negative, value)
    if: status != 0 || out = 0
        return: status
    status := c.lmx_graph_index_parts(g, base, magnitude, negative, @ element)
    return: lmx_graph_written_cell(g, element, out, status)
end: lmx_graph_write_index_received""")
data=replace(data,
    "fn: lmx_graph_eval_deref_write (c.LmxGraph@: g; c.Lmx@: code; @: left; @: operand) int",
    "fn: lmx_graph_eval_deref_write (c.LmxGraph@: g; c.Lmx@: code; @: left; @: operand; c.LmxWalkValue@: out) int")
data=replace(data,
    "            return: c.lmx_graph_leaf_store_atom(g, target, atom)",
    "            status := c.lmx_graph_leaf_store_atom(g, target, atom)\n            return: lmx_graph_written_cell(g, target, out, status)")
data=replace(data,
    """    c.lmx_execution_roots_restore(g\\arena, mark)
    return: status
end: lmx_graph_eval_deref_write""",
    """    status := lmx_graph_written_cell(g, target, out, status)
    c.lmx_execution_roots_restore(g\\arena, mark)
    return: status
end: lmx_graph_eval_deref_write""")
name_start=data.index("fn: lmx_graph_eval_assignment (")
name_end=data.index("end: lmx_graph_eval_assignment",name_start)+len("end: lmx_graph_eval_assignment")
body=data[name_start:name_end]
body=replace(body,"fn: lmx_graph_eval_assignment (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: statement; int: mode) int",
                  "fn: lmx_graph_eval_assignment_value (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: statement; int: mode; c.LmxWalkValue@: out) int")
body=replace(body,"    size_t: token 0U","    size_t: token (cast: (size_t) -1)")
body=replace(body,"    int: status 0\n    if: state = 0",
                  """    int: status 0
    if: mode < 0
        c.LmxActivation@: active (cast: (c.LmxActivation@) g\\arena\\activation)
        mode := (cast: (int) (active = 0 || active\\code != code || active\\frame = 0))
    ---
    if: state = 0""")
body=replace(body,"lmx_graph_eval_compound(g, code, statement, op, mode, 0)",
                  "lmx_graph_eval_compound(g, code, statement, op, mode, out)")
body=replace(body,"lmx_graph_eval_deref_write(g, code, left, c.lmx_graph_get_in(g, statement, 2U))",
                  "lmx_graph_eval_deref_write(g, code, left, c.lmx_graph_get_in(g, statement, 2U), out)")
body=replace(body,"lmx_graph_eval_index_write(g, code, (cast: (c.Lmx@) left), c.lmx_graph_get_in(g, statement, 2U))",
                  "lmx_graph_eval_index_write(g, code, (cast: (c.Lmx@) left), c.lmx_graph_get_in(g, statement, 2U), out)")
replaced=0
lines=[]
for line in body.splitlines():
    clean=line.lstrip()
    if clean.startswith(("return: c.lmx_graph_leaf_store_atom", "return: lmx_graph_frame_leaf_store_atom",
                         "return: lmx_graph_place_store_", "return: lmx_graph_store_",
                         "return: lmx_graph_scalar_store_cell", "return: lmx_graph_frame_path_leaf")):
        indent=line[:len(line)-len(clean)]
        lines.append(indent+"status := "+clean.removeprefix("return: "))
        lines.append(indent+"return: lmx_graph_written_slot(g, code, owner, slot, token, out, status)")
        replaced+=1
    else:
        lines.append(line)
assert replaced==16,replaced
body="\n".join(lines).replace("end: lmx_graph_eval_assignment","end: lmx_graph_eval_assignment_value")
snapshot="""# The frame token survives any evaluation of the RHS. Read the installed
# cell of that token, or the selected physical slot, before returning.
fn: lmx_graph_written_slot (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: owner; size_t: slot; size_t: token; c.LmxWalkValue@: out; int: status) int
    if: status != 0 || out = 0
        return: status
    if: token = (cast: (size_t) -1)
        return: lmx_graph_written_cell(g, c.lmx_graph_get_in(g, owner, slot), out, 0)
    c.LmxActivation@: active (cast: (c.LmxActivation@) g\\arena\\activation)
    if: active = 0 || active\\code != code || active\\frame = 0 || token < active\\width
        return: 4
    c.LmxGraphFrame@: frame (cast: (c.LmxGraphFrame@) active\\frame)
    size_t: index token - active\\width
    if: index >= frame\\count
        return: 4
    c.LmxGraphWork@: row lmx_graph_work_target(frame\\rows + index)
    if: row = 0
        return: 4
    c.LmxWalkValue@: current (cast: (c.LmxWalkValue@) (@ row\\value))
    if: current\\kind = 0
        return: lmx_graph_written_cell(g, (cast: (@) row\\cell), out, 0)
    int: answer lmx_graph_work_value(g, row, current, out)
    if: answer != 0
        return: answer
    if: c.lmx_walk_scalar_snapshot(g\\arena, out) != c.LMX_WALK_OK
        return: 4
    return: 0
end: lmx_graph_written_slot

"""
wrapper="""

fn: lmx_graph_eval_assignment (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: statement; int: mode) int
    return: lmx_graph_eval_assignment_value(g, code, statement, mode, 0)
end: lmx_graph_eval_assignment"""
data=data[:name_start]+snapshot+body+wrapper+data[name_end:]
old="""        word := c.lmx_expr_compound_base(c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)))
        if: word != 0
            status := lmx_graph_eval_compound(g, scope, (cast: (c.Lmx@) raw), word, -1, @ result)"""
new="""        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U))
        if: word = state\\w_assign || c.lmx_expr_compound_base(word) != 0
            status := lmx_graph_eval_assignment_value(g, scope, (cast: (c.Lmx@) raw), -1, @ result)"""
data=replace(data,old,new)
data=replace(data,
    """    if: count = 3U && c.lmx_expr_compound_base(c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, expression, 0U))) != 0
        status := lmx_graph_eval_value(g, scope, raw, @ value)
        if: status != 0
            return: status
        return: c.lmx_graph_int_value(g, value, out)
    ---""",
    """    char@: assigned c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, expression, 0U))
    if: count = 3U && (assigned = state\\w_assign || c.lmx_expr_compound_base(assigned) != 0)
        status := lmx_graph_eval_assignment_value(g, scope, expression, -1, @ result)
        if: status != 0
            return: status
        return: lmx_graph_result_int(g, @ result, out)
    ---""")
data=replace(data,
    """    if: g = 0 || out = 0
        return: 4
    if: c.lmx_expr_conditional_form(g, raw) != 0""",
    """    if: g = 0 || out = 0
        return: 4
    if: c.lmx_graph_kind(g, raw) = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U
        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U))
        if: word = state\\w_assign || c.lmx_expr_compound_base(word) != 0
            return: lmx_graph_eval_assignment_value(g, scope, (cast: (c.Lmx@) raw), -1, out)
        ---
    ---
    if: c.lmx_expr_conditional_form(g, raw) != 0""")
write(name,data)

name="src/l2src/l2_graph_tool.lm2"
data=read(name)
data=replace(data,
    """    if: kind = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U && c.lmx_expr_compound_base(c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U))) != 0
        return: lm_graph_emit_evaluated_operand(g, f, scope, holder, index, temps, leave_failure, temp)""",
    """    if: kind = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U
        char@: assigned c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U))
        if: assigned = state\\w_assign || c.lmx_expr_compound_base(assigned) != 0
            return: lm_graph_emit_evaluated(g, f, scope, (cast: (c.Lmx@) raw), temps, 2, temp)
        ---
    ---""")
data=replace(data,
    """        if: count = 3U && c.lmx_expr_compound_base(c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, expression, 0U))) != 0
            status := lm_graph_emit_evaluated_operand(g, f, scope, holder, index, temps, leave_failure, @ value)
            if: status != 0
                return: status
            left := temps[0]
            temps[0] := left + 1
            c.fprintf(f, "        int: l2_t%d 0\\n        if: lmx_graph_int_value(l2_g, l2_v%d, @ l2_t%d) != 0\\n            %s\\n", left, value, left, leave_failure)
            temp[0] := left
            return: 0""",
    """        char@: assigned c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, expression, 0U))
        if: count = 3U && (assigned = state\\w_assign || c.lmx_expr_compound_base(assigned) != 0)
            return: lm_graph_emit_evaluated(g, f, scope, expression, temps, 1, temp)""")
write(name,data)

