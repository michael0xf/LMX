# coder: build the .expected file of a root-description row from the AFTER block of a probe run's interpreter log.
# The block must carry the values written down before the run; the caller checks them.
#   python -I probe_expected.py PROBE_OUT_DIR PROBE_NAME TARGET_EXPECTED
import io
import sys

source, name, target = sys.argv[1:4]
text = io.open(source + '/' + name + '/interp.log', encoding='utf-8', errors='replace').read()
begin = text.index('GRAPH-AFTER-BEGIN\n') + len('GRAPH-AFTER-BEGIN\n')
end = text.index('GRAPH-AFTER-END', begin)
block = text[begin:end].replace('\r\n', '\n')
assert block.endswith('\n') and block.count('\n') >= 3, block
io.open(target, 'w', encoding='utf-8', newline='').write(block)
print('%s: %d lines, %d bytes' % (target.replace('\\', '/').rsplit('/', 1)[1], block.count('\n'), len(block.encode('utf-8'))))
print(block)
