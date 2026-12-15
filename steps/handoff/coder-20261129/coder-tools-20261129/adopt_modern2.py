# coder: adopt four more modern sources of helper with final headers: the HEAD description lines of the old row are
# kept verbatim, then the migration lines given here; the program body is helper's modern body byte for byte.
#   python -I adopt_modern2.py TREE_TESTS_GRAPH HELPER_MODERN_DIR OUT_DIR
import io
import sys

graph, modern, out = sys.argv[1:4]
ROWS = {
    'declaration_site_projection': (
        'call(D Code)',
        '# The bodies over that data are given by the structural link (step 21.7 K2, S3: no form of call supplies a data):\n'
        '# Code and Inline are written inside D and launched by the paths `D\\Code()` and `D\\Inline()`, over their parent;\n'
        '# the write of Inline goes to its own slot by the record path `Inline\\seen := x`. The former records\n'
        '# `call(D Code)` and `call(Inline)` are no form.\n',
    ),
    'declsel_c09': (
        'call(C)',
        '# Step 21.7 K2, S3: `call(C)` executes C over its actual parent, parent(C) = the data of main, where the fn foo\n'
        '# and the fn bar are declared: its records call them and Observed\\seen takes 11. The reading over itself\n'
        '# (Sol and Astra, 2026-11-25).\n',
    ),
    'declsel_c10': (
        'call(C)',
        '# Step 21.7 K2, S3: `call(C)` executes C over its actual parent, parent(C) = the data of main, where the subs foo\n'
        '# and bar are declared: its records call them and Observed\\seen takes 11. The reading over itself\n'
        '# (Sol and Astra, 2026-11-25).\n',
    ),
    'declsel_launch_calls': (
        'call(C)',
        '# Step 21.7 K2, S3: `call(C)` executes C over its actual parent, parent(C) = the data of main, where the fn foo\n'
        '# is declared: its single record calls foo and Observed\\seen takes 1. The reading over itself\n'
        '# (Sol and Astra, 2026-11-25).\n',
    ),
}
for name, (needle, migration) in ROWS.items():
    old = io.open('%s/%s.lm3' % (graph, name), encoding='utf-8', newline='').read()
    new = io.open('%s/%s_modern.lm3' % (modern, name), encoding='utf-8', newline='').read()
    assert '\r' not in old and '\r' not in new
    assert needle in old, name
    old_lines = old.split('\n')
    head = []
    while old_lines and old_lines[0].startswith('#'):
        head.append(old_lines.pop(0))
    new_lines = new.split('\n')
    while new_lines and new_lines[0].startswith('#'):
        new_lines.pop(0)
    body = '\n'.join(new_lines)
    assert body.endswith('\n'), name
    text = '\n'.join(head) + '\n' + migration + body
    io.open('%s/%s.lm3' % (out, name), 'w', encoding='utf-8', newline='').write(text)
    print('%-34s head %d lines kept | body %d bytes' % (name, len(head), len(body.encode('utf-8'))))
