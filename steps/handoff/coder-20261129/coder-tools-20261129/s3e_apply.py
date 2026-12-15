# coder: second S3 region (candidate E): restore the two receiver-reading functions of HEAD unchanged, then put the
# new record reading of call and the evaluator. Text comes from a file written with the Write tool.
#   python -I s3e_apply.py RUN_SOURCE HEAD_SOURCE REGION_FILE
import io
import sys

path, head_path, region_path = sys.argv[1:4]
region = io.open(region_path, encoding='utf-8', newline='').read()
head = io.open(head_path, encoding='utf-8', newline='').read()
text = io.open(path, encoding='utf-8', newline='').read()
for name, blob in (('region', region), ('head', head), ('source', text)):
    assert '\r' not in blob, name
    for control in ('\x0c', '\x0b', '\x00'):
        assert control not in blob, 'control byte in ' + name

first = '# The attempt to open the one actual of a receiver record'
stop = '# The receiver call (the book, call-receivers; the author 2026-11-11): the actual code and data are selected when the'
a = head.index(first)
b = head.index(stop, a)
original = head[a:b]
assert original.count('fn: ') == 2, original.count('fn: ')
assert 'lmx_graph_receiver_opened (c.LmxGraph@: g; c.Lmx@: scope; char@: head; @: value; c.Lmx@@: opened) int' in original

a2 = text.index(first)
b2 = text.index('fn: lmx_graph_eval_explicit_call (', a2)
b2 = text.index('end: lmx_graph_eval_explicit_call\n', b2) + len('end: lmx_graph_eval_explicit_call\n')
old = text[a2:b2]
text = text[:a2] + original + region + text[b2:]
io.open(path, 'w', encoding='utf-8', newline='').write(text)
print('old region %d bytes -> original %d + new %d bytes' % (len(old.encode('utf-8')), len(original.encode('utf-8')), len(region.encode('utf-8'))))
for needle in ('fn: lmx_graph_receiver_opened (', 'fn: lmx_graph_receiver_reading (', 'fn: lmx_graph_call_record_reading (', 'fn: lmx_graph_eval_explicit_call_value (', 'fn: lmx_graph_call_explicit ('):
    print('%-52s %d' % (needle, text.count(needle)))
print('map export left: %d' % text.count('size_t@@: map'))
