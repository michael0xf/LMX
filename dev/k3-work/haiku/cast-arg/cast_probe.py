#!/usr/bin/env python3
# cast_probe.py (haiku, 26 Dec 2026): the cast rows (cast_direct, cast_place) on both roads, through check.py's own run_one,
# with the header folder of check/pty added to the C compile line, as pty/build.sh gives it (-I"$here").
# --keep DIR keeps the Tool's C of both roads: DIR/<row>/direct/bin/lmx.c (translator road) and DIR/<row>/letter/bin/lmx.c (interpreter road).
# Usage, in WSL from the repository root, with TOOL, CC and ATOMIC in the environment:
#   python3 -B dev/k3-work/haiku/cast-arg/cast_probe.py --keep OUT cast_direct.lm2 cast_place.lm2
import os
import subprocess
import sys
from pathlib import Path

REPO = Path('/mnt/c/Nyasha_Planet/LMX')
HERE = Path(__file__).resolve().parent
BOOKS = REPO / 'dev/k3-work/astra-web/books'
PTY = REPO / 'lmx-dev/libraries/check/pty'

os.chdir(REPO)
sys.path.insert(0, str(BOOKS))
import check  # noqa: E402  (reads TOOL from the environment; the target row from the repo root)

check.flags = check.flags + f' -I{PTY}'


def keep_tool_c(source, folder, root):
    """Run the Tool on the same layout as check.run_one and keep its bin/lmx.c in folder/bin."""
    (folder / 'examples').mkdir(parents=True, exist_ok=True)
    (folder / 'bin').mkdir(exist_ok=True)
    (folder / 'examples/probe.lm2').write_text(source, encoding='utf-8')
    (folder / 'recipe.lm2').write_text(check.RECIPE, encoding='utf-8')
    (folder / 'program.lm2').write_text(root, encoding='utf-8')
    done = subprocess.run([str(check.TOOL), str(folder / 'recipe.lm2'), str(folder), str(folder / 'program.lm2'), str(folder / 'bin')],
                          cwd=folder, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=65)
    print('  kept', folder / 'bin' / 'lmx.c', 'Tool rc', done.returncode, flush=True)


args = sys.argv[1:]
keep = None
if args[:1] == ['--keep']:
    keep = Path(args[1])
    args = args[2:]
rows = args or ['cast_direct.lm2', 'cast_place.lm2']

for name in rows:
    source = (HERE / name).read_text(encoding='utf-8')
    direct = check.run_one(source, check.DIRECT, False)
    letter = check.run_one(source, check.LETTER, False)
    print(name, direct, letter, sep='\t', flush=True)
    if keep:
        base = keep / name.replace('.lm2', '')
        keep_tool_c(source, base / 'direct', check.DIRECT)
        keep_tool_c(source, base / 'letter', check.LETTER)
