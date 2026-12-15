"""opus, 2026-11-29: the kernel part of S1 of the structural-call design (dev/structural_call/opus/DESIGN-STRUCTURAL-CALL.md
§4.2, agreed by Fable on draft 9): a dry copy of selfbuild/src/l2src/lmx_graph_run.lm2 with
  1. one place sign for both branches of lmx_graph_input_next; a declaration under modifiers that declares no place (a
     Structure) takes a formal number and no ordinal, no input and no frame row;
  2. lmx_graph_data_visible: the declarations a short name sees in a data block -- the fields before a bound, in
     written order, a qualifier record expanded into its declarations, the last one answering;
  3. the bound at the two short-name lookups by records: the registry of the launch's data (the position of the
     launched code in it) and each lexical level (the position of the branch the climb came up through).
The places of a launch's own data stay inputs (frame arguments): the capture at entry keeps lmx_graph_work_data_find.

    python -I make_s1_kernel.py REPO OUT_DIR
writes OUT_DIR/lmx_graph_run.lm2 and OUT_DIR/s1-kernel.patch (a diff against REPO's file); REPO is not changed.
"""
import difflib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
rel = "selfbuild/src/l2src/lmx_graph_run.lm2"
base = io.open(repo / rel, encoding="utf-8", newline="").read()
s = base


def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        raise SystemExit("not unique (%d): %r" % (n, old[:90]))
    s = s.replace(old, new)


# 1. The place sign and the modifier branch of lmx_graph_input_next.
rep("""# The one pass over the inputs of a data block (step 21.7 K2): each call answers the next input and moves the cursor; 0
# ends the pass. The fields are taken in written order. A field whose modifiers take declarations (lmx_graph_marked_count)
# gives each of them as an input of its own (lmx_graph_declared_at): its position is the arguments of the modifiers and
# its index there; any other field is one place, an input when it declares a place whose name is not `return` (the book
# #fn-signature: `return` describes a result and is no input; #binding-places, Р146; lmx_graph_binding_name names the
# place once). Structures, callables and executable records declare no place, stay visible by name
# (lmx_graph_space_declarations) and are no input.""",
"""# Does a declaration of this name and place sign give an input (lmx_graph_input_next)? It declares a place whose name is
# not `return` (the book #fn-signature: `return` describes a result and is no input; #binding-places, Р146). One sign for a
# field and for a declaration given to modifiers. 1 or 0.
fn: lmx_graph_input_place (c.LmxGraphState@: state; char@: name; int: place) int
    if: state != 0 && name != 0 && name != state\\w_return && place != 0
        return: 1
    return: 0

# The one pass over the inputs of a data block (step 21.7 K2): each call answers the next input and moves the cursor; 0
# ends the pass. The fields are taken in written order. A field whose modifiers take declarations (lmx_graph_marked_count)
# gives each of them that declares a place as an input of its own (lmx_graph_declared_at): its position is the arguments
# of the modifiers and its index there; any other field is one place, an input when it declares a place whose name is not
# `return` -- the one sign lmx_graph_input_place for both (lmx_graph_binding_name names the place once). Structures,
# callables and executable records declare no place and are no input, under modifiers too (the book
# #declaration-selection: a nested user Structure does not become a formal parameter): a Structure is visible by its
# declaration in the data (lmx_graph_data_visible), a callable by lmx_graph_space_declarations.""")

rep("""            raw := c.lmx_graph_get_in(g, input\\holder, input\\at)
            input\\declared := raw
            input\\slot := cursor\\field
            input\\ordinal := cursor\\ordinal
            input\\formal := cursor\\formal
            input\\name := lmx_graph_binding_name(g, data, raw, 1, @ place)
            cursor\\ordinal := cursor\\ordinal + 1U
            cursor\\formal := cursor\\formal + 1U
            cursor\\declared := cursor\\declared + 1U
            if: cursor\\declared = marked
                cursor\\declared := 0U
                cursor\\field := cursor\\field + 1U
            ---
            return: 1
        ---""",
"""            raw := c.lmx_graph_get_in(g, input\\holder, input\\at)
            name := lmx_graph_binding_name(g, data, raw, 1, @ place)
            input\\slot := cursor\\field
            input\\formal := cursor\\formal
            cursor\\formal := cursor\\formal + 1U
            cursor\\declared := cursor\\declared + 1U
            if: cursor\\declared = marked
                cursor\\declared := 0U
                cursor\\field := cursor\\field + 1U
            ---
            # A declaration that declares no place keeps its formal number (lmx_graph_formal_width counts it) and takes
            # no ordinal: the positional actuals go to the places alone (lmx_graph_bind_fields_mode reads input\\formal).
            if: lmx_graph_input_place(state, name, place) != 0
                input\\declared := raw
                input\\ordinal := cursor\\ordinal
                input\\name := name
                cursor\\ordinal := cursor\\ordinal + 1U
                return: 1
            ---
            continue
        ---""")

rep("""        if: state != 0 && name != 0 && name != state\\w_return && place != 0
            input\\holder := data""",
"""        if: lmx_graph_input_place(state, name, place) != 0
            input\\holder := data""")

# 2. The code role, shared by the two record lookups of a frame.
rep("""    int: code_role 0
    char@: declared 0
    c.LmxActivation@: active (cast: (c.LmxActivation@) g\\arena\\activation)
    c.LmxGraphFrame@: enclosing frame
    if: enclosing != 0
        code_role := lmx_graph_code_within(g, (cast: (c.Lmx@) enclosing\\body), owner)
    while: active != 0 && code_role = 0
        if: active\\frame != 0
            enclosing := (cast: (c.LmxGraphFrame@) active\\frame)
            code_role := lmx_graph_code_within(g, (cast: (c.Lmx@) enclosing\\body), owner)
        ---
        active := c.lmx_activation_next(active)
    ---
    if: code_role = 0
        return: lmx_graph_data_find_scope(g, owner, name, 1, 0U, slot, dynamic, 0)""",
"""    int: code_role lmx_graph_work_code_role(g, frame, owner)
    char@: declared 0
    if: code_role = 0
        return: lmx_graph_data_find_scope(g, owner, name, 1, 0U, slot, dynamic, 0)""")

rep("""fn: lmx_graph_work_data_find (c.LmxGraph@: g; c.LmxGraphFrame@: frame; c.Lmx@: owner; char@: name; size_t@: slot) size_t
    return: lmx_graph_work_data_find_scope(g, frame, owner, name, slot, 0)
""",
"""fn: lmx_graph_work_data_find (c.LmxGraph@: g; c.LmxGraphFrame@: frame; c.Lmx@: owner; char@: name; size_t@: slot) size_t
    return: lmx_graph_work_data_find_scope(g, frame, owner, name, slot, 0)

# Is owner code of frame or of a live activation (lmx_graph_code_within over their bodies)? Then its places answer
# through reached rows. 1 or 0.
fn: lmx_graph_work_code_role (c.LmxGraph@: g; c.LmxGraphFrame@: frame; c.Lmx@: owner) int
    int: code_role 0
    c.LmxActivation@: active (cast: (c.LmxActivation@) g\\arena\\activation)
    c.LmxGraphFrame@: enclosing frame
    if: enclosing != 0
        code_role := lmx_graph_code_within(g, (cast: (c.Lmx@) enclosing\\body), owner)
    while: active != 0 && code_role = 0
        if: active\\frame != 0
            enclosing := (cast: (c.LmxGraphFrame@) active\\frame)
            code_role := lmx_graph_code_within(g, (cast: (c.Lmx@) enclosing\\body), owner)
        ---
        active := c.lmx_activation_next(active)
    ---
    return: code_role

# The short-name lookup of name in owner by its records, for the registry of a launch's data and for a lexical level
# (lmx_graph_select_binding, lmx_graph_lexical_binding): over code of a live frame as lmx_graph_work_data_find_scope;
# over data, the declarations before limit (lmx_graph_data_visible), the last one answering. holder and slot say where
# the declaration stands; field is the field of owner that gives it -- the declaration itself, or the record of the
# modifiers it is given to, which carries their marks (private, const) for the readers of the selected record. 1 when one
# answers (more for code, as there); 0 for none.
fn: lmx_graph_work_data_visible (c.LmxGraph@: g; c.LmxGraphFrame@: frame; c.Lmx@: owner; char@: name; size_t: limit; int: dynamic; c.Lmx@@: holder; size_t@: slot; size_t@: field) size_t
    size_t: found 0U
    holder[0] := owner
    if: lmx_graph_work_code_role(g, frame, owner) != 0
        found := lmx_graph_work_data_find_scope(g, frame, owner, name, slot, dynamic)
        field[0] := slot[0]
        return: found
    if: lmx_graph_data_visible(g, owner, name, limit, dynamic, holder, slot, field) = 0U
        return: 0U
    return: 1U
""")

# 3. lmx_graph_data_visible and the bound, after lmx_graph_data_find_scope.
rep("""    if: places != 0U
        at_out[0] := count
        return: places + found
    return: found
end: lmx_graph_data_find_scope
""",
"""    if: places != 0U
        at_out[0] := count
        return: places + found
    return: found
end: lmx_graph_data_find_scope

# The declarations of name a short name sees in data (the author 2026-11-29: «Обходчик с его namespace вперед вообще
# ничего никогда не видит»; at run time only declarations give names, the declarations of Structures in data among them;
# every receiver lies in the graph as written): the fields of data before limit, in written order, and the field at
# limit itself -- the branch that holds the reading code: a declaration answers its own name from its start, so a body
# calls itself (the author: «проверьте что упоминание себя работает, для рекурсии точно работает»); a field whose
# modifiers take declarations (lmx_graph_marked_count) gives each of them, the record of the modifiers giving no name
# itself (lmx_graph_binding_name, mode 1) -- before limit only: a record of modifiers that holds the reading code was
# searched on its own level, bounded by the declaration the climb came up through. The last declaration seen answers: a
# repeated declaration shadows the earlier one (Astra, B11); an explicit path selects an occurrence by index instead
# (lmx_graph_step_index). holder and at say where it stands -- the declaration is lmx_graph_get_in(g, holder[0], at[0]) --,
# field the field of data that gives it (the declaration, or the record of its modifiers). The number seen; 0 for none.
fn: lmx_graph_data_visible (c.LmxGraph@: g; c.Lmx@: data; char@: name; size_t: limit; int: dynamic; c.Lmx@@: holder; size_t@: at; size_t@: field) size_t
    c.Lmx@: inner 0
    size_t: where 0U
    size_t: count 0U
    size_t: marked 0U
    size_t: i 0U
    size_t: j 0U
    size_t: seen 0U
    int: place 0
    holder[0] := 0
    at[0] := 0U
    field[0] := 0U
    if: g = 0 || name = 0 || c.lmx_graph_kind(g, (cast: (@) data)) != 4
        return: 0U
    count := c.lmx_graph_count(data)
    if: limit < count
        count := limit + 1U
    while: i < count
        if: dynamic = 0 || lmx_graph_field_private(g, data, i) = 0
            marked := lmx_graph_marked_count(g, data, i)
            if: marked = 0U
                if: lmx_graph_binding_name(g, data, c.lmx_graph_get_in(g, data, i), 1, @ place) = name
                    holder[0] := data
                    at[0] := i
                    field[0] := i
                    seen := seen + 1U
                ---
            ---
            if: marked != 0U && i < limit
                j := 0U
                while: j < marked
                    if: c.lmx_graph_declared_at(g, data, i, j, @ inner, @ where) = 0
                        if: lmx_graph_binding_name(g, data, c.lmx_graph_get_in(g, inner, where), 1, @ place) = name
                            holder[0] := inner
                            at[0] := where
                            field[0] := i
                            seen := seen + 1U
                        ---
                    ---
                    j := j + 1U
                ---
            ---
        ---
        i := i + 1U
    ---
    return: seen

# The position among the fields of owner of child -- the branch a lookup climbs from, the bound of lmx_graph_data_visible
# on that level; the count of owner when child is none of its fields (no bound).
fn: lmx_graph_field_limit (c.LmxGraph@: g; c.Lmx@: owner; @: child) size_t
    size_t: count c.lmx_graph_count(owner)
    size_t: i 0U
    if: child = 0
        return: count
    while: i < count
        if: c.lmx_graph_get_in(g, owner, i) = child
            return: i
        i := i + 1U
    return: count
""")

# 4. The registry of the launch's data: bounded by the position of the launched code.
rep("""    size_t: slot 0U
    size_t: at 0U
    size_t: found 0U
    int: dynamic 0
    int: receiver 0
    selected[0] := 0""",
"""    size_t: slot 0U
    size_t: at 0U
    size_t: found 0U
    c.Lmx@: holder 0
    size_t: field 0U
    int: dynamic 0
    int: receiver 0
    selected[0] := 0""")

rep("""            found := lmx_graph_work_data_find_scope(g, active_frame, (cast: (c.Lmx@) active_frame\\data), name, @ at, dynamic)
            if: found > 1U
                return: 0
            if: found = 1U
                declared[0] := c.lmx_graph_get_in(g, (cast: (c.Lmx@) active_frame\\data), at)
                status[0] := lmx_graph_binding_read(g, (cast: (c.Lmx@) active_frame\\data), at, prepare, @ value)""",
"""            # Only the declarations written before the launched code answer (lmx_graph_data_visible): the walker never
            # sees ahead; the inputs, the arguments of the frame, answered above as rows.
            found := lmx_graph_work_data_visible(g, active_frame, (cast: (c.Lmx@) active_frame\\data), name, lmx_graph_field_limit(g, (cast: (c.Lmx@) active_frame\\data), (cast: (@) active_frame\\code)), dynamic, @ holder, @ at, @ field)
            if: found > 1U
                return: 0
            if: found = 1U
                # The record the level gives -- the declaration or the record of its modifiers, whose marks the readers
                # of declared[0] take (lmx_graph_lexical_private); the value is read where the declaration stands.
                declared[0] := c.lmx_graph_get_in(g, (cast: (c.Lmx@) active_frame\\data), field)
                status[0] := lmx_graph_binding_read(g, holder, at, prepare, @ value)""")

rep("""                if: value = 0 && prepare != 0 && dynamic = 0 && active_frame\\data = c.lmx_graph_method_data(g, active_frame\\code)""",
"""                if: value = 0 && prepare != 0 && dynamic = 0 && holder = (cast: (c.Lmx@) active_frame\\data) && active_frame\\data = c.lmx_graph_method_data(g, active_frame\\code)""")

# 5. The lexical levels: bounded by the position of the branch the climb came up through.
rep("""    c.Lmx@: current scope
    c.Lmx@: launched 0
    c.Lmx@: part 0""",
"""    c.Lmx@: current scope
    c.Lmx@: below 0
    c.Lmx@: holder 0
    size_t: field 0U
    c.Lmx@: launched 0
    c.Lmx@: part 0""")

rep("""        found := 0U
        if: current != launched
            found := lmx_graph_work_data_find(g, active_frame, current, name, @ at)
        if: found > 1U
            return: 0
        if: found = 1U
            declared[0] := c.lmx_graph_get_in(g, current, at)
            status[0] := lmx_graph_binding_read(g, current, at, prepare, @ value)""",
"""        # On each level only the declarations written before the branch that holds the reading code answer
        # (lmx_graph_data_visible); the first level has no branch below it.
        found := 0U
        if: current != launched
            found := lmx_graph_work_data_visible(g, active_frame, current, name, lmx_graph_field_limit(g, current, (cast: (@) below)), 0, @ holder, @ at, @ field)
        if: found > 1U
            return: 0
        if: found = 1U
            declared[0] := c.lmx_graph_get_in(g, current, field)
            status[0] := lmx_graph_binding_read(g, holder, at, prepare, @ value)""")

rep("""        current := (cast: (c.Lmx@) current\\parent)
    ---
    return: 0

# The receiver's side of private""",
"""        below := current
        current := (cast: (c.Lmx@) current\\parent)
    ---
    return: 0

# The receiver's side of private""")

out.mkdir(parents=True, exist_ok=True)
io.open(out / "lmx_graph_run.lm2", "w", encoding="utf-8", newline="").write(s)
diff = difflib.unified_diff(base.splitlines(True), s.splitlines(True), "a/" + rel, "b/" + rel)
io.open(out / "s1-kernel.patch", "w", encoding="utf-8", newline="").write("".join(diff))
print("written", out)
