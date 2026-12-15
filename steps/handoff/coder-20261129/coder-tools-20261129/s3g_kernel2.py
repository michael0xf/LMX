# coder: the two queries the emitter asks at translation (the author's clarification of 2026-11-26: the diagnostics of a
# known or a potential ambiguity comes out of the translation before a successful call is generated). Nothing is
# evaluated in them. Inserted into selfbuild/src/l2src/lmx_graph_run.lm2 before their run-time counterparts.
#   python -I s3g_kernel2.py FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text

CALL_MARKER = '# The receiver call (the book #call-receivers, #structural-call; the author 2026-11-11; step 21.7 K2, S3): the code is\n'
STRUCTURAL_MARKER = '# The same selected head uses the existing callable binder/admission, or the\n'
assert text.count(CALL_MARKER) == 1 and text.count(STRUCTURAL_MARKER) == 1
assert 'fn: lmx_graph_call_diagnosis' not in text and 'fn: lmx_graph_structural_diagnosis' not in text

CALL = r'''# The diagnosis of the record of call at translation (lm_graph_call_record_reading; the author's clarification of
# 2026-11-26): the emitter asks it before it generates the call, and nothing is evaluated. 0 -- no ambiguity by the
# written material: the record binds no form (the binder refuses it when the program runs), has no one positional
# actual, or that actual is a concrete Structure of the lexical space whose readings do not both admit it; 3 -- an
# ambiguity (both readings admit that Structure) or a potential one (the actual is obtained by execution, or its value
# is not readable here: a reference the program sets); 5 -- the actual cannot be code. 4 without memory.
fn: lmx_graph_call_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    char@@: formals 0
    c.LmxWalkValue: computed
    @: value void 0
    @: raw void 0
    size_t: count c.lmx_graph_count(expression)
    int: reading 0
    int: status 0
    if: state = 0 || count != 1U
        return: 0
    formals := (cast: (char@@) c.calloc(count + 1U, sizeof(char@)))
    if: formals = 0
        return: 4
    status := lmx_graph_launch_formals(g, state\w_call, expression, formals)
    reading := (cast: (int) (status = 0 && formals[0] = state\w_code))
    c.free((cast: (@) formals))
    if: reading = 0
        return: 0
    c.lmx_walk_value_clear(@ computed)
    reading := lmx_graph_call_record_reading(g, scope, state\w_call, expression, 1, @ computed)
    if: reading != 0
        return: reading
    if: lmx_graph_actual_pure(g, expression, 0U) = 0
        return: 0
    raw := c.lmx_graph_get_in(g, expression, 0U)
    while: lmx_graph_grouped_name(g, raw) != 0
        raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)
    if: lmx_graph_written_group(g, raw) != 0
        return: 0
    # The value of the actual is not readable here: its fields are not known.
    if: lmx_graph_launch_operand(g, scope, raw, @ value) != 0
        return: 3
    return: 0

'''

STRUCTURAL = r'''# The diagnosis of the structural call C(A) at translation (lmx_graph_eval_structural; the author's clarification of
# 2026-11-26): the emitter asks it with the Structure C it resolved here, and nothing is evaluated. 0 -- no ambiguity: no
# one actual that may be a Structure, a named actual, a reading that does not admit, or a call the program will refuse
# for another reason; 3 -- an ambiguity (a Structure of the lexical space is admitted as written and opened) or a
# potential one (the actual is obtained by execution, the reading as written admits it by description, and its input
# receives a Structure); 1 -- the value of the actual is not known here, the question stays with the preparation of the
# call; 4 without memory.
fn: lmx_graph_structural_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: expression) int
    c.Lmx@: data 0
    @: target void 0
    @: formal void 0
    c.LmxWalkValue@: values 0
    size_t@: bindings 0
    c.LmxWalkValue: whole
    c.LmxExecutionRoots: whole_roots
    c.LmxExecutionRoots@: roots_mark 0
    size_t: width 0U
    size_t: count c.lmx_graph_count(expression)
    size_t: supplied 0U
    int: stage 0
    int: admitted 0
    int: written 0
    int: status 0
    if: count != 1U || lmx_graph_single_candidate(g, scope, expression) = 0
        return: 0
    if: c.lmx_graph_kind(g, (cast: (@) code)) != 4
        return: 1
    data := lmx_graph_callee_data(g, code)
    if: data = code || c.lmx_graph_method(g, code) != 0
        return: 0
    width := lmx_graph_formal_width(g, data)
    if: width < count
        width := count
    values := (cast: (c.LmxWalkValue@) c.calloc(width + 1U, c.sizeof(c.LmxWalkValue)))
    bindings := (cast: (size_t@) c.calloc(width + 1U, sizeof(size_t)))
    if: values = 0 || bindings = 0
        status := 4
    c.lmx_walk_value_clear(@ whole)
    roots_mark := c.lmx_execution_roots_mark(g\arena)
    c.lmx_execution_roots_push(g\arena, @ whole_roots, (cast: (@) (@ whole)), 1U, 0, 0U, 0, 0)
    if: status = 0 && lmx_graph_written_group(g, c.lmx_graph_get_in(g, expression, 0U)) != 0
        written := 1
    if: status = 0 && lmx_graph_actual_pure(g, expression, 0U) = 0
        # Obtained by execution: judged by its description, the whole stays empty (lmx_graph_select_whole).
        status := lmx_graph_pair_structural(g, scope, code, data, expression, @ whole, values, bindings, @ stage, 0, 0)
        if: status = 0 && stage = 0
            formal := lmx_graph_formal_raw(g, data, bindings[0])
            if: lmx_graph_primitive_branch(g, formal, lmx_graph_scalar_pool(g, formal)) = 0
                status := 3
        ---
    if: status = 0 && lmx_graph_actual_pure(g, expression, 0U) != 0
        status := lmx_graph_select_whole(g, scope, expression, @ whole, 0)
        if: status = 0 && whole\present = 0
            status := 1
        if: status = 0
            status := lmx_graph_pair_structural(g, scope, code, data, expression, @ whole, values, bindings, @ stage, 0, 0)
            if: status = 0 && stage = 0
                admitted := 1
            if: status = 0 && whole\present != 0 && whole\kind = c.LMX_WALK_VALUE_REFERENCE
                target := c.lmx_graph_target(g, whole\ref)
                if: c.lmx_graph_kind(g, target) = 4 && c.lmx_graph_method(g, (cast: (c.Lmx@) target)) = 0
                    status := lmx_graph_pair_structural_opened(g, scope, code, data, @ whole, written, values, bindings, @ stage, @ supplied)
                    if: status = 0 && stage = 0
                        admitted := admitted + 1
                ---
            ---
            if: status = 0 && admitted > 1
                status := 3
        ---
    ---
    c.lmx_execution_roots_restore(g\arena, roots_mark)
    c.free((cast: (@) values))
    c.free((cast: (@) bindings))
    # An answer of a pair is the answer the call gives when it runs: not an ambiguity reported here.
    if: status != 0 && status != 3 && status != 1 && status != 4
        status := 0
    return: status

'''

text = text.replace(CALL_MARKER, CALL + CALL_MARKER).replace(STRUCTURAL_MARKER, STRUCTURAL + STRUCTURAL_MARKER)
io.open(path, 'w', encoding='utf-8', newline='').write(text)
print('two diagnosis queries inserted; %d lines' % text.count('\n'))
