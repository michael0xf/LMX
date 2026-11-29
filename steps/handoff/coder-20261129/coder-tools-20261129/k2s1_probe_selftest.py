# coder: the probe form of tests/dyn/graph_input_pass.lm2 for a set WITHOUT the pass over the inputs
# (before K2 S1): the two launches stay and print their answers, the checks of the pass are dropped.
#   python -I k2s1_probe_selftest.py TEST_LM2 OUT_LM2
import io
import sys

text = io.open(sys.argv[1], 'r', encoding='utf-8', newline='').read()
start = text.index('    # The pass: x, y, z, w take the ordinals 0 to 3; the formals give them the numbers 2 to 5.\n')
stop = text.index('    # Only the last input supplied')
text = text[:start] + text[stop:]
old = 'fn: gi_expect ('
assert text.count(old) == 1
show = (
    'fn: gi_show (int: status; @: value c.LmxWalkValue; int: number) int\n'
    '    int: actual -1000\n'
    '    int: read c.lmx_graph_result_int(g, value, @ actual)\n'
    '    c.printf("input pass: status=%d read=%d value=%d norm=%d\\n", status, read, actual, number)\n'
    '    return: 0\n\n'
)
text = text.replace(old, show + old)
for case in ('100, 107', '45, 114'):
    assert text.count('gi_expect(g, status, @ result, ' + case + ')') == 1
text = text.replace('gi_expect(g, status, @ result, 100, 107)', 'gi_show(status, @ result, 100)')
text = text.replace('gi_expect(g, status, @ result, 45, 114)', 'gi_show(status, @ result, 45)')
# the print of the probe has no graph: take the number from the arena of the launch through the stored status line
text = text.replace(
    '    int: read c.lmx_graph_result_int(g, value, @ actual)\n'
    '    c.printf("input pass: status=%d read=%d value=%d norm=%d\\n", status, read, actual, number)\n',
    '    c.lmx_graph_result_int(g, value, @ actual)\n'
    '    c.printf("input pass: status=%d value=%d norm=%d\\n", status, actual, number)\n')
text = text.replace('fn: gi_show (int: status;', 'fn: gi_show (@: g c.LmxGraph; int: status;')
text = text.replace('gi_show(status, @ result, 100)', 'gi_show(g, status, @ result, 100)')
text = text.replace('gi_show(status, @ result, 45)', 'gi_show(g, status, @ result, 45)')
for line in ('    c.LmxGraphInputCursor: cursor\n', '    c.LmxGraphInput: input\n'):
    assert text.count(line) == 1
    text = text.replace(line, '')
old = 'c.lmx_graph_count(d) != 5U || c.lmx_graph_formal_width(g, d) != 6U'
assert text.count(old) == 1
text = text.replace(old, 'c.lmx_graph_count(d) != 5U')
old = '    # Five fields give six formals: the field `required` holds two declarations.\n'
assert text.count(old) == 1
text = text.replace(old, '    # Five fields: the field `required` holds two declarations.\n')
# the checker of the pass speaks of the Structures of the pass, which a set before S1 does not hold: drop it
start = text.index('# Does the input of the pass carry the numbers it must')
stop = text.index('fn: gi_check () int')
text = text[:start] + text[stop:]
io.open(sys.argv[2], 'w', encoding='utf-8', newline='').write(text)
print('written', sys.argv[2], len(text.split('\n')), 'lines')
