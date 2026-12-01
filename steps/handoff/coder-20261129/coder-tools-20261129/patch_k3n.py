"""Apply the K3n patch (a Structure result described by a block; step 21.7 K3, nested result) to the package's out/
copies, from the pristine base/ copies.

    python patch_k3n.py

Design (codex, CODER-K3-NESTED-DESIGN-20261124-01-ANSWER): the block is selected when the launch is prepared and the
frame keeps it in one field `result_description` (marked by lmx_gc_graph_frames); `frame\\result` stays for the scalar
and the reference. Every anchor must be found exactly once. LMX text is kept in raw strings (they hold backslashes).
"""
import hashlib
import shutil
from pathlib import Path

PKG = Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
           "w21-7-k3-structure-coder")
RUN = "selfbuild/src/l2src/lmx_graph_run.lm2"
GC = "selfbuild/src/l2src/lmx_gc_graph.lm2"
BUILD = "selfbuild/tools/build.lm2"

NEW_FUNCTIONS = r'''# The result the data of a structural launch describes as a Structure (the book #structure-result, #return-in-data;
# step 21.7 K3): the block its `return` record holds when every field of the block declares a place -- `return:` with
# `int: first`, `int: second` --, of one field or of several. Such a result is one Structure value: the one the body
# returns, when its fields are the described ones. The block describes no cell of the data. 0 when the record is of
# another shape. Nothing is executed.
fn: lmx_graph_data_structure (c.LmxGraph@: g; c.Lmx@: data) c.Lmx@
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: described 0
    size_t: i 0U
    if: state = 0 || data = 0 || c.lmx_graph_kind(g, (cast: (@) data)) != 4
        return: 0
    described := (cast: (c.Lmx@) c.lmx_graph_part(g, (cast: (@) data), (cast: (char@) state\w_return)))
    if: described = 0 || c.lmx_graph_kind(g, (cast: (@) described)) != 4 || c.lmx_graph_count(described) = 0U
        return: 0
    while: i < c.lmx_graph_count(described)
        if: c.lmx_graph_declaration_place_name(g, c.lmx_graph_get_in(g, described, i)) = 0
            return: 0
        i := i + 1U
    ---
    return: described

# Is the result of the live launch of code a Structure described by a block? Such a launch was opened with the block
# in its frame (lmx_graph_work_open_parts); a scalar or a reference result is the word of `frame\result`, alone. 1 or 0.
fn: lmx_graph_result_structure (c.LmxGraph@: g; c.Lmx@: code) int
    c.LmxActivation@: active (cast: (c.LmxActivation@) g\arena\activation)
    c.LmxGraphFrame@: frame 0
    if: active = 0 || active\code != code || active\frame = 0
        return: 0
    frame := (cast: (c.LmxGraphFrame@) active\frame)
    return: (cast: (int) (frame\result_description != 0))

# The block the live launch of code carries its Structure result under: the one selected when the launch was prepared,
# by its identity (a replacement of the data's `return` record during the call does not reach this call). 0 when the
# launch is not live or describes no Structure.
fn: lmx_graph_result_description (c.LmxGraph@: g; c.Lmx@: code) c.Lmx@
    c.LmxActivation@: active (cast: (c.LmxActivation@) g\arena\activation)
    c.LmxGraphFrame@: frame 0
    if: lmx_graph_result_structure(g, code) = 0
        return: 0
    active := (cast: (c.LmxActivation@) g\arena\activation)
    frame := (cast: (c.LmxGraphFrame@) active\frame)
    return: (cast: (c.Lmx@) frame\result_description)

# The result of a launch described by a block: the Structure the body returns, itself, when its fields are the
# described ones (lmx_graph_source_interface: the existing field walk; only its YES is a result -- NO is a mismatch,
# UNKNOWN proves nothing -- and no initializer runs). The transfer copies nothing: a returned reference keeps its
# target (the book #structure-result). A number or another kind is the unsuitable type (4). The Value stays as it is.
fn: lmx_graph_result_receive_structure (c.LmxGraph@: g; c.Lmx@: code; c.LmxWalkValue@: value) int
    c.Lmx@: described 0
    @: structure void 0
    int: answer c.LMX_IMPLEMENTS_UNKNOWN
    int: status 0
    if: value = 0 || value\present = 0
        return: 5
    described := lmx_graph_result_description(g, code)
    if: described = 0
        return: 5
    if: value\kind = c.LMX_WALK_VALUE_REFERENCE && c.lmx_graph_kind(g, (cast: (@) value\ref)) = 4
        structure := value\ref
    else:
        if: c.lmx_walk_value_materialize(g\arena, value, @ structure) != c.LMX_WALK_OK
            return: 4
        ---
    ---
    if: c.lmx_graph_kind(g, structure) != 4
        return: 4
    status := lmx_graph_source_interface(g, (cast: (c.Lmx@) structure), described, @ answer)
    if: status != c.LMX_WALK_OK
        return: 4
    if: answer != c.LMX_IMPLEMENTS_YES
        return: 4
    return: 0

'''

RUN_EDITS = [
    # The comment of lmx_graph_data_result no longer calls the block "not carried".
    (r'''# scalar of the profile and no reference. 0 when the data has no such record or its record is of another shape (a
# block of fields: a Structure result with several fields, which this launch does not carry yet). Nothing is executed.
''',
     r'''# scalar of the profile and no reference. 0 when the data has no such record or its record is of another shape (a
# block of places is a Structure result: lmx_graph_data_structure). Nothing is executed.
'''),
    # The new functions stand between the two readers of the data's result.
    (r'''end: lmx_graph_data_result

fn: lmx_graph_result_receive (''',
     r'''end: lmx_graph_data_result

''' + NEW_FUNCTIONS + r'''fn: lmx_graph_result_receive ('''),
    # The reception of a result described by a block.
    (r'''        return: 0
    ---
    ty := lmx_graph_result_type(g, code, @ abi, @ source)
    return: lmx_graph_result_receive_as(g, ty, abi, value)
''',
     r'''        return: 0
    ---
    # A result described by a block is the Structure the body returns (the book #structure-result; step 21.7 K3).
    if: lmx_graph_result_structure(g, code) != 0
        return: lmx_graph_result_receive_structure(g, code, value)
    ---
    ty := lmx_graph_result_type(g, code, @ abi, @ source)
    return: lmx_graph_result_receive_as(g, ty, abi, value)
'''),
    # The frame keeps the selected block.
    (r'''fn: lmx_graph_work_open_parts (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: data; c.Lmx@: body; char@: result; c.LmxGraphFrame@: frame) int''',
     r'''fn: lmx_graph_work_open_parts (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: data; c.Lmx@: body; char@: result; c.Lmx@: result_description; c.LmxGraphFrame@: frame) int'''),
    (r'''    frame\result := result
    frame\capacity := c.lmx_graph_count(data) + 8U
''',
     r'''    frame\result := result
    # The block a structural launch describes its Structure result with, selected before the frame was opened; the
    # collection marks it with the frame (lmx_gc_graph_frames).
    frame\result_description := result_description
    frame\capacity := c.lmx_graph_count(data) + 8U
'''),
    (r'''        return: lmx_graph_work_open_parts(g, code, data, c.lmx_graph_method_code(g, code), c.lmx_graph_word_text(g, c.lmx_graph_method_return(g, code)), frame)
return: lmx_graph_work_open_parts(g, code, data, code, 0, frame)
''',
     r'''        return: lmx_graph_work_open_parts(g, code, data, c.lmx_graph_method_code(g, code), c.lmx_graph_word_text(g, c.lmx_graph_method_return(g, code)), 0, frame)
return: lmx_graph_work_open_parts(g, code, data, code, 0, lmx_graph_data_structure(g, data), frame)
'''),
    # The structural launch names the third kind of the result it carries.
    (r'''# (lmx_graph_invoke_data_value) --, and the result its data describes (lmx_graph_data_result) is carried in out: a
# scalar of the profile as its typed value, `@` as a reference with the identity of what the body returned. want_result:
# the value of the call is consumed (1) or discarded (0). A consumed value with no described result is refused before''',
     r'''# (lmx_graph_invoke_data_value) --, and the result its data describes (lmx_graph_data_result) is carried in out: a
# scalar of the profile as its typed value, `@` as a reference with the identity of what the body returned, a block of
# places as the Structure the body returned, by its identity (lmx_graph_data_structure). want_result:
# the value of the call is consumed (1) or discarded (0). A consumed value with no described result is refused before'''),
    # The launch carries a result when either field of its frame is set.
    (r'''        return: (cast: (int) (frame\result != 0))''',
     r'''        return: (cast: (int) (frame\result != 0 || frame\result_description != 0))'''),
    # The invocation receives the selected block, roots it, and does not mistake such a launch for a procedure.
    (r'''fn: lmx_graph_invoke_data_value (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: data; c.Lmx@: body; char@: result; @@: actuals; c.LmxWalkValue@: supplied; size_t: count; size_t@: bindings; c.LmxWalkValue@: out) int''',
     r'''fn: lmx_graph_invoke_data_value (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: data; c.Lmx@: body; char@: result; c.Lmx@: result_description; @@: actuals; c.LmxWalkValue@: supplied; size_t: count; size_t@: bindings; c.LmxWalkValue@: out) int'''),
    (r'''    c.LmxExecutionRoots: supplied_roots
    c.LmxExecutionRoots@: roots_mark 0
''',
     r'''    c.LmxExecutionRoots: supplied_roots
    c.LmxExecutionRoots: description_roots
    c.LmxExecutionRoots@: roots_mark 0
'''),
    (r'''    if: count > width
        return: 5
    if: result != 0
        # The reference result (`return: @`) belongs to a structural launch alone''',
     r'''    if: count > width
        return: 5
    # A result described by a block belongs to a structural launch alone, as the reference result does.
    if: result_description != 0 && (body != code || data = code)
        return: 5
    if: result != 0
        # The reference result (`return: @`) belongs to a structural launch alone'''),
    (r'''    c.lmx_execution_roots_push(g\arena, @ data_roots, 0, 0U, 0, 0U, (cast: (@) data), 0)
    c.lmx_execution_roots_push(g\arena, @ actual_roots, (cast: (@) values), width, refs, width, (cast: (@) code), 0)
    while: i < count && status = 0
''',
     r'''    c.lmx_execution_roots_push(g\arena, @ data_roots, 0, 0U, 0, 0U, (cast: (@) data), 0)
    # The selected block stays live from its selection until the frame holds it (lmx_gc_graph_frames marks the frame's).
    if: result_description != 0
        c.lmx_execution_roots_push(g\arena, @ description_roots, 0, 0U, 0, 0U, (cast: (@) result_description), 0)
        ---
    c.lmx_execution_roots_push(g\arena, @ actual_roots, (cast: (@) values), width, refs, width, (cast: (@) code), 0)
    while: i < count && status = 0
'''),
    (r'''(result = 0 || c.lmx_graph_method(g, code) != 0)''',
     r'''((result = 0 && result_description = 0) || c.lmx_graph_method(g, code) != 0)'''),
    (r'''                status := lmx_graph_work_open_parts(g, code, data, body, result, @ frame)''',
     r'''                status := lmx_graph_work_open_parts(g, code, data, body, result, result_description, @ frame)'''),
    # The three callers of the FN pool and the launch by parts carry no block.
    (r'''c.lmx_graph_word_text(g, c.lmx_graph_method_return(g, code)), actuals, 0, count, 0, out)''',
     r'''c.lmx_graph_word_text(g, c.lmx_graph_method_return(g, code)), 0, actuals, 0, count, 0, out)'''),
    (r'''c.lmx_graph_word_text(g, c.lmx_graph_method_return(g, code)), actuals, 0, count, bindings, out)''',
     r'''c.lmx_graph_word_text(g, c.lmx_graph_method_return(g, code)), 0, actuals, 0, count, bindings, out)'''),
    (r'''c.lmx_graph_word_text(g, c.lmx_graph_method_return(g, code)), 0, actuals, count, bindings, out)''',
     r'''c.lmx_graph_word_text(g, c.lmx_graph_method_return(g, code)), 0, 0, actuals, count, bindings, out)'''),
    (r'''        status := lmx_graph_invoke_data_value(g, code, data, code, result, 0, values, count, bindings, out)''',
     r'''        status := lmx_graph_invoke_data_value(g, code, data, code, result, 0, 0, values, count, bindings, out)'''),
    # The structural launch selects the block when it is prepared.
    (r'''    @: description void 0
    char@: result 0
    int: status 0
    if: out = 0 || c.lmx_graph_kind(g, (cast: (@) code)) != 4
''',
     r'''    @: description void 0
    c.Lmx@: described 0
    char@: result 0
    int: status 0
    if: out = 0 || c.lmx_graph_kind(g, (cast: (@) code)) != 4
'''),
    (r'''    if: want_result != 0 && result = 0
        return: 5
    status := lmx_graph_invoke_data_value(g, code, data, code, result, 0, 0, 0U, 0, out)
''',
     r'''    # A block of places describes a Structure result (the book #structure-result; step 21.7 K3): the block is selected
    # here, as the launch is prepared, and the frame keeps it; the reception is lmx_graph_result_receive_structure.
    if: result = 0
        described := lmx_graph_data_structure(g, data)
    ---
    if: want_result != 0 && result = 0 && described = 0
        return: 5
    status := lmx_graph_invoke_data_value(g, code, data, code, result, described, 0, 0, 0U, 0, out)
'''),
]

GC_EDITS = [
    (r'''        status := lmx_gc_note(status, lmx_gc_mark_value(arena, (cast: (@) frame\data), gen, 0))
        status := lmx_gc_note(status, lmx_gc_mark_value(arena, (cast: (@) frame\body), gen, 0))
''',
     r'''        status := lmx_gc_note(status, lmx_gc_mark_value(arena, (cast: (@) frame\data), gen, 0))
        # The block a structural launch selected for its Structure result (the book #structure-result; step 21.7 K3).
        status := lmx_gc_note(status, lmx_gc_mark_value(arena, (cast: (@) frame\result_description), gen, 0))
        status := lmx_gc_note(status, lmx_gc_mark_value(arena, (cast: (@) frame\body), gen, 0))
'''),
]

# The record is written by the tool (lmx_arena.h.lm1): the text holds the two characters backslash and n.
BUILD_EDITS = [
    (r'''    @: char result\n    # Code or own data may still publish computed local declarations.\n''',
     r'''    @: char result\n    # The block a structural launch describes its Structure result with (the book #structure-result): selected when\n'''
     r'''    # the frame is opened, kept by its identity and marked with the frame (lmx_gc_graph_frames). 0 for a scalar, a\n'''
     r'''    # reference and no result.\n    @: Lmx result_description\n    # Code or own data may still publish computed local declarations.\n'''),
]


def apply(rel, edits):
    shutil.copyfile(PKG / "base" / rel, PKG / "out" / rel)
    text = (PKG / "out" / rel).read_bytes().decode("utf-8")
    for number, (old, new) in enumerate(edits, 1):
        count = text.count(old)
        if count != 1:
            raise SystemExit("%s edit %d: anchor found %d times:\n%s" % (rel, number, count, old[:200]))
        text = text.replace(old, new)
    (PKG / "out" / rel).write_bytes(text.encode("utf-8"))
    base = (PKG / "base" / rel).read_bytes()
    print("%s: %d edits; base %s… -> out %s…; lines %d -> %d" % (
        rel, len(edits), hashlib.sha256(base).hexdigest()[:16], hashlib.sha256(text.encode("utf-8")).hexdigest()[:16],
        base.count(b"\n"), text.count("\n")))


def main():
    apply(RUN, RUN_EDITS)
    apply(GC, GC_EDITS)
    apply(BUILD, BUILD_EDITS)


if __name__ == "__main__":
    main()
