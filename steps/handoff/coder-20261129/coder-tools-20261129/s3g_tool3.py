# coder: a row marked 3 (a refusal of the translation) is refused by the translation in the NATIVE mode alone; the
# program emitted for the kernel's interpreter (the forced mode) is emitted as usual and refuses when it runs, as a row
# marked 1 does -- the translation's refusal is recorded apart from the interpreted preparation (Sol,
# CODER-S3-STATIC-ADMISSION-AUTHOR-20261126-01). selfbuild/tools/build.lm2, bld_graph_check.
#   python -I s3g_tool3.py SELFBUILD_DIR
import io
import sys

root = sys.argv[1].rstrip('/')
path = root + '/tools/build.lm2'
build = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in build
front, rest = build.split('fn: bld_graph_check (', 1)
head, loop = rest.split('    while: m < 2\n        mode := "native"\n', 1)
loop, tail = loop.split('        m := m + 1\n', 1)


def swap(text, old, new, count=1):
    assert text.count(old) == count, 'found %d times, wanted %d: %r' % (text.count(old), count, old[:70])
    return text.replace(old, new)


loop = swap(loop,
            '        # program is emitted, so nothing is translated, compiled, linked or run after it.\n'
            '        if: expected_exit = 2 || expected_exit = 3\n'
            '            a[3] := interp_exit\n',
            '        # program is emitted, so nothing is translated, compiled, linked or run after it. A row marked 3 is refused\n'
            '        # by the translation in the native mode alone (below): the program emitted for the kernel\'s interpreter,\n'
            '        # the forced mode, is emitted as usual and refuses when it runs, as a row marked 1 does.\n'
            '        if: expected_exit = 2 || (expected_exit = 3 && m = 0)\n'
            '            a[3] := interp_exit\n')
loop = swap(loop,
            '        # A refusal of the translation (a row marked 3): emit-check answers the row\'s N and its log says so; no\n'
            '        # program is emitted, so nothing is translated, compiled, linked or run after it.\n'
            '        if: ok != 0 && expected_exit = 3\n',
            '        # A refusal of the translation (a row marked 3, the native mode): emit-check answers the row\'s N and its\n'
            '        # log says so; no program is emitted, so nothing is translated, compiled, linked or run after it.\n'
            '        if: ok != 0 && expected_exit = 3 && m = 0\n')
assert loop.count('expected_exit < 2') == 5, loop.count('expected_exit < 2')
loop = loop.replace('expected_exit < 2', '(expected_exit < 2 || expected_exit = 3)')
loop = swap(loop, 'bld_run(exe, expected_exit, 0, dir, log, rec)', 'bld_run(exe, run_exit, 0, dir, log, rec)')
head = swap(head, '    int: fails 0\n', '    int: fails 0\n    int: run_exit 0\n')
head = swap(head, '    dir_make(out)\n', '    # The exit a program of the row is expected to end with: 0 for a success, 1 for a refusal of the run and for a\n'
            '    # row marked 3 in the forced mode (that program is emitted and refuses when it runs).\n'
            '    run_exit := (cast: (int) (expected_exit != 0))\n    dir_make(out)\n')
old_doc = ('# answers interp_exit with its dump, as for a refusal of the run, and the native and forced modes answer the\n'
           '# same number at emit-check with the tool\'s line `graph: emit answered N` -- no program is emitted.\n')
front = swap(front, old_doc,
            '# answers interp_exit with its dump, as for a refusal of the run; the native mode answers the same number at\n'
            '# emit-check with the tool\'s line `graph: emit answered N` -- no program is emitted; the forced mode (the program\n'
            '# emitted for the kernel\'s interpreter) is emitted as usual and refuses when it runs, as a row marked 1 does.\n')
io.open(path, 'w', encoding='utf-8', newline='').write(
    front + 'fn: bld_graph_check (' + head + '    while: m < 2\n        mode := "native"\n' + loop + '        m := m + 1\n' + tail)
print('tools/build.lm2: a row marked 3 in the forced mode refuses as a run')
