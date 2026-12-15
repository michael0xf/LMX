"""Builds a bisecting variant of the assembled port: only the core parts named on the command line are kept (their
markers are "# ---- NAME.lm2 ----"); p10_cli is stubbed when 22_main is not kept. The assembled source is first
re-created from the parts, so the variant never works on a stale file."""
import subprocess
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent / 'app'
keep = sys.argv[1:]
subprocess.run([sys.executable, '-I', '-B', str(APP / 'assemble_p10.py')], check=True)
target = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/normalize_lmx_closers.lm2')
text = target.read_text(encoding='utf-8')
head_end = text.index('# ---- 10_scan.lm2 ----')
os_at = text.index('\nos:\n')
core = text[head_end:os_at]
sections = []
current = None
for line in core.split('\n'):
    if line.startswith('# ---- ') and line.endswith(' ----'):
        current = line[len('# ---- '):-len(' ----')]
        sections.append([current, []])
    elif sections:
        sections[-1][1].append(line)
kept = []
for name, body in sections:
    if name[:-len('.lm2')] in keep:
        kept.append('\n# ---- ' + name + ' ----\n' + '\n'.join(body))
stub = ''
if '22_main' not in keep:
    stub = 'fn: p10_cli (int: argc; char@@: argv) int\n    return: 0\nend: p10_cli\n'
variant = text[:head_end] + ''.join(kept) + '\n' + stub + text[os_at:]
target.write_text(variant, encoding='utf-8', newline='\n')
print('variant parts', keep, 'lines', variant.count('\n'))
