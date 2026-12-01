"""opus, 2026-11-29: S2 of the structural-call design (dev/structural_call/opus/DESIGN-STRUCTURAL-CALL.md §5, agreed by
Fable with the conditions of sections 21 and 22 of his review): the two rules -- the namespace gives a name by its
declaration, and code.parent = data -- in the kernel and the emitter, over the published S1 (fcb185723).
  1. lmx_graph_walk_passes / lmx_graph_walk_data: the walk from C->parent through the records of modifiers (a record of
     modifiers as a field of its parent, the sign that expands a record in the search of S1) to the first node that is
     none.
  2. lmx_graph_callee_data(g, code, by_name): no exception for parent 0; a head bound to the declaration itself takes the
     walk; any other head takes C->parent as is.
  3. lmx_graph_head_bound: the sign of a head bound to the declaration itself -- a word, the value read is the Structure
     itself and it bears the written name; set where the head is read (lmx_graph_application_head, out bound), carried
     as a flag to the users of lmx_graph_callee_data, at run time in the native route too.
  4. The registry of the launch's data searches the levels of the walk between code and data, nearest first, each
     bounded by the branch the climb came through.
No exported name is added (Fable, 22.2: the list graph_run_names of selfbuild/tools/build.lm2 stays as it is): the
three exported functions lmx_graph_application_head, lmx_graph_eval_structural and lmx_graph_structural_diagnosis
change their signatures in place, and every caller states the flag; lmx_graph_call_data keeps its C signature (three
selfbuild/tests/dyn programs and the entry route call it), and the emitted record without actuals calls
lmx_graph_eval_structural with expression 0 (Codex, LMX-OPUS-S2-EXPORT-DECISION-20261129-01).

    python -I make_s2.py REPO OUT_DIR
writes OUT_DIR/lmx_graph_run.lm2, OUT_DIR/l2_graph_tool.lm2 and OUT_DIR/s2.patch (a diff against REPO); REPO is not changed.
"""
import difflib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
REL = {"run": "selfbuild/src/l2src/lmx_graph_run.lm2", "tool": "selfbuild/src/l2src/l2_graph_tool.lm2"}
base = {k: io.open(repo / v, encoding="utf-8", newline="").read() for k, v in REL.items()}
text = dict(base)


def rep(key, old, new):
    n = text[key].count(old)
    if n != 1:
        raise SystemExit("%s: not unique (%d): %r" % (key, n, old[:90]))
    text[key] = text[key].replace(old, new)


# --- the kernel -------------------------------------------------------------------------------------------------------

# 1, 2. The walk and lmx_graph_callee_data.
rep("run", """# The data of a callee C (the book #call-receivers: C is executed, its actual parent supplies DATA, and a call cannot
# supply a replacement parent): its physical parent, the Lmx it is written in; a reference to C does not reparent it.
# For a group written in a code record such as `@: C (...)` at R0 that is the record (Р148: such a group stands in
# the role of code, it is no Structure of the unit). An FN-pool object, a Structure written inside an fn/sub
# declaration (lmx_graph_fn_written_within) and a Structure with no parent give C itself: they keep the reading over
# themselves.
fn: lmx_graph_callee_data (c.LmxGraph@: g; c.Lmx@: code) c.Lmx@
    c.Lmx@: owner 0
    if: code = 0 || lmx_graph_fn_written_within(g, code) != 0
        return: code
    owner := (cast: (c.Lmx@) code\\parent)
    if: owner = 0
        return: code
    return: owner
""",
"""# Is record a record of modifiers as a field of its parent -- the field lmx_graph_marked_count counts declarations for
# (private, required, const, immutable, independent)? A step of the walk passes it; the same sign expands a record in
# the search of a short name (lmx_graph_data_visible). The record's own kind and receiver class are tested first, before
# the scan of the parent's fields. 1 or 0; 0 for a record with no parent.
fn: lmx_graph_walk_passes (c.LmxGraph@: g; c.Lmx@: record) int
    c.Lmx@: holder 0
    size_t: at 0U
    if: record = 0 || c.lmx_graph_kind(g, (cast: (@) record)) != 4 || c.lmx_graph_declaration_receiver(c.lmx_graph_name_of(g, (cast: (@) record))) != 3
        return: 0
    holder := (cast: (c.Lmx@) record\\parent)
    if: holder = 0
        return: 0
    at := lmx_graph_field_limit(g, holder, (cast: (@) record))
    if: at >= c.lmx_graph_count(holder) || lmx_graph_marked_count(g, holder, at) = 0U
        return: 0
    return: 1

# The walk (S2): from code->parent through the records of modifiers (lmx_graph_walk_passes) to the first node that is none
# -- the data that declare code; 0 when a parent is 0 on the way (a Structure under `independent`).
fn: lmx_graph_walk_data (c.LmxGraph@: g; c.Lmx@: code) c.Lmx@
    c.Lmx@: owner 0
    if: code = 0
        return: 0
    owner := (cast: (c.Lmx@) code\\parent)
    while: lmx_graph_walk_passes(g, owner) != 0
        owner := (cast: (c.Lmx@) owner\\parent)
    ---
    return: owner

# The data of a callee C (the book #call-receivers, #structural-call: the data of a call is the parent of the called
# target; the three general rules of plan v3). by_name: the head of the call is bound to the declaration of C itself (a
# short name, lmx_graph_head_bound) -- the namespace gave the name by the declaration, and a modifier does not change the
# root meaning of what it modifies: the walk (lmx_graph_walk_data) gives the data that declare C; under `independent`
# C->parent is 0 (the builder) and the data are 0. Any other head -- a pointer, an explicit path, call(A C) -- takes
# C->parent as it is, 0 included. For a group written in a code record such as `@: C (...)` at R0 that is the record
# (Р148). An FN-pool object and a Structure written inside an fn/sub declaration (lmx_graph_fn_written_within) give C
# itself: they keep the reading over themselves until K6.
fn: lmx_graph_callee_data (c.LmxGraph@: g; c.Lmx@: code; int: by_name) c.Lmx@
    if: code = 0 || lmx_graph_fn_written_within(g, code) != 0
        return: code
    if: by_name != 0
        return: lmx_graph_walk_data(g, code)
    return: (cast: (c.Lmx@) code\\parent)
""")

# 3. The head: the out bound, and the sign after the function.
rep("run", """fn: lmx_graph_application_head (c.LmxGraph@: g; c.Lmx@: scope; char@: head_name; @: head_expr; @@: out) int
    @: raw void 0
    @: target void 0
    int: status 0
    if: out = 0
        return: 4
    out[0] := 0
""",
"""fn: lmx_graph_application_head (c.LmxGraph@: g; c.Lmx@: scope; char@: head_name; @: head_expr; @@: out; int@: bound) int
    @: raw void 0
    @: target void 0
    int: status 0
    if: out = 0
        return: 4
    out[0] := 0
    if: bound != 0
        bound[0] := 0
""")
rep("run", """    if: c.lmx_graph_kind(g, target) != 4
        return: 8
    out[0] := target
    return: 0
end: lmx_graph_application_head
""",
"""    if: c.lmx_graph_kind(g, target) != 4
        return: 8
    out[0] := target
    # The flag the launch carries to lmx_graph_callee_data (S2); 0 for the readers that launch with data given apart
    # (the entry route). The native route asks this function at run time; the emitted text does not derive it again.
    if: bound != 0
        bound[0] := lmx_graph_head_bound(g, head_name, raw)
    return: 0
end: lmx_graph_application_head

# Is the head of a call bound to the declaration of the Structure itself (S2: the DATA of such a call are the data that
# declare it, lmx_graph_callee_data)? The head is a word, the value read for it is the Structure itself -- no reference
# place it is reached through (lmx_graph_target(raw) = raw) -- and it bears the written name: the words node and data and
# a place of a user type answer a Structure with another name. A pointer, an explicit path and a computed head are not.
# 1 or 0.
fn: lmx_graph_head_bound (c.LmxGraph@: g; char@: head_name; @: raw) int
    if: head_name = 0 || raw = 0
        return: 0
    if: c.lmx_graph_target(g, raw) != raw || c.lmx_graph_name_of(g, raw) != head_name
        return: 0
    return: 1
""")

# The evaluator of an application: the flag from the head to the structural call.
rep("run", """fn: lmx_graph_eval_application_value (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: application; int: want_result; c.LmxWalkValue@: out) int
    char@: name 0
    @: head void 0
    c.Lmx@: args 0
    @: target void 0
    int: status 0
""",
"""fn: lmx_graph_eval_application_value (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: application; int: want_result; c.LmxWalkValue@: out) int
    char@: name 0
    @: head void 0
    c.Lmx@: args 0
    @: target void 0
    int: bound 0
    int: status 0
""")
rep("run", """    status := lmx_graph_application_head(g, scope, name, head, @ target)
    if: status != 0
        return: status
    if: c.lmx_graph_fn_result(g, target) != 0
        if: want_result != 0 && c.lmx_graph_has_result(g, (cast: (c.Lmx@) target)) = 0
            return: 5
        return: lmx_graph_eval_call_value(g, scope, args, (cast: (c.Lmx@) target), out)
    return: lmx_graph_eval_structural(g, scope, (cast: (c.Lmx@) target), (cast: (c.Lmx@) args), want_result, out)
end: lmx_graph_eval_application_value""",
"""    status := lmx_graph_application_head(g, scope, name, head, @ target, @ bound)
    if: status != 0
        return: status
    if: c.lmx_graph_fn_result(g, target) != 0
        if: want_result != 0 && c.lmx_graph_has_result(g, (cast: (c.Lmx@) target)) = 0
            return: 5
        return: lmx_graph_eval_call_value(g, scope, args, (cast: (c.Lmx@) target), out)
    return: lmx_graph_eval_structural(g, scope, (cast: (c.Lmx@) target), (cast: (c.Lmx@) args), want_result, out, bound)
end: lmx_graph_eval_application_value""")

# The structural call with the flag of its head.
rep("run", "fn: lmx_graph_eval_structural (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: given_code; c.Lmx@: expression; int: want_result; c.LmxWalkValue@: out) int",
    "fn: lmx_graph_eval_structural (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: given_code; c.Lmx@: expression; int: want_result; c.LmxWalkValue@: out; int: by_name) int")
rep("run", """    if: count = 0U
        return: lmx_graph_launch_structure_value(g, code, expression, want_result, out)
    data := lmx_graph_callee_data(g, code)
    if: data = code || c.lmx_graph_method(g, code) != 0
        # A Structure that keeps the reading over itself keeps it for a record with actuals too
        # (lmx_graph_eval_launch_given).""",
"""    if: count = 0U
        return: lmx_graph_launch_structure_value(g, code, expression, want_result, out, by_name)
    data := lmx_graph_callee_data(g, code, by_name)
    if: data = code || c.lmx_graph_method(g, code) != 0
        # A Structure that keeps the reading over itself keeps it for a record with actuals too
        # (lmx_graph_eval_launch_given).""")
rep("run", "            status := lmx_graph_launch_structure_values(g, code, values, count, bindings, want_result, out)",
    "            status := lmx_graph_launch_structure_values(g, code, values, count, bindings, want_result, out, by_name)")

# The diagnosis: the kernel computes the sign from the head name and the value it resolved to.
rep("run", """fn: lmx_graph_structural_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: expression) int
    c.Lmx@: data 0""",
"""fn: lmx_graph_structural_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: expression; char@: head_name; @: resolved) int
    int: by_name lmx_graph_head_bound(g, head_name, resolved)
    c.Lmx@: data 0""")
rep("run", """    if: c.lmx_graph_kind(g, (cast: (@) code)) != 4
        return: 1
    data := lmx_graph_callee_data(g, code)
    if: data = code || c.lmx_graph_method(g, code) != 0
        return: 0""",
"""    if: c.lmx_graph_kind(g, (cast: (@) code)) != 4
        return: 1
    # The same data as the launch (lmx_graph_callee_data, with the sign of the head).
    data := lmx_graph_callee_data(g, code, by_name)
    if: data = code || c.lmx_graph_method(g, code) != 0
        return: 0""")

# The record without actuals and the receiver call.
rep("run", """fn: lmx_graph_call_data (c.LmxGraph@: g; c.Lmx@: given_data; c.Lmx@: given_code; int: shorthand) int
    c.LmxWalkValue: result
    if: shorthand = 0 && given_data = 0
        return: 5
    c.lmx_walk_value_clear(@ result)
    if: shorthand != 0
        return: lmx_graph_launch_structure_value(g, given_code, 0, 0, @ result)""",
"""fn: lmx_graph_call_data (c.LmxGraph@: g; c.Lmx@: given_data; c.Lmx@: given_code; int: shorthand) int
    c.LmxWalkValue: result
    if: shorthand = 0 && given_data = 0
        return: 5
    c.lmx_walk_value_clear(@ result)
    # The shorthand of a caller with no head read (the tests, the receiver call): C->parent as is, the flag 0 (S2). The
    # emitted record without actuals carries its flag through lmx_graph_eval_structural.
    if: shorthand != 0
        return: lmx_graph_launch_structure_value(g, given_code, 0, 0, @ result, 0)""")
rep("run", "fn: lmx_graph_launch_structure_values (c.LmxGraph@: g; c.Lmx@: given_code; c.LmxWalkValue@: supplied; size_t: count; size_t@: bindings; int: want_result; c.LmxWalkValue@: out) int",
    "fn: lmx_graph_launch_structure_values (c.LmxGraph@: g; c.Lmx@: given_code; c.LmxWalkValue@: supplied; size_t: count; size_t@: bindings; int: want_result; c.LmxWalkValue@: out; int: by_name) int")
rep("run", """    c.lmx_walk_value_clear(out)
    data := lmx_graph_callee_data(g, code)
    if: data = code || c.lmx_graph_method(g, code) != 0
        if: want_result != 0 || count != 0U
            return: 5""",
"""    c.lmx_walk_value_clear(out)
    data := lmx_graph_callee_data(g, code, by_name)
    if: data = code || c.lmx_graph_method(g, code) != 0
        if: want_result != 0 || count != 0U
            return: 5""")
rep("run", """fn: lmx_graph_launch_structure_value (c.LmxGraph@: g; c.Lmx@: given_code; c.Lmx@: args; int: want_result; c.LmxWalkValue@: out) int
    if: c.lmx_graph_count(args) != 0U
        return: 5
    return: lmx_graph_launch_structure_values(g, given_code, 0, 0U, 0, want_result, out)""",
"""fn: lmx_graph_launch_structure_value (c.LmxGraph@: g; c.Lmx@: given_code; c.Lmx@: args; int: want_result; c.LmxWalkValue@: out; int: by_name) int
    if: c.lmx_graph_count(args) != 0U
        return: 5
    return: lmx_graph_launch_structure_values(g, given_code, 0, 0U, 0, want_result, out, by_name)""")

# lmx_graph_eval_launch_record (no caller; the removal list) states the flag 0.
rep("run", "    return: lmx_graph_eval_structural(g, scope, (cast: (c.Lmx@) structure), (cast: (c.Lmx@) expression), 0, @ value)\n",
    "    return: lmx_graph_eval_structural(g, scope, (cast: (c.Lmx@) structure), (cast: (c.Lmx@) expression), 0, @ value, 0)\n")

# 4. The registry of the launch's data over the levels of the walk.
rep("run", """    c.Lmx@: holder 0
    size_t: field 0U
    int: dynamic 0
    int: receiver 0""",
"""    c.Lmx@: holder 0
    c.Lmx@: level 0
    c.Lmx@: below 0
    c.Lmx@: top 0
    size_t: field 0U
    int: dynamic 0
    int: receiver 0""")
rep("run", """            found := lmx_graph_work_data_visible(g, active_frame, (cast: (c.Lmx@) active_frame\\data), name, lmx_graph_field_limit(g, (cast: (c.Lmx@) active_frame\\data), (cast: (@) active_frame\\code)), dynamic, @ holder, @ at, @ field)""",
"""            # When the data are those the walk reaches from code (lmx_graph_walk_data), code stands under records of
            # modifiers in them: each record is a level of its own, searched first, nearest first, bounded by the branch
            # the climb came through; then the data, bounded by the record that holds code. For a direct field there is
            # no record; for data given apart from the walk the search is that of S1.
            found := 0U
            below := (cast: (c.Lmx@) active_frame\\code)
            level := 0
            if: below != 0 && lmx_graph_walk_data(g, below) = (cast: (c.Lmx@) active_frame\\data)
                level := (cast: (c.Lmx@) below\\parent)
            while: found = 0U && level != 0 && level != (cast: (c.Lmx@) active_frame\\data) && lmx_graph_walk_passes(g, level) != 0
                found := lmx_graph_work_data_visible(g, active_frame, level, name, lmx_graph_field_limit(g, level, (cast: (@) below)), dynamic, @ holder, @ at, @ field)
                if: found = 0U
                    below := level
                    level := (cast: (c.Lmx@) level\\parent)
                ---
            ---
            top := 0
            if: found != 0U
                # declared[0] keeps one convention (an entry row keeps the field of the data as written): the field of
                # the data that holds the chain of records.
                top := level
                while: top\\parent != 0 && (cast: (c.Lmx@) top\\parent) != (cast: (c.Lmx@) active_frame\\data)
                    top := (cast: (c.Lmx@) top\\parent)
                ---
                field := lmx_graph_field_limit(g, (cast: (c.Lmx@) active_frame\\data), (cast: (@) top))
            ---
            if: found = 0U
                found := lmx_graph_work_data_visible(g, active_frame, (cast: (c.Lmx@) active_frame\\data), name, lmx_graph_field_limit(g, (cast: (c.Lmx@) active_frame\\data), (cast: (@) below)), dynamic, @ holder, @ at, @ field)""")

# --- the emitter -------------------------------------------------------------------------------------------------------

# The entry route launches by parts with the data given: the flag 0, no bound read.
rep("tool", """l2_st: lmx_graph_application_head(l2_g, l2_es, lmx_graph_intern(\\"%.*s\\", %zuU), 0, @ l2_ev)""",
    """l2_st: lmx_graph_application_head(l2_g, l2_es, lmx_graph_intern(\\"%.*s\\", %zuU), 0, @ l2_ev, 0)""")
rep("tool", "        status := c.lmx_graph_application_head(g, scope, c.lmx_graph_intern(entry + start, stop - start), 0, @ target)\n",
    "        status := c.lmx_graph_application_head(g, scope, c.lmx_graph_intern(entry + start, stop - start), 0, @ target, 0)\n")

# The statement record: the flag is read where the head is read, at run time, and carried to the launch.
rep("tool", """    c.fprintf(f, "        @: void l2_v%d 0\\n        if: lmx_graph_application_head(l2_g, lmx_call_code, ", structure)""",
"""    # The flag of the head (lmx_graph_head_bound) is set by the kernel where the head is read, when the code runs; the
    # launch carries it (S2): the text does not derive the sign again.
    c.fprintf(f, "        @: void l2_v%d 0\\n        int: l2_b%d 0\\n        if: lmx_graph_application_head(l2_g, lmx_call_code, ", structure, structure)""")
rep("tool", """    c.fprintf(f, ", @ l2_v%d) != 0\\n            %s\\n", structure, leave_failure)
    if: status != 0
        return: status
    if: want_result != 0""",
"""    c.fprintf(f, ", @ l2_v%d, @ l2_b%d) != 0\\n            %s\\n", structure, structure, leave_failure)
    if: status != 0
        return: status
    if: want_result != 0""")
rep("tool", """            # [code]: the record alone; it selects its data (lmx_graph_call_data, shorthand).
            c.fprintf(f, "        if: lmx_graph_call_data(l2_g, 0, (cast: (@: Lmx) l2_v%d), 1) != 0\\n            %s\\n", structure, leave_failure)""",
"""            # [code]: the record alone -- the structural call with no actual: lmx_graph_eval_structural with expression
            # 0 (its branch to the one preparation) and the flag of its head (S2). lmx_graph_call_data keeps its C
            # signature for the tests and the entry route (Codex, LMX-OPUS-S2-EXPORT-DECISION-20261129-01).
            value := temps[0]
            temps[0] := temps[0] + 1
            c.fprintf(f, "        LmxWalkValue: l2_cv%d\\n        lmx_walk_value_clear(@ l2_cv%d)\\n        if: lmx_graph_eval_structural(l2_g, lmx_call_code, (cast: (@: Lmx) l2_v%d), 0, 0, @ l2_cv%d, l2_b%d) != 0\\n            %s\\n", value, value, structure, value, structure, leave_failure)""")
rep("tool", """            c.fprintf(f, "), 0, @ l2_cv%d) != 0\\n            %s\\n", value, leave_failure)""",
"""            c.fprintf(f, "), 0, @ l2_cv%d, l2_b%d) != 0\\n            %s\\n", value, structure, leave_failure)""")

# The diagnosis at translation: the same preparation; the kernel computes the sign from the name and its value.
rep("tool", """    diagnosis := c.lmx_graph_structural_diagnosis(g, scope, (cast: (c.Lmx@) target), actuals)""",
"""    diagnosis := c.lmx_graph_structural_diagnosis(g, scope, (cast: (c.Lmx@) target), actuals, name, (cast: (@) resolved))""")

out.mkdir(parents=True, exist_ok=True)
patch = []
for key, rel in REL.items():
    io.open(out / Path(rel).name, "w", encoding="utf-8", newline="").write(text[key])
    patch += difflib.unified_diff(base[key].splitlines(True), text[key].splitlines(True), "a/" + rel, "b/" + rel)
io.open(out / "s2.patch", "w", encoding="utf-8", newline="").write("".join(patch))
print("written", out)
