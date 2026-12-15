# coder: turn probes that met their expectations into row files outside the tree: copy the source and take the
# AFTER block of the interpreter's log of a chosen run as the .expected dump. The values must have been written
# down before the run; the caller compares them.
#   python -I probes_to_rows.py PROBE_DIR RUN_DIR OUT_DIR NAME [NAME ...]
import io
import os
import sys

probe, run, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
for name in sys.argv[4:]:
    source = io.open(probe + '/' + name + '.lm3', encoding='utf-8', newline='').read()
    assert '\r' not in source and source.endswith('\n'), name
    text = io.open(run + '/' + name + '/interp.log', encoding='utf-8', errors='replace').read()
    begin = text.index('GRAPH-AFTER-BEGIN\n') + len('GRAPH-AFTER-BEGIN\n')
    end = text.index('GRAPH-AFTER-END', begin)
    block = text[begin:end].replace('\r\n', '\n')
    assert block.endswith('\n'), name
    io.open(out + '/' + name + '.lm3', 'w', encoding='utf-8', newline='').write(source)
    io.open(out + '/' + name + '.expected', 'w', encoding='utf-8', newline='').write(block)
    print('%-40s source %5d bytes | expected %2d lines' % (name, len(source.encode('utf-8')), block.count('\n')))
