# coder: in the adapter the emitter writes (lm_graph_emit_methods of l2_graph_tool.lm2) the local that holds the
# result of the open frame's executor is named l2_frame_value (the root body has its own l2_opened of another kind).
#   python -I s3f_rename.py FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text
start = text.index('    fn: lm_graph_method%d (@: void owner;')
stop = text.index('end: lm_graph_method%d\\nend: external', start)
part = text[start:stop]
assert part.count('l2_opened') == 4, part.count('l2_opened')
part = part.replace('l2_opened', 'l2_frame_value')
text = text[:start] + part + text[stop:]
assert text.count('l2_frame_value') == 4
io.open(path, 'w', encoding='utf-8', newline='').write(text)
line = text[:start].count('\n') + 1
print('renamed 3 occurrences in line %d; l2_opened left in the file: %d' % (line, text.count('l2_opened')))
