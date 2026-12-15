# coder: the translation diagnoses the readings of a call before it generates any code of it (the author's
# clarification of 2026-11-26) in selfbuild/src/l2src/l2_graph_tool.lm2: three helpers and three hooks (the statement
# `call(...)`, a consumed record read by the common evaluator, and an application).
#   python -I s3g_emitter.py FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text


def swap(old, new):
    global text
    assert text.count(old) == 1, 'found %d times: %r' % (text.count(old), old[:80])
    text = text.replace(old, new)


HELPERS = r'''# The readings of a call are diagnosed here, before any code of it is generated (the author's clarification of
# 2026-11-26): an argument is never executed to learn whether the call is admitted, and a known or a potential
# ambiguity is refused by the translation. The questions are the kernel's (lmx_graph_call_diagnosis,
# lmx_graph_structural_diagnosis), the same its preparation asks before an effect; the line names the record and the
# answer, the answer is the emitter's, and the image is not written (graph: emit answered N).
fn: lm_graph_emit_call_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression) int
    int: diagnosis c.lmx_graph_call_diagnosis(g, scope, expression)
    if: diagnosis = 3
        c.fputs("graph: call: refused at translation, answer 3: its one positional actual is code and its fields are args and code at once, or it is obtained by execution and may be so\n", c.stderr)
    ---
    if: diagnosis = 5
        c.fputs("graph: call: refused at translation, answer 5: its one positional actual cannot be code\n", c.stderr)
    ---
    return: diagnosis

fn: lm_graph_emit_structural_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: application) int
    c.Lmx@: resolved 0
    @: target void 0
    c.Lmx@: actuals 0
    char@: name 0
    @: head void 0
    int: diagnosis 0
    # A head written as an expression is resolved when the code runs: the question stays with the preparation.
    if: c.lmx_graph_application_parts(g, (cast: (@) application), @ name, @ head, @ actuals) = 0 || name = 0
        return: 0
    ---
    resolved := c.lmx_graph_resolve(g, scope, name)
    target := c.lmx_graph_target(g, (cast: (@) resolved))
    if: resolved = 0 || target = 0 || c.lmx_graph_kind(g, target) != 4 || c.lmx_graph_fn_result(g, target) != 0
        return: 0
    ---
    diagnosis := c.lmx_graph_structural_diagnosis(g, scope, (cast: (c.Lmx@) target), actuals)
    if: diagnosis = 3
        c.fprintf(c.stderr, "graph: %s(A): refused at translation, answer 3: the call is admitted as written and by the fields of its one actual at once, or that actual is obtained by execution and may be so\n", name)
    ---
    # 1: the value of the actual is not known at translation; the preparation of the call asks again before any effect.
    if: diagnosis = 1
        diagnosis := 0
    ---
    return: diagnosis

fn: lm_graph_emit_record_diagnosis (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    if: c.lmx_graph_kind(g, (cast: (@) expression)) != 4
        return: 0
    ---
    if: c.lmx_graph_name_of(g, expression) = state\w_call
        return: lm_graph_emit_call_diagnosis(g, scope, expression)
    ---
    return: lm_graph_emit_structural_diagnosis(g, scope, expression)

'''
MARKER = '# call in native code (the book #call-receivers, #structural-call; step 21.7 K2, S3): the whole record is read when the\n'
swap(MARKER, HELPERS + MARKER)

swap('fn: lm_graph_emit_explicit_call (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: expression; int@: temps; char@@: decl_names; size_t@: decl_slots; size_t: decl_n) int\n'
     r'    c.LmxGraphEmitScratch: leave_storage' + '\n'
     r'    char@: leave_failure (cast: (char@) leave_storage\failure)' + '\n'
     '    int: status 0\n',
     'fn: lm_graph_emit_explicit_call (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: expression; int@: temps; char@@: decl_names; size_t@: decl_slots; size_t: decl_n) int\n'
     r'    c.LmxGraphEmitScratch: leave_storage' + '\n'
     r'    char@: leave_failure (cast: (char@) leave_storage\failure)' + '\n'
     '    int: status 0\n'
     '    # The readings are diagnosed before any code of the call (the author\'s clarification of 2026-11-26).\n'
     '    status := lm_graph_emit_call_diagnosis(g, scope, expression)\n'
     '    if: status != 0\n'
     '        return: status\n'
     '    ---\n')
swap('fn: lm_graph_emit_evaluated (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: expression; int@: temps; int: want_result; int@: temp) int\n'
     r'    c.LmxGraphEmitScratch: leave_storage' + '\n'
     r'    char@: leave_failure (cast: (char@) leave_storage\failure)' + '\n'
     '    int: call_id temps[0]\n',
     'fn: lm_graph_emit_evaluated (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: expression; int@: temps; int: want_result; int@: temp) int\n'
     r'    c.LmxGraphEmitScratch: leave_storage' + '\n'
     r'    char@: leave_failure (cast: (char@) leave_storage\failure)' + '\n'
     '    int: call_id temps[0]\n'
     '    int: status 0\n'
     '    # The readings are diagnosed before any code of the record (the author\'s clarification of 2026-11-26).\n'
     '    status := lm_graph_emit_record_diagnosis(g, scope, expression)\n'
     '    if: status != 0\n'
     '        return: status\n'
     '    ---\n')
swap('    count := c.lmx_graph_count(actuals)\n'
     '    # A call chosen among declarations (the book #declaration-selection) is handed to the selection of the interpreter:\n',
     '    count := c.lmx_graph_count(actuals)\n'
     '    # The readings are diagnosed before any code of the call (the author\'s clarification of 2026-11-26).\n'
     '    status := lm_graph_emit_structural_diagnosis(g, scope, application)\n'
     '    if: status != 0\n'
     '        return: status\n'
     '    ---\n'
     '    # A call chosen among declarations (the book #declaration-selection) is handed to the selection of the interpreter:\n')
io.open(path, 'w', encoding='utf-8', newline='').write(text)
print('l2_graph_tool.lm2: the translation diagnosis of the readings applied; %d lines' % text.count('\n'))
