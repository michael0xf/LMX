"""Assemble the single source of the normalize_lmx_closers port.

Parts, in order: the header, two helpers copied unchanged from the accepted static check (byte_at, vpush_char),
the byte, text and path helpers copied unchanged from the accepted catalogue checker (p4_*), the port core in
src/*.lm2 (scan, closers, markdown, sha256, report, cli), and the platform block whose main calls p10_cli.
"""
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATIC = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p02/app/static_check.lm2')
P4 = Path(__file__).resolve().parents[2] / 'p04' / 'app' / 'p4_core.lm2'
DST = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/normalize_lmx_closers.lm2')
assert STATIC.is_file() and P4.is_file()

static = STATIC.read_text(encoding='utf-8')
p4 = P4.read_text(encoding='utf-8')


def function_text(source, name):
    m = re.search(r'^fn: ' + name + r' .*?^end: ' + name + r'\n', source, re.M | re.S)
    assert m, name
    return m.group(0)


def p4_block(name):
    # the helper with its comment lines directly above it
    text = function_text(p4, name)
    start = p4.index(text)
    j = start
    lines_before = p4[:start].split('\n')
    comment = []
    for line in reversed(lines_before[:-1]):
        if line.startswith('#'):
            comment.insert(0, line)
        else:
            break
    return ('\n'.join(comment) + '\n' if comment else '') + text


HELPERS_P4 = [
    'p4_put', 'p4_puts', 'p4_put_byte', 'p4_put_size', 'p4_put_int', 'p4_put_json', 'p4_isspace', 'p4_isword',
    'p4_decode', 'p4_put_cp', 'p4_nonprintable', 'p4_repr', 'p4_normalize', 'p4_key', 'p4_key_less',
    'p4_suffix_at', 'p4_suffix_ok', 'p4_basename', 'p4_parent', 'p4_find_sep', 'p4_push_line',
    'p4_prefix_of', 'p4_ignored_msg', 'p4_short_help', 'p4_kind', 'p4_mkdirs', 'p4_utf8_chunk',
    'p4_decode_message', 'p4_read_text', 'p4_oserror', 'p4_readerror',
]

os_index = static.index('\nos:\n')
os_block = static[os_index + 1:]
assert os_block.count('static_cli(argc, argv)') == 2
os_block = os_block.replace('static_cli(argc, argv)', 'p10_cli(argc, argv)')

HEADER = (
    'include: "<stdio.h>" "<stdlib.h>" "<string.h>" "<direct.h>" "<errno.h>"\n'
    '\n'
    '# Port of docs/tools/normalize_lmx_closers.py on L2 (bounded lexical/layout closer normalizer). The scan, the\n'
    '# normalization, the markdown fences, the report and the command line follow the script.\n'
    '\n'
    '# Unsigned byte at position i of a string, as the static check reads it.\n'
)
parts = [HEADER, function_text(static, 'byte_at'),
         '\n# Appends a value to a growable list of strings (the list, its count and its capacity).\n',
         function_text(static, 'vpush_char'), '\n']
for name in HELPERS_P4:
    parts.append(p4_block(name) + '\n')
PARTS = HERE.parent / 'parts'
for src in sorted(PARTS.glob('*.lm2')):
    parts.append('\n# ---- ' + src.name + ' ----\n')
    parts.append(src.read_text(encoding='utf-8').rstrip('\n') + '\n')
parts.append('\n' + os_block)
text = ''.join(parts)
DST.write_text(text, encoding='utf-8', newline='\n')
names = re.findall(r'^fn: (\w+) ', text, re.M)
print('written', DST, 'lines', text.count('\n'), 'functions', len(names),
      'duplicates', [n for n, c in Counter(names).items() if c > 1])
