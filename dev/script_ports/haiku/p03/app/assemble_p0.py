"""Assemble the single source of the host oracle port: header, three helpers copied unchanged
from the accepted static check (byte_at, json_out, gen_stamp), the new core, and the platform block
whose main calls p0_cli."""
import re
from collections import Counter
from pathlib import Path

DST = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p03/app/p0_host_oracle.lm2')
assert DST.name == 'p0_host_oracle.lm2' and str(DST)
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
os_block = os_block.replace('static_cli(argc, argv)', 'p0_cli(argc, argv)')

HEADER = (
    'include: "<stdio.h>" "<stdlib.h>" "<string.h>" "<limits.h>" "<time.h>"\n'
    '\n'
    '# Port of docs/com.mtk.map/validation/p0_host_oracle.py on L2.\n'
    '# The script runs its arithmetic and checkpoint checks, reads expectations.json and the six fixtures,\n'
    '# writes validation/p0_host_report.json and prints one summary line. Every refusal exits 1.\n'
    '# Messages are short; the Python traceback is not reproduced.\n'
    '\n'
)
CORE = (Path(__file__).resolve().parent / 'p0_core.lm2').read_text(encoding='utf-8')

parts = [
    HEADER,
    '# Unsigned byte at position i of a string, as the static check reads it.\n',
    function_text('byte_at'),
    '\n# UTC timestamp in the format of datetime.isoformat(); microseconds are included, the fraction is omitted at zero.\n',
    function_text('gen_stamp'),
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
print('static_cli left', text.count('static_cli'))
