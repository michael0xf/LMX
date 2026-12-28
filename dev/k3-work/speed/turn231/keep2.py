# fifth: the steps of run_one on one road with the folder kept: keep.py CHECK_DIR file entry FOLDER
import sys, importlib.util, shlex, subprocess as sp
from pathlib import Path
spec = importlib.util.spec_from_file_location('check', sys.argv[1] + '/check.py')
check = importlib.util.module_from_spec(spec); spec.loader.exec_module(check)
src = Path(sys.argv[2]).read_text()
root = check.LETTER.replace('Probe\\run', sys.argv[3])
folder = Path(sys.argv[4]); (folder / 'examples').mkdir(parents=True, exist_ok=True); (folder / 'bin').mkdir(exist_ok=True)
(folder / 'examples/probe.lm2').write_text(src); (folder / 'recipe.lm2').write_text(check.RECIPE); (folder / 'program.lm2').write_text(root)
for stage, cmd in [('tool', [check.TOOL, folder/'recipe.lm2', folder, folder/'program.lm2', folder/'bin']), ('cc', [check.CC, *shlex.split(check.flags.replace("-Werror", "")), "-O1", "-g", '-o', 'bin/lmx', 'bin/lmx.c', *shlex.split(check.libs)])]:
    p = sp.run(cmd, cwd=folder, stdout=sp.PIPE, stderr=sp.STDOUT, timeout=900)
    print(stage, p.returncode, flush=True)
