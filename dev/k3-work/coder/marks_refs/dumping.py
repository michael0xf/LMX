# The four tests made to print what the emitter gave wherever it differs from the expected text (a scratch tree only).
import sys, re
tree = sys.argv[1]
for name in ('l1_emit_fn', 'l1_emit_header', 'l1_receivers', 'l1_unit'):
    p = '%s/lmx-dev/kernel-3/tests/%s.lm2' % (tree, name)
    s = open(p, 'rb').read().decode('utf-8').replace('\r\n', '\n')
    m = re.search(r'^( +)if: text = 0 \|\| expected = 0\n.*?compare\(text expected count\) != 0\n +return: 1\n +return: 0\n', s, re.M | re.S)
    a = m.group(1)
    body = [
        'if: text = 0 || expected = 0',
        '    return: 1',
        'count :size_t Memory\\text\\measure(expected)',
        'if: Memory\\text\\measure(text) = count && Memory\\left_right_count\\compare(text expected count) = 0',
        '    return: 0',
        'Platform\\text\\line("<<<ACTUAL")',
        'Platform\\text\\line(text)',
        'Platform\\text\\line(">>>ACTUAL")',
        "if: text[0] = '/' && text[1] = '*'",
        '    return: 0',
        'return: 1']
    s = s[:m.start()] + ''.join(a + l + '\n' for l in body) + s[m.end():]
    open(p, 'wb').write(s.encode('utf-8'))
    print('dumping', name)
