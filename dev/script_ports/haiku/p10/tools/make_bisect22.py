"""Bisect inside the command section 22_main: keeps the named functions of that section (the core parts before it are
kept as assembled by make_bisect.py) and stubs p10_cli when it is not kept. Usage:
    python make_bisect22.py <function names...>
The assembled source is re-created first so the variant never works on a stale file."""
import re
import subprocess
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent / 'app'
names = sys.argv[1:]
subprocess.run([sys.executable, '-I', '-B', str(APP / 'assemble_p10.py')], check=True)
target = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/normalize_lmx_closers.lm2')
text = target.read_text(encoding='utf-8')
start = text.index('# ---- 22_main.lm2 ----')
os_at = text.index('\nos:\n')
section = text[start:os_at]
chunks = re.findall(r'^fn: (\w+) .*?^end: \1\n', section, re.M | re.S)
bodies = [m.group(0) for m in re.finditer(r'^fn: (\w+) .*?^end: \1\n', section, re.M | re.S)]
kept = [b for b, n in zip(bodies, chunks) if n in names]
if 'p10_cli' not in names:
    kept.append('fn: p10_cli (int: argc; char@@: argv) int\n    return: 0\nend: p10_cli\n')
variant = text[:start] + '# ---- 22_main.lm2 (bisect) ----\n' + '\n'.join(kept) + '\n' + text[os_at:]
target.write_text(variant, encoding='utf-8', newline='\n')
print('kept', [n for n in chunks if n in names], 'lines', variant.count('\n'))
