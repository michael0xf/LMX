"""Assemble the single source of the check_lmx_sources port: header, two helpers copied unchanged from
the accepted static check (byte_at, vpush_char), the new core, and the platform block whose main calls p4_cli."""
import re
from collections import Counter
from pathlib import Path

DST = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p04/app/check_lmx_sources.lm2')
assert DST.name == 'check_lmx_sources.lm2' and str(DST)
STATIC = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p02/app/static_check.lm2')
assert STATIC.is_file()

static = STATIC.read_text(encoding='utf-8')


def function_text(name):
    m = re.search(r'^fn: ' + name + r' .*?^end: ' + name + r'\n', static, re.M | re.S)
    assert m, name
    return m.group(0)


os_index = static.index('\nos:\n')
os_block = static[os_index + 1:]
assert os_block.count('static_cli(argc, argv)') == 2
os_block = os_block.replace('static_cli(argc, argv)', 'p4_cli(argc, argv)')

HEADER = (
    'include: "<stdio.h>" "<stdlib.h>" "<string.h>" "<direct.h>"\n'
    '\n'
    '# Port of docs/core_catalog/tools/check_lmx_sources.py on L2 (bounded static checks of the generated LMX\n'
    '# source subset). The checks, the report and the stdout line follow the script; argparse errors exit 2.\n'
    '\n'
    '# Unsigned byte at position i of a string, as the static check reads it.\n'
)
CORE = (Path(__file__).resolve().parent / 'p4_core.lm2').read_text(encoding='utf-8')

parts = [
    HEADER,
    function_text('byte_at'),
    '\n# Appends a value to a growable list of strings (the list, its count and its capacity).\n',
    function_text('vpush_char'),
    '\n',
    CORE.rstrip('\n') + '\n',
    '\n',
    os_block,
]
text = ''.join(parts)
DST.write_text(text, encoding='utf-8', newline='\n')

names = re.findall(r'^fn: (\w+) ', text, re.M)
print('written', DST, 'lines', text.count('\n'), 'functions', len(names),
      'duplicates', [n for n, c in Counter(names).items() if c > 1])
print('static_cli left', text.count('static_cli'), 'p4_cli calls', text.count('p4_cli(argc, argv)'))
