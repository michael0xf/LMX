"""opus, 2026-11-29: S2 of the structural-call design (dev/structural_call/opus/DESIGN-STRUCTURAL-CALL.md §5, agreed by
Fable with the conditions of section 21 of his review): the two rules -- the namespace gives a name by its declaration,
and code.parent = data -- in the kernel and the emitter, over the published S1 (fcb185723).
  1. lmx_graph_walk_passes: the step of the walk -- a record of modifiers, as a field of its parent (lmx_graph_marked_count
     not 0 for it), is passed; the same sign expands a record in the search of S1.
  2. lmx_graph_callee_data(g, code, by_name): no exception for parent 0; a head bound to the declaration itself walks from
     C->parent through the records of modifiers to the first node that is none; any other head takes C->parent as is.
  3. lmx_graph_head_bound: the sign of a head bound to the declaration itself -- a word, the value read is the Structure
     itself (lmx_graph_target(raw) = raw) and it bears the written name; set where the head is read
     (lmx_graph_application_head_bound), carried as a flag to the three users of lmx_graph_callee_data, at run time in
     the native route too.
  4. The registry of the launch's data searches the levels of the walk between code and data, nearest first, each
     bounded by the branch the climb came through.
The old names stay as wrappers with the flag 0 (the entry route, the explicit data, lmx_graph_eval_launch_record).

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
# the search of a short name (lmx_graph_data_visible). 1 or 0; 0 for a record with no parent.
fn: lmx_graph_walk_passes (c.LmxGraph@: g; c.Lmx@: record) int
    c.Lmx@: holder 0
    size_t: at 0U
    if: record = 0
        return: 0
    holder := (cast: (c.Lmx@) record\\parent)
    if: holder = 0
        return: 0
    at := lmx_graph_field_limit(g, holder, (cast: (@) record))
    if: at >= c.lmx_graph_count(holder) || lmx_graph_marked_count(g, holder, at) = 0U
        return: 0
    return: 1

# The data of a callee C (the book #call-receivers, #structural-call: the data of a call is the parent of the called
# target; the three general rules of plan v3). by_name: the head of the call is bound to the declaration of C itself (a
# short name, lmx_graph_head_bound) -- the namespace gave the name by the declaration, and a modifier does not change the
# root meaning of what it modifies: the walk from C->parent passes the records of modifiers (lmx_graph_walk_passes) to
# the first node that is none, the data that declare C; under `independent` C->parent is 0 (the builder) and the data
# are 0. Any other head -- a pointer, an explicit path, call(A C) -- takes C->parent as it is, 0 included. For a group
# written in a code record such as `@: C (...)` at R0 that is the record (Р148). An FN-pool object and a Structure
# written inside an fn/sub declaration (lmx_graph_fn_written_within) give C itself: they keep the reading over themselves
# until K6.
fn: lmx_graph_callee_data (c.LmxGraph@: g; c.Lmx@: code; int: by_name) c.Lmx@
    if: code = 0 || lmx_graph_fn_written_within(g, code) != 0
        return: code
    if: by_name != 0
        return: lmx_graph_walk_data(g, code)
    return: (cast: (c.Lmx@) code\\parent)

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
""")

# 3. The sign of the head and lmx_graph_application_head_bound.
rep("run", """fn: lmx_graph_application_head (c.LmxGraph@: g; c.Lmx@: scope; char@: head_name; @: head_expr; @@: out) int
    @: raw void 0
    @: target void 0
    int: status 0
    if: out = 0
        return: 4
    out[0] := 0
""",
"""# Is the head of a call bound to the declaration of the Structure itself (S2: the DATA of such a call are the data that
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

fn: lmx_graph_application_head (c.LmxGraph@: g; c.Lmx@: scope; char@: head_name; @: head_expr; @@: out) int
    int: bound 0
    return: lmx_graph_application_head_bound(g, scope, head_name, head_expr, out, @ bound)

# lmx_graph_application_head, and bound[0] says whether the head is bound to the declaration itself
# (lmx_graph_head_bound): the flag the launch carries to lmx_graph_callee_data. The native route asks this function at
# run time; the emitted text does not derive the sign again.
fn: lmx_graph_application_head_bound (c.LmxGraph@: g; c.Lmx@: scope; char@: head_name; @: head_expr; @@: out; int@: bound) int
    @: raw void 0
    @: target void 0
    int: status 0
    if: out = 0 || bound = 0
        return: 4
    out[0] := 0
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
    bound[0] := lmx_graph_head_bound(g, head_name, raw)
    return: 0
end: lmx_graph_application_head_bound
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
"""    status := lmx_graph_application_head_bound(g, scope, name, head, @ target, @ bound)
    if: status != 0
        return: status
    if: c.lmx_graph_fn_result(g, target) != 0
        if: want_result != 0 && c.lmx_graph_has_result(g, (cast: (c.Lmx@) target)) = 0
            return: 5
        return: lmx_graph_eval_call_value(g, scope, args, (cast: (c.Lmx@) target), out)
    return: lmx_graph_eval_structural_by(g, scope, (cast: (c.Lmx@) target), (cast: (c.Lmx@) args), want_result, out, bound)
end: lmx_graph_eval_application_value""")

# The structural call with the flag; the old name keeps the flag 0.
rep("run", """fn: lmx_graph_eval_structural (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: given_code; c.Lmx@: expression; int: want_result; c.LmxWalkValue@: out) int
    c.Lmx@: code (cast: (c.Lmx@) c.lmx_graph_target(g, (cast: (@) given_code)))""",
"""fn: lmx_graph_eval_structural (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: given_code; c.Lmx@: expression; int: want_result; c.LmxWalkValue@: out) int
    return: lmx_graph_eval_structural_by(g, scope, given_code, expression, want_result, out, 0)

# lmx_graph_eval_structural with the flag of its head (lmx_graph_head_bound): by_name chooses the data the walk gives
# (lmx_graph_callee_data).
fn: lmx_graph_eval_structural_by (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: given_code; c.Lmx@: expression; int: want_result; c.LmxWalkValue@: out; int: by_name) int
    c.Lmx@: code (cast: (c.Lmx@) c.lmx_graph_target(g, (cast: (@) given_code)))""")
rep("run", """    if: count = 0U
        return: lmx_graph_launch_structure_value(g, code, expression, want_result, out)
    data := lmx_graph_callee_data(g, code)
    if: data = code || c.lmx_graph_method(g, code) != 0
        # A Structure that keeps the reading over itself keeps it for a record with actuals too
        # (lmx_graph_eval_launch_given).""",
"""    if: count = 0U
        return: lmx_graph_launch_structure_value_by(g, code, expression, want_result, out, by_name)
    data := lmx_graph_callee_data(g, code, by_name)
    if: data = code || c.lmx_graph_method(g, code) != 0
        # A Structure that keeps the reading over itself keeps it for a record with actuals too
        # (lmx_graph_eval_launch_given).""")
rep("run", "            status := lmx_graph_launch_structure_values(g, code, values, count, bindings, want_result, out)",
    "            status := lmx_graph_launch_structure_values(g, code, values, count, bindings, want_result, out, by_name)")
rep("run", "    return: status\nend: lmx_graph_eval_structural\n", "    return: status\nend: lmx_graph_eval_structural_by\n")

# The diagnosis with the flag.
rep("run", """fn: lmx_graph_structural_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: expression) int
    c.Lmx@: data 0""",
"""fn: lmx_graph_structural_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: expression) int
    return: lmx_graph_structural_diagnosis_by(g, scope, code, expression, 0)

# lmx_graph_structural_diagnosis with the flag of the head (lmx_graph_head_bound): the same data as the launch.
fn: lmx_graph_structural_diagnosis_by (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: expression; int: by_name) int
    c.Lmx@: data 0""")
rep("run", """    if: c.lmx_graph_kind(g, (cast: (@) code)) != 4
        return: 1
    data := lmx_graph_callee_data(g, code)
    if: data = code || c.lmx_graph_method(g, code) != 0
        return: 0""",
"""    if: c.lmx_graph_kind(g, (cast: (@) code)) != 4
        return: 1
    data := lmx_graph_callee_data(g, code, by_name)
    if: data = code || c.lmx_graph_method(g, code) != 0
        return: 0""")

# The launch of a call without actuals and the receiver call.
rep("run", """fn: lmx_graph_call_data (c.LmxGraph@: g; c.Lmx@: given_data; c.Lmx@: given_code; int: shorthand) int
    c.LmxWalkValue: result
    if: shorthand = 0 && given_data = 0
        return: 5
    c.lmx_walk_value_clear(@ result)
    if: shorthand != 0
        return: lmx_graph_launch_structure_value(g, given_code, 0, 0, @ result)
    return: lmx_graph_launch_value(g, 0, given_data, 0, given_code, @ result)
end: lmx_graph_call_data""",
"""fn: lmx_graph_call_data (c.LmxGraph@: g; c.Lmx@: given_data; c.Lmx@: given_code; int: shorthand) int
    return: lmx_graph_call_data_by(g, given_data, given_code, shorthand, 0)

# lmx_graph_call_data with the flag of the head of the record `S()` (lmx_graph_head_bound): the shorthand runs over the
# data the walk gives (lmx_graph_callee_data).
fn: lmx_graph_call_data_by (c.LmxGraph@: g; c.Lmx@: given_data; c.Lmx@: given_code; int: shorthand; int: by_name) int
    c.LmxWalkValue: result
    if: shorthand = 0 && given_data = 0
        return: 5
    c.lmx_walk_value_clear(@ result)
    if: shorthand != 0
        return: lmx_graph_launch_structure_value_by(g, given_code, 0, 0, @ result, by_name)
    return: lmx_graph_launch_value(g, 0, given_data, 0, given_code, @ result)
end: lmx_graph_call_data_by""")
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
"""fn: lmx_graph_launch_structure_value (c.LmxGraph@: g; c.Lmx@: given_code; c.Lmx@: args; int: want_result; c.LmxWalkValue@: out) int
    return: lmx_graph_launch_structure_value_by(g, given_code, args, want_result, out, 0)

# lmx_graph_launch_structure_value with the flag of its head (lmx_graph_head_bound).
fn: lmx_graph_launch_structure_value_by (c.LmxGraph@: g; c.Lmx@: given_code; c.Lmx@: args; int: want_result; c.LmxWalkValue@: out; int: by_name) int
    if: c.lmx_graph_count(args) != 0U
        return: 5
    return: lmx_graph_launch_structure_values(g, given_code, 0, 0U, 0, want_result, out, by_name)""")

# 4. The registry of the launch's data over the levels of the walk.
rep("run", """    c.Lmx@: holder 0
    size_t: field 0U
    int: dynamic 0
    int: receiver 0""",
"""    c.Lmx@: holder 0
    c.Lmx@: level 0
    c.Lmx@: below 0
    c.Lmx@: owner 0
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
            if: below != 0
                level := (cast: (c.Lmx@) below\\parent)
            owner := (cast: (c.Lmx@) active_frame\\data)
            if: below != 0 && lmx_graph_walk_data(g, below) != owner
                level := 0
            while: found = 0U && level != 0 && level != (cast: (c.Lmx@) active_frame\\data) && lmx_graph_walk_passes(g, level) != 0
                found := lmx_graph_work_data_visible(g, active_frame, level, name, lmx_graph_field_limit(g, level, (cast: (@) below)), dynamic, @ holder, @ at, @ field)
                if: found = 0U
                    below := level
                    level := (cast: (c.Lmx@) level\\parent)
                else:
                    owner := level
                ---
            ---
            if: found = 0U
                found := lmx_graph_work_data_visible(g, active_frame, (cast: (c.Lmx@) active_frame\\data), name, lmx_graph_field_limit(g, (cast: (c.Lmx@) active_frame\\data), (cast: (@) below)), dynamic, @ holder, @ at, @ field)""")
rep("run", """                declared[0] := c.lmx_graph_get_in(g, (cast: (c.Lmx@) active_frame\\data), field)""",
"""                declared[0] := c.lmx_graph_get_in(g, owner, field)""")

# --- the emitter -------------------------------------------------------------------------------------------------------

# The statement record: the flag is read where the head is read, at run time, and carried to the launch.
rep("tool", """    c.fprintf(f, "        @: void l2_v%d 0\\n        if: lmx_graph_application_head(l2_g, lmx_call_code, ", structure)""",
"""    # The flag of the head (lmx_graph_head_bound) is set by the kernel where the head is read, when the code runs; the
    # launch carries it (S2): the text does not derive the sign again.
    c.fprintf(f, "        @: void l2_v%d 0\\n        int: l2_b%d 0\\n        if: lmx_graph_application_head_bound(l2_g, lmx_call_code, ", structure, structure)""")
rep("tool", """    c.fprintf(f, ", @ l2_v%d) != 0\\n            %s\\n", structure, leave_failure)
    if: status != 0
        return: status
    if: want_result != 0""",
"""    c.fprintf(f, ", @ l2_v%d, @ l2_b%d) != 0\\n            %s\\n", structure, structure, leave_failure)
    if: status != 0
        return: status
    if: want_result != 0""")
rep("tool", """            c.fprintf(f, "        if: lmx_graph_call_data(l2_g, 0, (cast: (@: Lmx) l2_v%d), 1) != 0\\n            %s\\n", structure, leave_failure)""",
"""            c.fprintf(f, "        if: lmx_graph_call_data_by(l2_g, 0, (cast: (@: Lmx) l2_v%d), 1, l2_b%d) != 0\\n            %s\\n", structure, structure, leave_failure)""")
rep("tool", """            c.fprintf(f, "        LmxWalkValue: l2_cv%d\\n        lmx_walk_value_clear(@ l2_cv%d)\\n        if: lmx_graph_eval_structural(l2_g, lmx_call_code, (cast: (@: Lmx) l2_v%d), (cast: (@: Lmx) ", value, value, structure)
            status := lm_graph_emit_address(g, f, scope, actuals)
            c.fprintf(f, "), 0, @ l2_cv%d) != 0\\n            %s\\n", value, leave_failure)""",
"""            c.fprintf(f, "        LmxWalkValue: l2_cv%d\\n        lmx_walk_value_clear(@ l2_cv%d)\\n        if: lmx_graph_eval_structural_by(l2_g, lmx_call_code, (cast: (@: Lmx) l2_v%d), (cast: (@: Lmx) ", value, value, structure)
            status := lm_graph_emit_address(g, f, scope, actuals)
            c.fprintf(f, "), 0, @ l2_cv%d, l2_b%d) != 0\\n            %s\\n", value, structure, leave_failure)""")

# The diagnosis at translation: the same preparation with the same sign.
rep("tool", """    diagnosis := c.lmx_graph_structural_diagnosis(g, scope, (cast: (c.Lmx@) target), actuals)""",
"""    # The same preparation as the launch, with the sign of the head (lmx_graph_head_bound) on the value the name resolves to.
    diagnosis := c.lmx_graph_structural_diagnosis_by(g, scope, (cast: (c.Lmx@) target), actuals, c.lmx_graph_head_bound(g, name, (cast: (@) resolved)))""")

out.mkdir(parents=True, exist_ok=True)
patch = []
for key, rel in REL.items():
    io.open(out / Path(rel).name, "w", encoding="utf-8", newline="").write(text[key])
    patch += difflib.unified_diff(base[key].splitlines(True), text[key].splitlines(True), "a/" + rel, "b/" + rel)
io.open(out / "s2.patch", "w", encoding="utf-8", newline="").write("".join(patch))
print("written", out)
