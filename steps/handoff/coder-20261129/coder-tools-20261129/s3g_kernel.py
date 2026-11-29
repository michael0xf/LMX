# coder: the choice before the evaluation of the arguments (the author's clarification of 2026-11-26; Sol
# CODER-S3-STATIC-ADMISSION-AUTHOR-20261126-01 and -SEAMS) in selfbuild/src/l2src/lmx_graph_run.lm2:
#   (1) lmx_graph_call_record_reading: an actual obtained by execution is not evaluated to learn whether `call(X)` is
#       admitted -- by description not a Structure: 5; may be a Structure: 3 (a potential ambiguity), before its effect;
#   (2) lmx_graph_select_whole: an actual with an effect is not read before the choice (both paths: C(A) and the
#       selection among declarations; the description request of a nested call passes here again);
#   (3) lmx_graph_eval_structural and lmx_graph_select_call: after the reading as written admitted the one actual
#       obtained by execution, an input that receives no primitive value alone makes the opened reading possible for a
#       Structure of one field: 3 before the actual runs.
# Every replacement must find its old text exactly once.
#   python -I s3g_kernel.py FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text


def swap(old, new):
    global text
    assert text.count(old) == 1, 'found %d times: %r' % (text.count(old), old[:80])
    text = text.replace(old, new)


# ---- (1) the record of call with one positional actual obtained by execution -------------------------------
start = text.index('# The reading of the record of call with one positional actual (the book #call-receivers, #declaration-selection, step\n')
stop = text.index('# The receiver call (the book #call-receivers, #structural-call; the author 2026-11-11; step 21.7 K2, S3): the code is\n')
assert start < stop
new_reading = '''# The reading of the record of call with one positional actual (the book #call-receivers, #declaration-selection; step
# 21.7 K2, S3): the record is weighed as written and by the fields of the Structure the actual stands for
# (lmx_graph_receiver_opened) -- both readings are 3, and nothing of the callee runs. An actual without effects -- a
# name, a path, a written group: a concrete Structure of the lexical space, its fields known -- is read as the receiver
# reading of fncall reads it (lmx_graph_receiver_reading). An actual obtained by execution is NOT evaluated to learn
# whether the record is admitted (the author's clarification of 2026-11-26): its value is a Structure outside the
# lexical space, and its fields are not known. By description not a Structure, it cannot stand as code: 5, before its
# effect. By description it may be a Structure: a value of two fields is admitted by call(args code) and by call(code)
# at once, and the record is refused as a potential ambiguity, 3, before its effect. A named actual (`code := C`)
# names its formal and is not opened, and is evaluated once after the choice. 0 -- the record goes on as written;
# 3 -- ambiguity; 5 -- the actual cannot be code. written: whether the record as written binds a form; a record that
# binds none is refused by the caller and is not opened. computed stays empty.
fn: lmx_graph_call_record_reading (c.LmxGraph@: g; c.Lmx@: scope; char@: head; c.Lmx@: expression; int: written; c.LmxWalkValue@: computed) int
    @: value void 0
    @: raw void 0
    c.Lmx@: opened 0
    c.lmx_walk_value_clear(computed)
    if: written = 0 || c.lmx_graph_count(expression) != 1U
        return: 0
    raw := c.lmx_graph_get_in(g, expression, 0U)
    if: lmx_graph_launch_actual(g, expression, 0U) != raw
        return: 0
    if: lmx_graph_actual_pure(g, expression, 0U) = 0
        if: lmx_graph_computed_structure(g, scope, raw) = 0
            return: 5
        return: 3
    if: lmx_graph_launch_operand(g, scope, raw, @ value) != 0
        return: 0
    if: lmx_graph_receiver_opened(g, scope, head, value, @ opened) = 0
        return: 0
    return: 3

'''
assert text[start:stop].count('fn: lmx_graph_call_record_reading') == 1
text = text[:start] + new_reading + text[stop:]

swap('# names its formal and is not opened; a value obtained by execution is obtained once, before the decision. The operands\n',
     '# names its formal and is not opened; a value obtained by execution is refused before it runs. The operands\n')
swap('            # A is obtained once, here, in written order: a group written in the call is itself, a name or a path is\n'
     '            # read, a computed value is evaluated -- as the whole of a structural call is (lmx_graph_select_whole).\n',
     '            # A is obtained once, here, in written order, after the choice of the form: a group written in the call is\n'
     '            # itself, a name or a path is read, a computed value is evaluated.\n')

# ---- (2) the whole of the opened reading is read without an effect alone -----------------------------------
swap('# around a name or a path is read through what it holds, lmx_graph_grouped_name), a value obtained by execution\n'
     '# evaluated now, once, before the decision (fable Р130; the book, #declaration-selection, step 4: the same value serves both readings and is not\n'
     '# evaluated again at its reception) --; absent otherwise. No other actual is evaluated before the choice (fable R102,\n'
     '# R103): the pairs judge them (lmx_graph_pair_written). 0, or the answer of the read or the evaluation.\n'
     '# carry (0 when no actual is a call of a name): the sole actual that is a call of a name has its description read\n'
     '# here, once -- a call of class 3 is computed below; any other leaves the whole empty and its choice in the carry,\n'
     '# which the judgement of the pairs reuses (lmx_graph_described_value), so its description is not read again.\n',
     '# around a name or a path is read through what it holds, lmx_graph_grouped_name): a concrete Structure of the lexical\n'
     '# space, its fields known --; absent otherwise. A value obtained by execution is NOT read here (the author\'s\n'
     '# clarification of 2026-11-26): the pairs judge such an actual by its description at the choice, the call that is\n'
     '# admitted evaluates it once at its reception, and a call whose input can receive a Structure refuses it before it\n'
     '# runs (lmx_graph_eval_structural, lmx_graph_select_call). No other actual is evaluated before the choice (fable R102,\n'
     '# R103): the pairs judge them (lmx_graph_pair_written). 0, or the answer of the read.\n'
     '# carry (0 when no actual is a call of a name): the sole actual that is a call of a name has its description read\n'
     '# here, once -- a call of class 3 leaves the whole empty and its choice in the carry, which the judgement of the pairs\n'
     '# reuses (lmx_graph_described_value), so its description is not read again.\n')
swap(r'''    if: lmx_graph_written_group(g, raw) != 0
        return: c.lmx_walk_value_cell(g\arena, raw, whole)
    return: lmx_graph_eval_record(g, scope, raw, whole)
''', r'''    if: lmx_graph_written_group(g, raw) != 0
        return: c.lmx_walk_value_cell(g\arena, raw, whole)
    # Only an actual without an effect is read: a name or a path. An actual with an effect leaves the whole empty.
    if: lmx_graph_actual_pure(g, expression, 0U) = 0
        return: 0
    return: lmx_graph_eval_record(g, scope, raw, whole)
''')

# ---- (3) the potential ambiguity after the reading as written --------------------------------------------
swap('# E (lmx_graph_pair_structural_opened: the fields of the one actual that may be a Structure, its value obtained once\n'
     '# before the decision, lmx_graph_select_whole) are weighed as the selection weighs them (lmx_graph_select_call), with C\n',
     '# E (lmx_graph_pair_structural_opened: the fields of the one actual that is a Structure of the lexical space, read\n'
     '# without an effect, lmx_graph_select_whole) are weighed as the selection weighs them (lmx_graph_select_call), with C\n')
swap('# 4; none by form -- 5. A named actual that names no input admits no form: 5, before its value is read. Nothing runs\n'
     '# before the choice except the one computed actual E needs. The call evaluates each actual once, in written order, in\n',
     '# 4; none by form -- 5. A named actual that names no input admits no form: 5, before its value is read. Nothing runs\n'
     '# before the choice (the author\'s clarification of 2026-11-26): an actual obtained by execution is judged by its\n'
     '# description, and when the input that takes it receives no primitive value alone -- it receives a Structure, and one\n'
     '# of one field would be admitted by both readings -- the call is 3 before that actual runs. The call evaluates each\n'
     '# actual once, in written order, in\n')
swap('    int: written 0\n    int: status 0\n    if: out = 0 || c.lmx_graph_kind(g, (cast: (@) code)) != 4\n',
     '    int: written 0\n    @: formal void 0\n    int: status 0\n    if: out = 0 || c.lmx_graph_kind(g, (cast: (@) code)) != 4\n')
swap('        if: status = 0 && admitted = 0\n'
     '            status := 5\n'
     '        # The call of the one admitted pair as written: each actual evaluated once, in written order.',
     '        if: status = 0 && admitted = 0\n'
     '            status := 5\n'
     '        # The one actual obtained by execution (the whole stays empty, lmx_graph_select_whole): the reading as written\n'
     '        # admitted it by its description, and the fields of its value are not known. The input that takes it receives\n'
     '        # no primitive value alone, so it receives a Structure -- and a Structure of one field is admitted by the opened\n'
     '        # reading with the same map: both readings for one admissible value, 3 before the actual runs. An input that\n'
     '        # takes a primitive value admits no Structure whole, and the opened reading admits no primitive: for every\n'
     '        # value one reading alone (the author\'s clarification of 2026-11-26).\n'
     '        if: status = 0 && admitted = 1 && lmx_graph_actual_pure(g, expression, 0U) = 0 && lmx_graph_single_candidate(g, scope, expression) != 0\n'
     '            formal := lmx_graph_formal_raw(g, data, bindings[0])\n'
     '            if: lmx_graph_primitive_branch(g, formal, lmx_graph_scalar_pool(g, formal)) = 0\n'
     '                status := 3\n'
     '        # The call of the one admitted pair as written: each actual evaluated once, in written order.')

# the same among the declarations of a name
swap('    int: reached 0\n    int: written 0\n    int: status 0\n    chosen[0] := 0\n    opened[0] := 0\n',
     '    int: reached 0\n    int: written 0\n    size_t: taken 0U\n    int: status 0\n    chosen[0] := 0\n    opened[0] := 0\n')
swap('            if: status = 0 && stage = 0\n'
     '                admitted := admitted + 1U\n'
     '                chosen[0] := candidates[k]\n'
     '                opened[0] := reading\n',
     '            if: status = 0 && stage = 0\n'
     '                admitted := admitted + 1U\n'
     '                chosen[0] := candidates[k]\n'
     '                opened[0] := reading\n'
     '                if: reading = 0\n'
     '                    taken := bindings[0]\n')
swap('    if: status != 0\n'
     '        return: status\n'
     '    if: admitted > 1U\n'
     '        return: 3\n',
     '    if: status != 0\n'
     '        return: status\n'
     '    # The one actual obtained by execution (the whole stays empty, lmx_graph_select_whole): the pair as written\n'
     '    # admitted it by its description, and the fields of its value are not known. An input that receives no primitive\n'
     '    # value receives a Structure, and a Structure of one field is admitted by the opened reading with the same map:\n'
     '    # both readings for one admissible value, 3 before the actual runs (as lmx_graph_eval_structural; the author\'s\n'
     '    # clarification of 2026-11-26).\n'
     '    if: status = 0 && admitted = 1U && count = 1U && whole\\present = 0 && lmx_graph_actual_pure(g, expression, 0U) = 0 && lmx_graph_single_candidate(g, scope, expression) != 0\n'
     '        formal := lmx_graph_formal_raw(g, c.lmx_graph_method_data(g, chosen[0]), taken)\n'
     '        if: lmx_graph_primitive_branch(g, formal, lmx_graph_scalar_pool(g, formal)) = 0\n'
     '            return: 3\n'
     '    if: admitted > 1U\n'
     '        return: 3\n')

# ---- comments that described the former evaluation ----------------------------------------------------
swap('# group of several fields (one Structure written in place); a value obtained by execution that by description may be a\n'
     '# Structure (lmx_graph_computed_structure; fable Р130; the book, #declaration-selection, step 4: computed once before the decision, both readings use\n'
     '# it). Not a named actual',
     '# group of several fields (one Structure written in place); a value obtained by execution that by description may be a\n'
     '# Structure (lmx_graph_computed_structure) -- it is not read before the choice: the pairs judge it by its description,\n'
     '# and a call whose input can receive a Structure refuses it as a potential ambiguity (the author\'s clarification of\n'
     '# 2026-11-26). Not a named actual')
swap('# (lmx_graph_described_admit); the one computed actual of the call is whole, its value obtained once. run 1 is the call:\n'
     '# each actual evaluated once, in written order, and received before the next.',
     '# (lmx_graph_described_admit); the one actual that may be a Structure of the lexical space is whole, read without an\n'
     '# effect. run 1 is the call: each actual evaluated once, in written order, and received before the next.')
swap('# its pair is judged before anything runs. A one-declaration call whose actuals are all without effects is the\n',
     '# its pair is judged before anything runs, and it is not evaluated before the choice. A one-declaration call whose\n'
     '# actuals are all without effects is the\n')
swap('# (3, 4, 5) or of the call of the one admitted pair. Nothing runs before the choice except the one computed actual the\n'
     '# opened reading needs (lmx_graph_select_whole; fable Р130), kept live while the selected call runs.\n',
     '# (3, 4, 5) or of the call of the one admitted pair. Nothing runs before the choice: the opened reading weighs a\n'
     '# Structure of the lexical space, read without an effect (lmx_graph_select_whole).\n')

io.open(path, 'w', encoding='utf-8', newline='').write(text)
print('lmx_graph_run.lm2: the choice before the evaluation applied; %d lines' % text.count('\n'))
