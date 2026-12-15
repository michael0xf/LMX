# coder: final sources of the remaining old-form rows: the HEAD description lines of the old row verbatim, then the
# S3 note (the translation and its norm), then the program body -- helper's modern body or the body of a coder probe.
#   python -I s3_adopt_rest.py TREE_TESTS_GRAPH WORK_DIR OUT_DIR
import io
import os
import sys

graph, work, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)

HELPER = work + '/helper3/modern/'
PROBE = work + '/probe/'


def head_and_body(text):
    lines = text.split('\n')
    head = []
    while lines and lines[0].startswith('#'):
        head.append(lines.pop(0))
    return head, '\n'.join(lines)


ROLES = r"""# Norm: the book #structural-call (the data is parent(C)), the roles of data and code (#data-code-roles: «in code it
# checks the type on its own line»)."""

NOTES = {
    'deferred_reference_type_refused': (
        HELPER + 'deferred_reference_type_refused_modern.lm3',
        r"""# Step 21.7 K2, S3: the record Code is written inside D and launched by `D\Code()` over its data parent(Code) = D.
# Its first line declares the reference `@: p int data[touch()]` where D holds the int place p: the type is checked on
# that line, before the initializer's effects -- `touch` is not called and `seen` stays 0. The launch answers 4. The
# former record `call(D; Code)` is no form.
""" + ROLES),
    'deferred_numeric_type_refused': (
        HELPER + 'deferred_numeric_type_refused_modern.lm3',
        r"""# Step 21.7 K2, S3: the record Code is written inside D and launched by `D\Code()` over its data parent(Code) = D.
# Its first line declares `int: p touch()` where D holds the reference place `@: p Target`: the type is checked on
# that line, before the initializer's effects -- `touch` is not called and `reached` stays 0. The launch answers 4.
# The former record `call(D; Code)` is no form.
""" + ROLES),
    'frame_computed_description': (
        HELPER + 'frame_computed_description_modern.lm3',
        r"""# Step 21.7 K2, S3: the structural link carries the scene -- the record Code is written inside Inputs next to the
# computed description `int: x tick()`; main selects it by the alias `@: body Inputs\Code` and calls
# `call(code := body)` twice (the translation of the machine row frame_description_gc). The first launch reads the
# description once (ticks 1, total 80); the body writes `data\x := 9` into the parent, so the second launch reads the
# new source (total 18) and the root read gives 9. The former records `call(source; body)` are no form.
# Norm: the book #structural-call, #call-frame-20261115 (the read of a computed place executes the declaration's
# expression once at the read)."""),
    'physical_reference_int_refused': (
        HELPER + 'physical_reference_int_refused_modern.lm3',
        r"""# Step 21.7 K2, S3: the record Types is written inside Bad and launched by `Bad\Types()` over its data
# parent(Types) = Bad. Its first line declares the reference `@: p int` where Bad holds the int place p (99): the
# type is checked on that line, before the second declaration is reached and before any effect -- `Observed\after` is
# not written. The launch answers 4. The former record `call(Bad; Types\code)` is no form.
""" + ROLES),
    'physical_reference_structure_refused': (
        HELPER + 'physical_reference_structure_refused_modern.lm3',
        r"""# Step 21.7 K2, S3: the record Types is written inside Bad and launched by `Bad\Types()` over its data
# parent(Types) = Bad. The first line, `@: p int`, accepts Bad's reference producer `@: p int data[touch()]` without
# executing it (calls stay 0); the second, `@: s A`, requires a Structure reference and refuses the int place s of Bad
# (99) before any effect -- `Observed\after` is not written. The launch answers 4. The former record
# `call(Bad; Types\code)` is no form.
""" + ROLES),
    'physical_reference_type_only': (
        HELPER + 'physical_reference_type_only_modern.lm3',
        r"""# Step 21.7 K2, S3: the record Types is written inside Build and launched by `Build\Types()` over its data
# parent(Types) = Build. Types holds only the reference declarations `@: p int` and `@: s A`: they are checked on
# their lines against the places of Build (p is a reference to int, s is a reference to A), and nothing is executed
# or stored. Build keeps its prepared places: p stays the reference to i (3), s stays A (v 7). The former record
# `call(data; Types\data)` is no form.
# Norm: the book #structural-call, the roles of data and code (#data-code-roles)."""),
    'struct_launch_given': (
        HELPER + 'struct_launch_given_modern.lm3',
        r"""# Step 21.7 K2, S3: the structural link carries the part of Step -- the record Step is written inside Inner and
# launched by `Inner\Step()` twice over its parent: both explicit writes reach Inner\x, 1 + 10 + 10 = 21 (seen 21).
# The former records `Step(Inner)` and `Step(data := Inner)` are record launches with an actual; with Step written
# inside Inner they are one chosen entry. The self-launch of Twice, a record accumulating into its own place when
# launched over itself, has no form under the norm (a call executes the chosen record over its parent); the own place
# and the parent's place are told apart by `call_point_own_and_parent` and `call_own_place_not_published`.
# Norm: the book #structural-call («The selected Structure C is executed in CODE; its actual parent supplies DATA»),
# #call-frame-20261115."""),
    # the four whose body is the coder probe: the note is the probe's own text after its first line
    'ordinary_data_model': (PROBE + 'ordinary_data_model.lm3', None),
    'ordinary_data_launch': (PROBE + 'ordinary_data_launch.lm3', None),
    'struct_launch_literal': (PROBE + 'struct_launch_literal.lm3', None),
    'place_reference_unknown': (PROBE + 'place_reference_unknown.lm3', None),
}

for name, (source, note) in NOTES.items():
    old = io.open('%s/%s.lm3' % (graph, name), encoding='utf-8', newline='').read()
    new = io.open(source, encoding='utf-8', newline='').read()
    assert '\r' not in old and '\r' not in new
    old_head, _ = head_and_body(old)
    new_head, body = head_and_body(new)
    assert old_head and new_head and body.endswith('\n'), name
    if note is None:
        # the probe starts with the first HEAD line; its other lines are the note
        assert new_head[0] == old_head[0], name
        lines = old_head + new_head[1:]
    else:
        lines = old_head + note.split('\n')
    if name == 'struct_launch_given':
        assert body.count('    int: twice 0\n') == 1
        body = body.replace('    int: twice 0\n', '')
    text = '\n'.join(lines) + '\n' + body
    assert not [c for c in text if ord(c) < 32 and c not in '\n\t'], name
    io.open('%s/%s.lm3' % (out, name), 'w', encoding='utf-8', newline='').write(text)
    print('%-34s HEAD lines %d | note lines %d | body %d bytes' % (name, len(old_head), len(lines) - len(old_head), len(body.encode('utf-8'))))
