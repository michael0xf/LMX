# coder: a row marked 3 is a refusal of the TRANSLATION (the author's clarification of 2026-11-26: the diagnostics of a
# known or a potential ambiguity comes out of the translation before a successful call is generated): the interpreter
# answers the number of the row with its dump, as for a refusal of the run; the native and the forced routes answer the
# same number at emit-check with the tool's line `graph: emit answered N`; no program is emitted, translated, compiled,
# linked or run. The dispatcher accepts 3; bld_graph_check judges it.
#   python -I s3g_tool.py SELFBUILD_DIR
import io
import sys

root = sys.argv[1].rstrip('/')


def patch(rel, swaps):
    path = root + '/' + rel
    text = io.open(path, encoding='utf-8', newline='').read()
    assert '\r' not in text
    for old, new, count in swaps:
        assert text.count(old) == count, '%s: found %d times, wanted %d: %r' % (rel, text.count(old), count, old[:70])
        text = text.replace(old, new)
    io.open(path, 'w', encoding='utf-8', newline='').write(text)
    print('%s patched' % rel)


if 'c.strcmp(args[11], "3") = 0' in io.open(root + '/tools/lmxtool_methods.lm2', encoding='utf-8').read():
    print('tools/lmxtool_methods.lm2 patched already')
else:
  patch('tools/lmxtool_methods.lm2', [
    ('''                if: c.strcmp(args[11], "2") = 0
                    expected_exit := 2
                    interp_exit := "2"
                else:
                    if: c.strcmp(args[11], "0") != 0
                        c.fputs("graph-check: expected exit must be 0, 1 or 2\\n", c.stderr)
                        return: 2
                    ---
                ---
''',
     '''                if: c.strcmp(args[11], "2") = 0
                    expected_exit := 2
                    interp_exit := "2"
                else:
                    # 3 marks a refusal of the translation: the emitter's diagnosis answers the number of field 14 at
                    # emit-check in the native and the forced mode, before a program is emitted (bld_graph_check).
                    if: c.strcmp(args[11], "3") = 0
                        expected_exit := 3
                    else:
                        if: c.strcmp(args[11], "0") != 0
                            c.fputs("graph-check: expected exit must be 0, 1, 2 or 3\\n", c.stderr)
                            return: 2
                        ---
                    ---
                ---
''', 1),
    ('''|| (expected_exit = 2 && interp_exit[0] = 48)
''',
     '''|| (expected_exit = 2 && interp_exit[0] = 48) || (expected_exit = 3 && interp_exit[0] = 48)
''', 1),
  ])

build = io.open(root + '/tools/build.lm2', encoding='utf-8', newline='').read()
assert '\r' not in build
assert 'fn: bld_graph_check (' in build
front, rest = build.split('fn: bld_graph_check (', 1)
head, loop = rest.split('    while: m < 2\n        mode := "native"\n', 1)
head = front + 'fn: bld_graph_check (' + head
loop, tail = loop.split('        m := m + 1\n', 1)
assert loop.count('expected_exit != 2') == 5, loop.count('expected_exit != 2')
assert loop.count('        if: expected_exit = 2\n            a[3] := interp_exit\n') == 1
loop = loop.replace('        if: expected_exit = 2\n            a[3] := interp_exit\n',
                    '        if: expected_exit = 2 || expected_exit = 3\n            a[3] := interp_exit\n')
old = '        if: ok != 0 && expected_exit = 2\n            ok := file_has_line(txt_path(dir, "emit.log"), txt_cat("graph: build answered ", interp_exit))\n'
assert loop.count(old) == 1
loop = loop.replace(old, old +
                    '        # A refusal of the translation (a row marked 3): emit-check answers the row\'s N and its log says so; no\n'
                    '        # program is emitted, so nothing is translated, compiled, linked or run after it.\n'
                    '        if: ok != 0 && expected_exit = 3\n'
                    '            ok := file_has_line(txt_path(dir, "emit.log"), txt_cat("graph: emit answered ", interp_exit))\n')
assert loop.count('expected_exit != 2') == 5
loop = loop.replace('expected_exit != 2', 'expected_exit < 2')
old_doc = ('# -- the interpreter\'s `run` and emit-check alike --, no graph is built, so no dump is printed, and no program is\n'
           '# emitted, translated, compiled, linked or run.\n')
assert head.count(old_doc) == 1
head = head.replace(old_doc,
                    '# -- the interpreter\'s `run` and emit-check alike --, no graph is built, so no dump is printed, and no program is\n'
                    '# emitted, translated, compiled, linked or run; and 3 for a refusal of the translation (the author\'s\n'
                    '# clarification of 2026-11-26; lmx_graph_call_diagnosis, lmx_graph_structural_diagnosis): the interpreter\n'
                    '# answers interp_exit with its dump, as for a refusal of the run, and the native and forced modes answer the\n'
                    '# same number at emit-check with the tool\'s line `graph: emit answered N` -- no program is emitted.\n')
io.open(root + '/tools/build.lm2', 'w', encoding='utf-8', newline='').write(head + '    while: m < 2\n        mode := "native"\n' + loop + '        m := m + 1\n' + tail)
print('tools/build.lm2 patched')
