from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys

repo = Path.cwd()
root = repo / 'build2/opus-lw'
job = repo / 'build2/sol-scope-audit-6mQIUJ7R'
stopped = 's5-compiled-arguments-v2-20261204-040748'
accepted = 's5-compiled-result-20261204-033028'
probe = job / sys.argv[1]
probe.mkdir()
failed = root / f'stage-{stopped}'
shutil.copytree(failed / 'src', probe / 'src')
shutil.copytree(failed / 'headers', probe / 'headers')
working = {
    'lmx_graph_run': 'helper',
    'l2_graph_emit': 'sonnet',
    'lmx_call': 'sonnet',
}
for stem, layer in working.items():
    src = f'src/l2src/{stem}.lm2'
    shutil.copyfile(repo / f'dev/pointer_forms/{layer}/s5' / src, probe / src)

if probe.name.startswith('compiled-args-dry-effect'):
    draft = job / 'compiled-arguments-effect-draft'
    shutil.copyfile(draft / 'lmx_graph_run.lm2', probe / 'src/l2src/lmx_graph_run.lm2')
    header = probe / 'src/l2src/lmx_arena.h.lm1'
    schema = (draft / 'build.lm2').read_text(encoding='utf-8').split(r'struct: LmxGraphCarriedCall\n', 1)[1].split('struct: LmxGraphActuals', 1)[0]
    struct = 'struct: LmxGraphCarriedCall\n' + schema.replace(r'\n', '\n')
    header.write_text(header.read_text().replace('struct: LmxGraphActuals', struct + 'struct: LmxGraphActuals', 1), encoding='utf-8', newline='\n')

for stem in (sys.argv[2:] or working):
    stage_label = stopped if stem == 'lmx_graph_run' else accepted
    old = root / f'stage-{stage_label}'
    records = (old / f'opus-{stage_label}-rt01/record.txt').read_text(encoding='utf-8')
    command, = [line[2:] for line in records.splitlines() if line.startswith('$ ') and re.search(r'/'+stem+r'\.lm2\s', line) and '/l2trans.exe ' in line]
    args = shlex.split(command.replace((old / 'src').as_posix(), (probe / 'src').as_posix()))
    result = subprocess.run(args, cwd=(probe / 'src').as_posix(), capture_output=True, encoding='utf-8', errors='replace', timeout=140)
    output = result.stdout + result.stderr
    (probe / (stem + '.log')).write_text(output, encoding='utf-8')
    print(stem, result.returncode, output, flush=True)
    if result.returncode:
        sys.exit(result.returncode)



