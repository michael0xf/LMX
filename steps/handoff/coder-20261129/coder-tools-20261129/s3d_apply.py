# coder: apply the S3 region (candidate D) to lmx_graph_run.lm2 by exact markers. The text comes from a file written
# with the Write tool: no escape passes through a shell.
#   python -I s3d_apply.py RUN_SOURCE REGION_FILE
import io
import sys

path, region_path = sys.argv[1:3]
region = io.open(region_path, encoding='utf-8', newline='').read()
assert '\r' not in region
a0 = region.index('# The data and the code of a launch by the receiver call')
a1 = region.index('# The receiver call itself (the book #call-receivers')
part1 = region[:a0].rstrip('\n') + '\n'
part2 = region[a1:]
assert part2.endswith('    return: status\n\n')

text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text
for control in ('\x0c', '\x0b', '\x00'):
    assert control not in text, 'control byte in source'

b0 = text.index('# The receiver call (the book #call-receivers, #structural-call; the author 2026-11-11; step 21.7 K2, S3): the code is')
b1 = text.index('end: lmx_graph_eval_explicit_call\n', b0) + len('end: lmx_graph_eval_explicit_call\n')
old1 = text[b0:b1]
text = text[:b0] + part1 + text[b1:]

c0 = text.index('# The two-argument form of the receiver (the book #call-receivers, #structural-call; step 21.7 K2, S3)')
c1 = text.index('# The same launch of a record without actuals; a record with actuals reaches the launch through the structural call')
old2 = text[c0:c1]
text = text[:c0] + part2 + text[c1:]

io.open(path, 'w', encoding='utf-8', newline='').write(text)
print('old evaluator region %d bytes -> %d; old call_explicit %d bytes -> %d' % (len(old1.encode('utf-8')), len(part1.encode('utf-8')), len(old2.encode('utf-8')), len(part2.encode('utf-8'))))
print('call_explicit definitions: %d; eval_explicit_call_value definitions: %d' % (text.count('fn: lmx_graph_call_explicit ('), text.count('fn: lmx_graph_eval_explicit_call_value (')))
