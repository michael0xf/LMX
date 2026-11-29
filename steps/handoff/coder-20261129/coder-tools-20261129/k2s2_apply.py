# coder: K2 S2 -- C(args) by the norm (2026-11-25). Exact replacements of whole blocks in three files of selfbuild;
# a block that is not found exactly as often as stated stops the script and nothing is written.
#   python -I k2s2_apply.py REPO_SELFBUILD [--check]
import io
import sys

root = sys.argv[1]
check = '--check' in sys.argv


def read(rel):
    text = io.open(root + '/' + rel, 'r', encoding='utf-8', newline='').read()
    assert '\r' not in text, rel
    return text


def swap(text, old, new, times=1):
    assert text.count(old) == times, (text.count(old), times, old[:90])
    return text.replace(old, new)


def block(text, start, stop):
    assert text.count(start) == 1, (start[:60], text.count(start))
    i = text.index(start)
    j = text.index(stop, i) + len(stop)
    return text[i:j]


# ---------------------------------------------------------------- kernel
k = read('src/l2src/lmx_graph_run.lm2')

# K1. the contract of a formal of DATA (the former lmx_graph_actual_contract takes the data part of a callable)
old = block(k, 'fn: lmx_graph_actual_contract (', '    return: 0\n')
new = swap(old, 'fn: lmx_graph_actual_contract (c.LmxGraph@: g; c.Lmx@: code; size_t: index) int',
           'fn: lmx_graph_data_contract (c.LmxGraph@: g; c.Lmx@: data; size_t: index) int')
new = swap(new, 'lmx_graph_formal_raw(g, c.lmx_graph_method_data(g, code), index)', 'lmx_graph_formal_raw(g, data, index)')
new += ('\n\n# The same for the i-th formal of the data part of the callable code.\n'
        'fn: lmx_graph_actual_contract (c.LmxGraph@: g; c.Lmx@: code; size_t: index) int\n'
        '    return: lmx_graph_data_contract(g, c.lmx_graph_method_data(g, code), index)')
k = swap(k, old, new)

# K2. the read of an actual by the contract of its formal (the former lmx_graph_read_actual_value takes the data)
old = block(k, 'fn: lmx_graph_read_actual_value (', 'end: lmx_graph_read_actual_value\n')
new = swap(old, 'fn: lmx_graph_read_actual_value (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; size_t: index;',
           'fn: lmx_graph_read_formal_value (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: data; size_t: index;')
new = swap(new, 'lmx_graph_actual_contract(g, code, index)', 'lmx_graph_data_contract(g, data, index)')
new = swap(new, 'lmx_graph_admit_value(g, code, c.lmx_graph_method_data(g, code), index, out, out)',
           'lmx_graph_admit_value(g, code, data, index, out, out)', 2)
new = swap(new, 'end: lmx_graph_read_actual_value', 'end: lmx_graph_read_formal_value')
new += ('\n\n# The same read for the i-th formal of the data part of the callable code.\n'
        'fn: lmx_graph_read_actual_value (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; size_t: index; @: raw; c.LmxWalkValue@: out) int\n'
        '    return: lmx_graph_read_formal_value(g, scope, code, c.lmx_graph_method_data(g, code), index, raw, out)\n'
        'end: lmx_graph_read_actual_value')
k = swap(k, old, new)

# K3. the effect of an actual by the contract of its formal (the former lmx_graph_actual_effect takes the data)
old = block(k, 'fn: lmx_graph_actual_effect (', 'lmx_graph_actual_contract(g, code, slot))\n')
new = swap(old, 'fn: lmx_graph_actual_effect (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: expression;',
           'fn: lmx_graph_data_effect (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: expression;')
new = swap(new, 'lmx_graph_actual_contract(g, code, slot)', 'lmx_graph_data_contract(g, data, slot)')
new += ('\n\n# The same question for the i-th actual given to the formal slot of the data part of the callable code.\n'
        'fn: lmx_graph_actual_effect (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: expression; size_t: i; size_t: slot) int\n'
        '    return: lmx_graph_data_effect(g, c.lmx_graph_method_data(g, code), expression, i, slot)')
k = swap(k, old, new)

# K4. the binder over the inputs of a data
BINDER = r'''# Bind the fields of a Structure to the inputs of data before any value is read (step 21.7 K2): the written actuals
# of a structural call (lmx_graph_pair_structural) and the fields of the one Structure an opened reading weighs
# (lmx_graph_pair_structural_opened), as lmx_graph_bind_formals binds actuals to the formals of a signature. The inputs
# are taken by the one pass (lmx_graph_input_next): the position of an input is its ordinal among the inputs, its number
# the number the formals of the data give it. A positional field takes the input of its position, a named actual
# `name := value` the input of that name, after which no positional field comes. An input is bound at most once, and an
# input declared `required` with no written default must be bound. code_actuals 1: the fields are actuals written in the
# code of a call -- a declaration among them is a form, one Structure at its position, and the name it declares is not
# looked up (the book #declaration-arguments; Р157); 0: they are the fields of a value -- a declaration gives the input of
# its name. bindings[i]: the formal number of the input of field i; seen[that number] 1 for a bound input (an array of
# the formal width); reason[0] 1 when a named field names no input. 0, or 5 for fields that bind no input; 4 without
# memory.
fn: lmx_graph_bind_inputs (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: fields; size_t@: bindings; int@: seen; int: code_actuals; int@: reason) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.LmxGraphInputCursor: cursor
    c.LmxGraphInput: input
    c.Lmx@: argument 0
    size_t@: numbers 0
    char@@: names 0
    @: raw void 0
    char@: name 0
    size_t: width lmx_graph_formal_width(g, data)
    size_t: count c.lmx_graph_count(fields)
    size_t: n 0U
    size_t: i 0U
    size_t: p 0U
    size_t: slot 0U
    int: named 0
    int: found 0
    int: next 1
    int: status 0
    if: state = 0 || bindings = 0 || seen = 0
        return: 5
    if: reason != 0
        reason[0] := 0
    ---
    numbers := (cast: (size_t@) c.calloc(width + 1U, sizeof(size_t)))
    names := (cast: (char@@) c.calloc(width + 1U, sizeof(char@)))
    if: numbers = 0 || names = 0
        c.free((cast: (@) numbers))
        c.free((cast: (@) names))
        return: 4
    cursor\field := 0U
    cursor\declared := 0U
    cursor\ordinal := 0U
    cursor\formal := 0U
    while: next = 1
        next := lmx_graph_input_next(g, data, @ cursor, @ input)
        if: next = 1
            numbers[n] := input\formal
            names[n] := input\name
            n := n + 1U
        ---
    ---
    if: next = 2
        status := 5
    while: i < count && status = 0
        raw := c.lmx_graph_get_in(g, fields, i)
        argument := (cast: (c.Lmx@) raw)
        slot := width
        name := 0
        if: c.lmx_graph_kind(g, raw) = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, argument, 0U)) = state\w_assign
            name := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, argument, 1U))
            if: c.lmx_graph_count(argument) != 3U || name = 0
                status := 5
            ---
        ---
        # A declaration among the fields of a value (`int: b 2`, `@: p M`) gives the input of its name.
        if: status = 0 && name = 0 && code_actuals = 0 && c.lmx_graph_slot_name(g, fields, i) != 0 && (c.lmx_graph_kind(g, raw) = 1 || c.lmx_graph_kind(g, raw) = 3 || c.lmx_graph_kind(g, raw) = 5 || c.lmx_graph_kind(g, raw) = 6 || c.lmx_graph_kind(g, raw) = 8 || c.lmx_graph_kind(g, raw) = 9 || (c.lmx_graph_kind(g, raw) = 4 && c.lmx_graph_declaration_place_name(g, raw) != 0))
            name := c.lmx_graph_slot_name(g, fields, i)
        ---
        if: status = 0
            if: name != 0
                found := 0
                p := 0U
                while: p < n && found = 0
                    if: names[p] = name
                        slot := numbers[p]
                        # A named actual on its own position counts as positional (the author's answer 4).
                        if: p != i || named != 0
                            named := 1
                        found := 1
                    p := p + 1U
                ---
                if: found = 0 && reason != 0
                    reason[0] := 1
                ---
            else:
                if: named != 0
                    status := 5
                if: status = 0 && i < n
                    slot := numbers[i]
                ---
            ---
            if: slot >= width
                status := 5
            if: status = 0
                if: seen[slot] != 0
                    status := 5
                else:
                    seen[slot] := 1
                    bindings[i] := slot
                ---
            ---
        ---
        i := i + 1U
    ---
    p := 0U
    while: p < n && status = 0
        if: seen[numbers[p]] = 0 && lmx_graph_formal_required(g, data, numbers[p]) != 0
            status := 5
        p := p + 1U
    ---
    c.free((cast: (@) numbers))
    c.free((cast: (@) names))
    return: status
end: lmx_graph_bind_inputs

'''
k = swap(k, 'end: lmx_graph_bind_formals\n\n', 'end: lmx_graph_bind_formals\n\n' + BINDER)

# K5. the pair as written over the inputs: the former lmx_graph_pair_written over the data and its inputs
# (the function ends with its final return and no `end:` line, as it is written)
pw = block(k, 'fn: lmx_graph_pair_written (', '        return: status\n    return: 0\n')
assert pw.count('lmx_graph_bind_formals(') == 1 and pw.count('lmx_graph_read_actual_value(') == 1, 'the block is not the whole pair'
ps = swap(pw, 'fn: lmx_graph_pair_written (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: expression;',
          'fn: lmx_graph_pair_structural (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: data; c.Lmx@: expression;')
ps = swap(ps, '    c.Lmx@: args c.lmx_graph_method_data(g, code)\n', '')
ps = swap(ps, 'size_t: width lmx_graph_formal_width(g, args)', 'size_t: width lmx_graph_formal_width(g, data)')
ps = swap(ps, '    if: count > width || lmx_graph_call_shape(g, code, width) != 0\n        return: 0\n', '')
ps = swap(ps, 'lmx_graph_bind_formals(g, args, expression, bindings, 0, seen, 1)',
          'lmx_graph_bind_inputs(g, data, expression, bindings, seen, 1, 0)')
ps = swap(ps, 'lmx_graph_admit_value(g, code, args,', 'lmx_graph_admit_value(g, code, data,', 2)
ps = swap(ps, 'lmx_graph_actual_effect(g, code, expression,', 'lmx_graph_data_effect(g, data, expression,', 2)
ps = swap(ps, 'lmx_graph_described_admit(g, scope, code, args,', 'lmx_graph_described_admit(g, scope, code, data,')
ps = swap(ps, 'lmx_graph_read_actual_value(g, scope, code, bindings[i], raw, values + i)',
          'lmx_graph_read_formal_value(g, scope, code, data, bindings[i], raw, values + i)')
assert ' args' not in ps and '(args' not in ps, 'a use of args is left in the structural pair'

PAIRS = r'''# The pair of the Structure C and the actuals of expression as written -- the reading W of a structural call (the book
# #structural-call, #declaration-selection, steps 2-4; step 21.7 K2): the actuals are bound to the inputs of its data
# (lmx_graph_bind_inputs), then each actual at the one admission of its input (lmx_graph_admit_value), the body of
# lmx_graph_pair_written over that data. run 0 is the choice, and nothing runs: an actual without an effect is read by
# the contract of its input (lmx_graph_read_formal_value); one with an effect is judged by its description
# (lmx_graph_described_admit); the one computed actual of the call is whole, its value obtained once. run 1 is the call:
# each actual evaluated once, in written order, and received before the next. values[i], bindings[i]: the admitted Value
# of actual i and the number the formals of the data give its input. stage[0]: 0 admitted; 1 the assignment failed; 2
# refused at admission. 0, or 4 without memory; at run 0 also the answer of a description that gives no value; at run 1
# also the answer of an evaluation or of a reception.
''' + ps + r'''

# The pair of the Structure C and the fields of the one Structure whole -- the opened reading E of a structural call (the
# book #structural-call, #declaration-selection; step 21.7 K2), the body of lmx_graph_pair_opened over the inputs of its
# data: the fields are bound to the inputs (lmx_graph_bind_inputs), then each field at the one admission of its input,
# read as an actual is read (fable Р130): a declaration by its operand (the attempt executes nothing: an operand that is
# an application fails the pair, R92); a primitive field as its cell; a name or a path by the contract of its input.
# written: the Structure is a group written in the call (a field of it that is code is judged by its description); else
# it is a value -- a Structure field of it is a value, not an application. values[i], bindings[i]: the admitted Value of
# field i and the number the formals of the data give its input; count[0]: their number. stage[0] as for
# lmx_graph_pair_structural.
fn: lmx_graph_pair_structural_opened (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: data; c.LmxWalkValue@: whole; int: written; c.LmxWalkValue@: values; size_t@: bindings; int@: stage; size_t@: count) int
    @: value void 0
    c.Lmx@: structure 0
    size_t@: slots 0
    int@: seen 0
    @: cell void 0
    @: leaf void 0
    c.LmxWalkValue: field
    size_t: width lmx_graph_formal_width(g, data)
    size_t: n 0U
    size_t: i 0U
    size_t: slot 0U
    int: kind 0
    int: status 0
    int: answer 0
    int: flag 0
    stage[0] := 1
    count[0] := 0U
    if: whole\present = 0 || whole\kind != c.LMX_WALK_VALUE_REFERENCE
        return: 0
    value := c.lmx_graph_target(g, whole\ref)
    if: c.lmx_graph_kind(g, value) != 4 || c.lmx_graph_method(g, (cast: (c.Lmx@) value)) != 0
        return: 0
    structure := (cast: (c.Lmx@) value)
    n := c.lmx_graph_count(structure)
    slots := (cast: (size_t@) c.calloc(n + 1U, sizeof(size_t)))
    seen := (cast: (int@) c.calloc(width + 1U, sizeof(int)))
    if: slots = 0 || seen = 0
        c.free((cast: (@) slots))
        c.free((cast: (@) seen))
        return: 4
    status := lmx_graph_bind_inputs(g, data, structure, slots, seen, 0, 0)
    c.free((cast: (@) seen))
    if: status != 0
        c.free((cast: (@) slots))
        return: 0
    stage[0] := 2
    while: i < n && status = 0
        c.lmx_walk_value_clear(values + i)
        slot := slots[i]
        cell := c.lmx_graph_get_in(g, structure, i)
        kind := c.lmx_graph_kind(g, cell)
        # A declaration gives its operand, a value cell from then on (a marked one, `const: (@: v M)`, the operand of
        # the declaration it marks); so does a Structure field of a value (not written in the call).
        if: kind = 4 && c.lmx_graph_declaration_place_name(g, cell) != 0
            if: c.lmx_graph_receiving_view(g, cell, @ leaf, @ flag) = 0 && leaf != 0
                cell := leaf
            status := lmx_graph_declared_operand(g, scope, cell, @ cell)
            kind := 1
        if: kind = 4 && written = 0
            kind := 1
        if: status = 0 && kind != 4 && kind != 2
            status := c.lmx_walk_value_cell(g\arena, cell, @ field)
            if: status = 0
                status := lmx_graph_admit_value(g, code, data, slot, @ field, values + i)
            ---
        if: status = 0 && (kind = 4 || kind = 2) && lmx_graph_record_effect(g, cell, lmx_graph_data_contract(g, data, slot)) != 0
            status := lmx_graph_described_admit(g, scope, code, data, slot, cell, values + i, @ answer, 0)
            kind := 1
            if: status = 0 && answer != 0
                c.free((cast: (@) slots))
                return: answer
            ---
        if: status = 0 && (kind = 4 || kind = 2)
            status := lmx_graph_read_formal_value(g, scope, code, data, slot, cell, values + i)
        if: status = 0
            bindings[i] := slot
        i := i + 1U
    ---
    c.free((cast: (@) slots))
    if: status = 0
        stage[0] := 0
        count[0] := n
    return: 0
end: lmx_graph_pair_structural_opened

'''
SELECTION = '# The selection of the declaration by the call (the book, #declaration-selection): the\n'
assert k.count(SELECTION) == 1
k = swap(k, SELECTION, PAIRS + SELECTION)

# K6. the entry: one structural call with actuals
ENTRY = r'''# The result the data of a structural launch describes (lmx_graph_data_result): the word after `return` -- a scalar
# of the profile, `@` for a reference --, or none and the block of places that describes a Structure result (the book
# #structure-result; step 21.7 K3; lmx_graph_data_structure). A word of another kind (a model, a typed reference)
# describes no result this launch carries. 0.
fn: lmx_graph_structure_result (c.LmxGraph@: g; c.Lmx@: data; char@@: result; c.Lmx@@: described) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    @: description void 0
    result[0] := lmx_graph_data_result(g, data)
    if: result[0] != 0 && result[0] != state\w_at && c.lmx_graph_scalar_binding(result[0], @ description) = 0
        result[0] := 0
    ---
    described[0] := 0
    if: result[0] = 0
        described[0] := lmx_graph_data_structure(g, data)
    ---
    return: 0

# The structural call of an ordinary Structure C with actuals (the book #structural-call; step 21.7 K2): C is executed
# as code over its data parent(C) (lmx_graph_callee_data); the written actuals fill the inputs of that data by the
# common algorithm, and no data is substituted. The readings W (lmx_graph_pair_structural: the actuals as written) and
# E (lmx_graph_pair_structural_opened: the fields of the one actual that may be a Structure, its value obtained once
# before the decision, lmx_graph_select_whole) are weighed as the selection weighs them (lmx_graph_select_call), with C
# the one candidate: exactly one admitted pair is the call; more than one -- 3; none, after a pair reached admission --
# 4; none by form -- 5. A named actual that names no input admits no form: 5, before its value is read. Nothing runs
# before the choice except the one computed actual E needs. The call evaluates each actual once, in written order, in
# the scope of the caller, and launches C by the one launch of a structural call (lmx_graph_launch_structure_values):
# the frame reads the admitted Values by the number the formals of the data give each input. want_result: the value is
# consumed (1) or discarded (0); a consumed value with no described result is refused before any effect (5). A record
# without actuals is the launch it was (lmx_graph_launch_structure_value). A Structure that keeps the reading over
# itself (lmx_graph_callee_data) keeps it for a record with actuals too: lmx_graph_eval_launch_given. 0, or the
# interpreter's answer.
fn: lmx_graph_eval_structural (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: given_code; c.Lmx@: expression; int: want_result; c.LmxWalkValue@: out) int
    c.Lmx@: code (cast: (c.Lmx@) c.lmx_graph_target(g, (cast: (@) given_code)))
    c.Lmx@: data 0
    @: target void 0
    @: referent void 0
    char@: result 0
    c.Lmx@: described 0
    c.LmxWalkValue@: values 0
    size_t@: bindings 0
    c.LmxWalkValue: whole
    c.LmxExecutionRoots: whole_roots
    c.LmxExecutionRoots: code_roots
    c.LmxExecutionRoots: actual_roots
    c.LmxExecutionRoots@: roots_mark 0
    @@: carry 0
    size_t: count c.lmx_graph_count(expression)
    size_t: supplied 0U
    size_t: width 0U
    int: stage 0
    int: reached 0
    int: admitted 0
    int: opened 0
    int: written 0
    int: status 0
    if: out = 0 || c.lmx_graph_kind(g, (cast: (@) code)) != 4
        return: 5
    c.lmx_walk_value_clear(out)
    if: count = 0U
        return: lmx_graph_launch_structure_value(g, code, expression, want_result, out)
    data := lmx_graph_callee_data(g, code)
    if: data = code || c.lmx_graph_method(g, code) != 0
        # A Structure that keeps the reading over itself keeps it for a record with actuals too
        # (lmx_graph_eval_launch_given).
        return: lmx_graph_eval_launch_given(g, scope, expression, code)
    lmx_graph_structure_result(g, data, @ result, @ described)
    # A consumed value with no described result is refused before any effect.
    if: want_result != 0 && result = 0 && described = 0
        return: 5
    if: count = 1U && lmx_graph_written_group(g, c.lmx_graph_get_in(g, expression, 0U)) != 0
        written := 1
    width := lmx_graph_formal_width(g, data)
    values := (cast: (c.LmxWalkValue@) c.calloc(width + 1U, c.sizeof(c.LmxWalkValue)))
    bindings := (cast: (size_t@) c.calloc(width + 1U, sizeof(size_t)))
    if: values = 0 || bindings = 0
        status := 4
    if: status = 0 && lmx_graph_carry_needed(g, expression) != 0
        carry := (cast: (@@) c.calloc(2U * count + 1U, sizeof(@)))
        if: carry = 0
            status := 4
        ---
    ---
    c.lmx_walk_value_clear(@ whole)
    roots_mark := c.lmx_execution_roots_mark(g\arena)
    if: status = 0
        # The whole, C, its data and the admitted Values stay live through the choice, the effects of the actuals, the
        # launch and the collection.
        c.lmx_execution_roots_push(g\arena, @ whole_roots, (cast: (@) (@ whole)), 1U, 0, 0U, 0, 0)
        c.lmx_execution_roots_push(g\arena, @ code_roots, 0, 0U, 0, 0U, (cast: (@) code), 0)
        c.lmx_execution_roots_push(g\arena, @ actual_roots, (cast: (@) values), width, 0, 0U, (cast: (@) data), 0)
        status := lmx_graph_select_whole(g, scope, expression, @ whole, carry)
        if: status = 0
            status := lmx_graph_pair_structural(g, scope, code, data, expression, @ whole, values, bindings, @ stage, 0, carry)
            if: stage = 2
                reached := 1
            if: status = 0 && stage = 0
                admitted := 1
            if: status = 0 && whole\present != 0 && whole\kind = c.LMX_WALK_VALUE_REFERENCE
                referent := whole\ref
                target := c.lmx_graph_target(g, referent)
                if: c.lmx_graph_kind(g, target) = 4 && c.lmx_graph_method(g, (cast: (c.Lmx@) target)) = 0
                    status := lmx_graph_pair_structural_opened(g, scope, code, data, @ whole, written, values, bindings, @ stage, @ supplied)
                    if: stage = 2
                        reached := 1
                    if: status = 0 && stage = 0
                        admitted := admitted + 1
                        opened := 1
                    ---
                ---
            ---
        ---
        if: status = 0 && admitted > 1
            status := 3
        if: status = 0 && admitted = 0 && reached != 0
            status := 4
        if: status = 0 && admitted = 0
            status := 5
        # The call of the one admitted pair as written: each actual evaluated once, in written order. The opened pair
        # keeps the map and the Values the choice admitted; nothing is read again.
        if: status = 0 && opened = 0
            status := lmx_graph_pair_structural(g, scope, code, data, expression, @ whole, values, bindings, @ stage, 1, carry)
            if: status = 0 && stage != 0
                status := 5
            ---
        ---
        if: opened != 0
            count := supplied
        # The launch runs under the same roots: the admitted Values are borrows of this lane and live until it returns.
        if: status = 0
            status := lmx_graph_launch_structure_values(g, code, values, count, bindings, want_result, out)
        ---
        c.lmx_execution_roots_restore(g\arena, roots_mark)
    ---
    lmx_graph_carry_free(g, carry, expression)
    c.free((cast: (@) values))
    c.free((cast: (@) bindings))
    return: status
end: lmx_graph_eval_structural

'''
MARK = '# The same selected head uses the existing callable binder/admission, or the\n'
k = swap(k, MARK, ENTRY + MARK)

# K7. the application of an ordinary Structure: one entry for a record with or without actuals
k = swap(k, '''# #structural-call, #return-in-data). A record with an actual keeps the reading it has until step 21.7 K2.
''', '''# #structural-call, #return-in-data). A record with actuals is the same structural call (lmx_graph_eval_structural;
# step 21.7 K2).
''')
k = swap(k, '''    if: c.lmx_graph_count(args) = 0U
        return: lmx_graph_launch_structure_value(g, (cast: (c.Lmx@) target), (cast: (c.Lmx@) args), want_result, out)
    if: want_result != 0
        return: 5
    status := lmx_graph_eval_launch_record(g, scope, args, target)
    if: status = 0
        c.lmx_walk_value_clear(out)
    return: status
end: lmx_graph_eval_application_value
''', '''    return: lmx_graph_eval_structural(g, scope, (cast: (c.Lmx@) target), (cast: (c.Lmx@) args), want_result, out)
end: lmx_graph_eval_application_value
''')

# K8. the record of a launch by name
old = block(k, '# The record that launches an ordinary Structure by name (the author 2026-11-11,\n', 'end: lmx_graph_eval_launch_record\n')
new = r'''# The record that launches an ordinary Structure by name (the author 2026-11-11,
# LMX_blog/2026-11-11.md#structure-call-by-name; R21, R22): `S()` runs S over parent(S) (the book
# #call-receivers; lmx_graph_call_data). A record with actuals -- `S(D)`, `S(data := D)`, `S(x := 7)` -- is the
# structural call by the norm (step 21.7 K2; the book #structural-call): the actuals fill the inputs of parent(S) by the
# common algorithm (lmx_graph_eval_structural), and the data is not substituted. 0, or the answer of the launch.
fn: lmx_graph_eval_launch_record (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression; @: structure) int
    c.LmxWalkValue: value
    if: c.lmx_graph_count(expression) = 0U
        return: lmx_graph_call_data(g, 0, (cast: (c.Lmx@) structure), 1)
    c.lmx_walk_value_clear(@ value)
    return: lmx_graph_eval_structural(g, scope, (cast: (c.Lmx@) structure), (cast: (c.Lmx@) expression), 0, @ value)

# The record with actuals of a Structure that keeps the reading over itself (lmx_graph_callee_data: written inside the
# declaration of an fn or sub, or with no parent): the actual is the data the Structure runs over -- the one argument
# data, by position or by name, bound by the former binder (lmx_graph_launch_formals: the forms [] and [data]; two
# positional arguments or another name are no form, 5), an operand of a launch (lmx_graph_launch_operand), so data that
# gives no Structure answers as there. 0, or the answer of the launch.
fn: lmx_graph_eval_launch_given (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression; @: structure) int
    char@@: formals 0
    @: raw void 0
    @: data void 0
    size_t: count c.lmx_graph_count(expression)
    int: status 0
    formals := (cast: (char@@) c.calloc(count + 1U, sizeof(char@)))
    if: formals = 0
        return: 4
    status := lmx_graph_launch_formals(g, 0, expression, formals)
    c.free((cast: (@) formals))
    if: status != 0
        return: status
    raw := lmx_graph_launch_actual(g, expression, 0U)
    status := lmx_graph_launch_operand(g, scope, raw, @ data)
    if: status != 0
        return: status
    return: lmx_graph_call_data(g, (cast: (c.Lmx@) data), (cast: (c.Lmx@) structure), 0)'''
k = swap(k, old, new)

# K9. the launch of a structural call receives the admitted Values
old = block(k, '# The structural call of an ordinary Structure C (the book #structural-call, #return-in-data; step 21.7 K3): C is\n',
            '    return: 0\nend: lmx_graph_launch_structure_value\n')
new = r'''# The structural call of an ordinary Structure C (the book #structural-call, #return-in-data; step 21.7 K3): C is
# executed as code over its data parent(C) (lmx_graph_callee_data) by the one launch -- frame, execution and result
# (lmx_graph_invoke_data_value) --, and the result its data describes (lmx_graph_structure_result) is carried in out: a
# scalar of the profile as its typed value, `@` as a reference with the identity of what the body returned, a block of
# places as the Structure the body returned, by its identity (lmx_graph_data_structure). want_result:
# the value of the call is consumed (1) or discarded (0). A consumed value with no described result is refused before
# any effect (5); a described result the body does not give -- a bare `return`, the end of the body -- is the same
# answer after the launch. A code that is not an ordinary Structure over another data -- a callable of the FN pool, a
# Structure over itself -- keeps the launch it had, without a result and without actuals. The actuals of a structural
# call (step 21.7 K2) arrive here as the Values the choice admitted (lmx_graph_eval_structural): supplied[i] fills the
# input whose number the formals of the data give it, bindings[i]; the frame reads them by that number. 0, or the
# interpreter's answer.
fn: lmx_graph_launch_structure_values (c.LmxGraph@: g; c.Lmx@: given_code; c.LmxWalkValue@: supplied; size_t: count; size_t@: bindings; int: want_result; c.LmxWalkValue@: out) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: code (cast: (c.Lmx@) c.lmx_graph_target(g, (cast: (@) given_code)))
    c.Lmx@: data 0
    c.Lmx@: described 0
    char@: result 0
    int: status 0
    if: out = 0 || c.lmx_graph_kind(g, (cast: (@) code)) != 4
        return: 5
    c.lmx_walk_value_clear(out)
    data := lmx_graph_callee_data(g, code)
    if: data = code || c.lmx_graph_method(g, code) != 0
        if: want_result != 0 || count != 0U
            return: 5
        return: lmx_graph_launch_value(g, 0, data, 0, code, out)
    ---
    if: state = 0
        return: 5
    lmx_graph_structure_result(g, data, @ result, @ described)
    # A consumed value with no described result is refused before any effect.
    if: want_result != 0 && result = 0 && described = 0
        return: 5
    status := lmx_graph_invoke_data_value(g, code, data, code, result, described, 0, supplied, count, bindings, out)
    if: status != 0
        return: status
    if: want_result = 0
        c.lmx_walk_value_clear(out)
        return: 0
    if: out\present = 0
        return: 5
    return: 0
end: lmx_graph_launch_structure_values

# The same launch of a record without actuals; a record with actuals reaches the launch through the structural call
# alone (lmx_graph_eval_structural): 5 here.
fn: lmx_graph_launch_structure_value (c.LmxGraph@: g; c.Lmx@: given_code; c.Lmx@: args; int: want_result; c.LmxWalkValue@: out) int
    if: c.lmx_graph_count(args) != 0U
        return: 5
    return: lmx_graph_launch_structure_values(g, given_code, 0, 0U, 0, want_result, out)'''
k = swap(k, old, new)

# K10. the admission of a Structure at a reference place of the data of an ordinary Structure
k = swap(k, '''        out[0] := c.lmx_graph_ref_int(g, target)
        if: out[0] = 0
            return: 4
        return: 0
    if: kind != 4
        return: 5
''', '''        out[0] := c.lmx_graph_ref_int(g, target)
        if: out[0] = 0
            return: 4
        return: 0
    # A reference place of the data of an ordinary Structure -- a ready reference to a Structure, or its uninit
    # wrapper -- receives a Structure: the Value stays the reference to what was given (step 21.7 K2).
    if: kind = 6 || kind = 9
        if: c.lmx_graph_kind(g, actual) != 4
            return: 4
        out[0] := actual
        return: 0
    if: kind != 4
        return: 5
''')

# ---------------------------------------------------------------- the emitter of the Graph tool
t = read('src/l2src/l2_graph_tool.lm2')
t = swap(t, '''    int: finish structure + 2
    int: data -1
    int: result 0
''', '''    int: finish structure + 2
    int: value 0
    int: result 0
''')
t = swap(t, '''    char@@: formals 0
    size_t: count 0U
    int: structure temps[0]
''', '''    size_t: count 0U
    int: structure temps[0]
''')
t = swap(t, '''# Named and expression-headed Frames select one live target before actuals.
# The same target then uses the common callable binder or ordinary launch.
''', '''# Named and expression-headed Frames select one live target before actuals.
# The same target then uses the common callable binder or the ordinary launch: a record without actuals is the direct
# structural launch (lmx_graph_call_data); a record with actuals is read by the common evaluator when the code runs
# (lmx_graph_eval_structural; step 21.7 K2) -- one path with the interpreter, and no data is substituted in the image.
''')
t = swap(t, '''    if: status = 0
        formals := (cast: (char@@) c.calloc(count + 1U, sizeof(char@)))
        status := 4
        if: formals != 0
            status := c.lmx_graph_launch_formals(g, 0, actuals, formals)
        if: status = 5
            status := 0
            c.fprintf(f, "        if: 1\\n            %s\\n", leave_failure)
        else:
            if: status = 0 && count = 1U
                status := lm_graph_emit_launch_operand(g, f, scope, actuals, 0U, temps, decl_names, decl_slots, decl_n, @ data)
            if: status = 0 && data >= 0
                c.fprintf(f, "        if: lmx_graph_call_data(l2_g, (cast: (@: Lmx) l2_v%d), (cast: (@: Lmx) l2_v%d), 0) != 0\\n            %s\\n", data, structure, leave_failure)
            if: status = 0 && data < 0
                c.fprintf(f, "        if: lmx_graph_call_data(l2_g, 0, (cast: (@: Lmx) l2_v%d), 1) != 0\\n            %s\\n", structure, leave_failure)
        ---
        c.free((cast: (@) formals))
    ---
''', '''    if: status = 0
        if: count = 0U
            # [code]: the record alone; it selects its data (lmx_graph_call_data, shorthand).
            c.fprintf(f, "        if: lmx_graph_call_data(l2_g, 0, (cast: (@: Lmx) l2_v%d), 1) != 0\\n            %s\\n", structure, leave_failure)
        else:
            value := temps[0]
            temps[0] := temps[0] + 1
            c.fprintf(f, "        LmxWalkValue: l2_cv%d\\n        lmx_walk_value_clear(@ l2_cv%d)\\n        if: lmx_graph_eval_structural(l2_g, lmx_call_code, (cast: (@: Lmx) l2_v%d), (cast: (@: Lmx) ", value, value, structure)
            status := lm_graph_emit_address(g, f, scope, actuals)
            c.fprintf(f, "), 0, @ l2_cv%d) != 0\\n            %s\\n", value, leave_failure)
        ---
    ---
''')
assert 'formals' not in block(t, 'fn: lm_graph_emit_application (', 'end: lm_graph_emit_application\n'), 'formals is left in the emitter'

# ---------------------------------------------------------------- the export of the entry for the image
b = read('tools/build.lm2')
b = swap(b, '    char@@: graph_run_names c.calloc(91U, sizeof(char@))', '    char@@: graph_run_names c.calloc(92U, sizeof(char@))')
b = swap(b, '    graph_run_names[90] := "lmx_graph_input_next"\n',
         '    graph_run_names[90] := "lmx_graph_input_next"\n    graph_run_names[91] := "lmx_graph_eval_structural"\n')
b = swap(b, '"lmx_graph_run", graph_run_names, 91, 1) != 0', '"lmx_graph_run", graph_run_names, 92, 1) != 0')

assert 'lmx_graph_eval_launch_record(g, scope, args, target)' not in k, 'the application still reads the launch record'
assert 'lmx_graph_launch_structure_value(g, code, expression, want_result, out)' in k
if check:
    print('check: every block is found; nothing written')
    sys.exit(0)
for rel, text in (('src/l2src/lmx_graph_run.lm2', k), ('src/l2src/l2_graph_tool.lm2', t), ('tools/build.lm2', b)):
    io.open(root + '/' + rel, 'w', encoding='utf-8', newline='').write(text)
    print('written', rel, len(text.split('\n')), 'lines')
