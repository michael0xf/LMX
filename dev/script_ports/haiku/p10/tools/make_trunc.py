"""Bisect inside p10_run: keeps the command section as assembled, but ends p10_run just before the first line that
contains the marker (the function is closed with return: 0). Usage: python make_trunc.py <marker text>."""
import subprocess
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent / 'app'
marker = sys.argv[1]
subprocess.run([sys.executable, '-I', '-B', str(APP / 'assemble_p10.py')], check=True)
target = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/normalize_lmx_closers.lm2')
text = target.read_text(encoding='utf-8')
start = text.index('fn: p10_run ')
end = text.index('end: p10_run\n', start) + len('end: p10_run\n')
body = text[start:end]
lines = body.split('\n')
cut = next(i for i, l in enumerate(lines) if marker in l)
kept = lines[:cut] + ['    return: 0', 'end: p10_run', '']
variant_fn = '\n'.join(kept)
# the command-section helpers stay as they are; only p10_run is truncated
target.write_text(text[:start] + variant_fn + text[end:], encoding='utf-8', newline='\n')
print('p10_run cut at line', cut, 'of', len(lines), 'marker', marker)
