"""SOL-SONNET-INERT-20261203-03: the edits of inert.patch, applied to a copy of the read base (build2/sol-scope-audit-6mQIUJ7R/tree-exports).

    python -I -B apply_inert.py TREE      # TREE holds src/l2src/{lmx_graph,lmx_graph_run}.lm2 and tools/build.lm2 of the base

In the L2 texts below `~` stands for the backslash of a field access.
"""
import sys
from pathlib import Path

BS = chr(92)


def l2(text):
    return text.replace("~", BS)


def edit(path, pairs):
    text = path.read_text(encoding="utf-8")
    for old, new in pairs:
        count = text.count(old)
        if count != 1:
            raise SystemExit("%s: expected one %r, found %d" % (path.name, old[:80], count))
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8", newline="\n")


def header_lines(*lines):
    """Lines of the generated header as build.lm2 writes them: a literal backslash-n before each."""
    return "".join(BS + "n" + line for line in lines)


MARKS = l2("""# A written record that construction found inadmissible keeps its text. The marks are by the record's address in one
# graph: faults holds typed and universal references (answer 4), unmade holds fn and sub descriptions that make no
# Structure (answer 5). A call that uses a marked record refuses; construction does not.
fn: lmx_graph_fault_mark (c.LmxGraph@: g; c.Lmx@: record) int
    c.Lmx@@: list g~faults
    size_t: count g~fault_count
    size_t: cap g~fault_cap
    int: status c.lmx_graph_scan_add(@ list, @ count, @ cap, record)
    g~faults := list
    g~fault_count := count
    g~fault_cap := cap
    return: status
end: lmx_graph_fault_mark

fn: lmx_graph_unmade_mark (c.LmxGraph@: g; c.Lmx@: record) int
    c.Lmx@@: list g~unmade
    size_t: count g~unmade_count
    size_t: cap g~unmade_cap
    int: status c.lmx_graph_scan_add(@ list, @ count, @ cap, record)
    g~unmade := list
    g~unmade_count := count
    g~unmade_cap := cap
    return: status
end: lmx_graph_unmade_mark

# The answer a call that uses record gives: 4 for a marked reference, 5 for a marked description, 0 otherwise.
fn: lmx_graph_fault_code (c.LmxGraph@: g; c.Lmx@: record) int
    size_t: at 0U
    while: at < g~fault_count
        if: g~faults[at] = record
            return: 4
        at := at + 1U
    ---
    at := 0U
    while: at < g~unmade_count
        if: g~unmade[at] = record
            return: 5
        at := at + 1U
    ---
    return: 0
end: lmx_graph_fault_code

# The fields of one level a call declares. A marked reference refuses the call. A marked fn or sub refuses it in CODE
# (code_level 1), where the call declares it, and not in DATA, where it is a sibling of the called one, judged when it is called.
fn: lmx_graph_level_faults (c.LmxGraph@: g; c.Lmx@: level; int: code_level) int
    c.Lmx@: record 0
    size_t: i 0U
    int: status 0
    while: i < c.lmx_graph_count(level) && status = 0
        record := (cast: (c.Lmx@) c.lmx_graph_binding_leaf(g, c.lmx_graph_get_in(g, level, i)))
        i := i + 1U
        status := lmx_graph_fault_code(g, record)
        if: status = 5 && code_level = 0
            status := 0
        ---
    ---
    return: status
end: lmx_graph_level_faults

""")


def main():
    tree = Path(sys.argv[1])

    # 1. The graph record gets the two lists of marked written records (the header text of lmx_arena.h.lm1).
    old = header_lines("    # Active DATA receptions, one per structural call.", "    @: void received_data", "end: LmxGraph")
    new = header_lines("    # Active DATA receptions, one per structural call.", "    @: void received_data",
                       "    # Written records construction found inadmissible: references (faults) and fn or sub descriptions that",
                       "    # make no Structure (unmade). A call that uses one refuses it (lmx_graph_fault_code).",
                       "    @@: Lmx faults", "    size_t: fault_count", "    size_t: fault_cap",
                       "    @@: Lmx unmade", "    size_t: unmade_count", "    size_t: unmade_cap", "end: LmxGraph")
    edit(tree / "tools/build.lm2", [(old, new)])

    edit(tree / "src/l2src/lmx_graph.lm2", [(
        l2("    c.free((cast: (@) g~names_index))\n    c.free((cast: (@) g))\n"),
        l2("    c.free((cast: (@) g~names_index))\n    c.free((cast: (@) g~faults))\n    c.free((cast: (@) g~unmade))\n    c.free((cast: (@) g))\n"))])

    edit(tree / "src/l2src/lmx_graph_run.lm2", [
        # 2. Construction keeps an inadmissible written reference and marks it, instead of refusing the whole graph.
        ("""        status := lmx_graph_source_interface(g, (cast: (c.Lmx@) value), (cast: (c.Lmx@) model), @ answer)
        if: status != c.LMX_WALK_OK || answer = c.LMX_IMPLEMENTS_NO
            return: 4
""", """        status := lmx_graph_source_interface(g, (cast: (c.Lmx@) value), (cast: (c.Lmx@) model), @ answer)
        if: status != c.LMX_WALK_OK
            return: 4
        if: answer = c.LMX_IMPLEMENTS_NO
            # The written record stays as it is; the call that declares it refuses it (lmx_graph_level_faults).
            return: lmx_graph_fault_mark(g, declaration)
"""),
        ("""    if: c.lmx_graph_kind(g, c.lmx_graph_target(g, value)) != 4
        return: 4
    cell := c.lmx_graph_lmx_ref_of(g, value)
""", """    if: c.lmx_graph_kind(g, c.lmx_graph_target(g, value)) != 4
        return: lmx_graph_fault_mark(g, declaration)
    cell := c.lmx_graph_lmx_ref_of(g, value)
"""),
        # 3. A written fn or sub whose description makes no Structure is left unmade (as a Frame no form binds) and marked.
        ("""    if: status = 0
        status := lmx_graph_receiver_make(g, decl, form, values, @ made, @ name)
    c.free((cast: (@) values))
    if: status != 0
        return: status
    if: c.lmx_graph_space_put(g, scope, name, (cast: (@) made)) != 0
""", """    if: status = 0
        status := lmx_graph_receiver_make(g, decl, form, values, @ made, @ name)
        # A description the receiver refuses (an unknown part, no name, no result) makes no Structure here: it is
        # marked, and the call that uses the declaration refuses it (lmx_graph_fault_code).
        if: status = 5
            status := lmx_graph_unmade_mark(g, decl)
            if: status = 0
                status := -2
            ---
        ---
    c.free((cast: (@) values))
    if: status != 0
        return: status
    if: c.lmx_graph_space_put(g, scope, name, (cast: (@) made)) != 0
"""),
        # 4. A reach of a written declaration that could not be made refuses where it is reached.
        ("""    if: lmx_graph_fn_written(g, decl) != 0
        return: 0
    if: space = 0
        return: 5
""", """    if: lmx_graph_fn_written(g, decl) != 0
        return: lmx_graph_fault_code(g, decl)
    if: space = 0
        return: 5
"""),
        # 5. A selected path call of an unmade declaration keeps the declaration as its target, so the level check refuses it.
        (l2("""    name := c.lmx_graph_name_of(g, selected)
    if: name = state~w_fn || name = state~w_sub
        return: (cast: (@) lmx_graph_binding_method(g, (cast: (c.Lmx@) owner), selected))
"""), l2("""    name := c.lmx_graph_name_of(g, selected)
    if: name = state~w_fn || name = state~w_sub
        if: lmx_graph_fault_code(g, selected) != 0
            return: (cast: (@) selected)
        return: (cast: (@) lmx_graph_binding_method(g, (cast: (c.Lmx@) owner), selected))
""")),
        # 6. The marks and checks, before the call level check that uses them.
        ("""# The caller selects DATA and CODE. Only the bodies of inline control receivers add
""", MARKS + """# The caller selects DATA and CODE. Only the bodies of inline control receivers add
"""),
        # 7. The call level check: the selected declaration itself, its DATA and every CODE level.
        ("""    if: data != 0 && data != body
        status := lmx_graph_received_names(g, data)
    if: status = 0 && body != 0
        status := c.lmx_graph_scan_add(@ levels, @ count, @ cap, body)
""", """    # The selected declaration itself may be a marked description (a path call keeps it as its target).
    if: body != 0
        status := lmx_graph_fault_code(g, body)
        if: status != 0
            return: status
        ---
    ---
    if: data != 0 && data != body
        status := lmx_graph_received_names(g, data)
        if: status = 0
            status := lmx_graph_level_faults(g, data, 0)
        ---
    if: status = 0 && body != 0
        status := c.lmx_graph_scan_add(@ levels, @ count, @ cap, body)
"""),
        ("""        level := levels[at]
        at := at + 1U
        status := lmx_graph_received_names(g, level)
        i := 0U
""", """        level := levels[at]
        at := at + 1U
        status := lmx_graph_received_names(g, level)
        if: status = 0
            status := lmx_graph_level_faults(g, level, 1)
        ---
        i := 0U
"""),
    ])
    print("applied")


main()
