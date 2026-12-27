#!/usr/bin/env python3
# keys_run.py TOOL PROGRAMS_DIR OUT (haiku, 26 Dec 2026): the Tool's C of each program on its direct root (Probe\run()), in OUT/<name>/bin/lmx.c,
# the Tool's exit code and words in OUT/<name>/rc, and the C-door rows {name, key} of the program printed one line per program.
import re
import subprocess
import sys
from pathlib import Path

TOOL = Path(sys.argv[1]).resolve()
PROGS = Path(sys.argv[2])
OUT = Path(sys.argv[3])
RECIPE = 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n'
DIRECT = 'Probe\\run()\n'
ROW = re.compile(r'\{"([^"]+)", "([^"]*)", ')

for prog in sorted(PROGS.glob('*.lm2')):
    folder = OUT / prog.stem
    (folder / 'examples').mkdir(parents=True, exist_ok=True)
    (folder / 'bin').mkdir(exist_ok=True)
    (folder / 'examples/probe.lm2').write_text(prog.read_text(encoding='utf-8'), encoding='utf-8')
    (folder / 'recipe.lm2').write_text(RECIPE, encoding='utf-8')
    (folder / 'program.lm2').write_text(DIRECT, encoding='utf-8')
    done = subprocess.run([str(TOOL), str(folder / 'recipe.lm2'), str(folder), str(folder / 'program.lm2'), str(folder / 'bin')],
                          cwd=folder, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600)
    words = done.stdout.decode(errors='replace').replace(str(folder) + '/', '').strip().splitlines()
    (folder / 'rc').write_text(f'{done.returncode}\n' + '\n'.join(words[:6]) + '\n', encoding='utf-8')
    rows = []
    c_file = folder / 'bin' / 'lmx.c'
    if c_file.exists():
        for line in c_file.read_text(encoding='utf-8', errors='replace').splitlines():
            if 'lm_program_c_rows[' in line:
                rows = ROW.findall(line)
    shown = ' ; '.join(f'{name} [{key}]' for name, key in rows if name != 'sizeof' or True)
    first = words[0][:150] if words else ''
    print(f'{prog.stem}\trc {done.returncode}\t{first}\trows: {shown}', flush=True)
