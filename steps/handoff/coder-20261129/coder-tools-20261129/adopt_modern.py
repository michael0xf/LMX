# coder: adopt a modern source of helper for a row of the tree: the header keeps the HEAD description lines of the old
# row verbatim and adds the migration line; the program body is helper's modern body byte for byte. No expectation is
# written here (take_expected.py gives the canonical dump of an earlier run of the same body).
#   python -I adopt_modern.py TREE_TESTS_GRAPH HELPER_MODERN_DIR OUT_DIR NAME [NAME ...]
import io
import sys

graph, modern, out = sys.argv[1:4]
MIGRATION = (
    '# The body over that data is given by the structural link (step 21.7 K2, S3: no form of call supplies a data): Code\n'
    '# is written inside Data and launched by the path `Data\\Code()`, over parent(Code) = Data. The former record\n'
    '# `call: Data Code` is no form.\n'
)
for name in sys.argv[4:]:
    old = io.open('%s/%s.lm3' % (graph, name), encoding='utf-8', newline='').read()
    new = io.open('%s/%s_modern.lm3' % (modern, name), encoding='utf-8', newline='').read()
    assert '\r' not in old and '\r' not in new
    old_lines = old.split('\n')
    head = []
    while old_lines and old_lines[0].startswith('#'):
        head.append(old_lines.pop(0))
    assert head, name
    assert 'call: Data Code' in old, 'the old row does not hold the expected record: ' + name
    new_lines = new.split('\n')
    while new_lines and new_lines[0].startswith('#'):
        new_lines.pop(0)
    body = '\n'.join(new_lines)
    assert body.endswith('\n') and 'Data\\Code()' in body, name
    text = '\n'.join(head) + '\n' + MIGRATION + body
    io.open('%s/%s.lm3' % (out, name), 'w', encoding='utf-8', newline='').write(text)
    print('%-34s head %d lines kept | body %d bytes' % (name, len(head), len(body.encode('utf-8'))))
