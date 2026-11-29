# coder: translate one machine module of a stage by hand with a given frontend, as the tool's build does
# (bld_machine_module_parts: --graph --library --machine NAME... --header l2src/STEM.h.lm1 STEM.lm2 convert primitive
# out), cwd = STAGE/src; the export names are read from the tree's tools/build.lm2 (graph_run_names). Prints the
# frontend's error lines. Nothing in the stage is written: the L1 goes to OUT.
#   python -I k2_l2_check.py STAGE FRONTEND_EXE SELFBUILD_DIR OUT_LM1
import io
import os
import re
import subprocess
import sys

stage, frontend, tree, out = sys.argv[1:5]
build = io.open(tree + '/tools/build.lm2', encoding='utf-8').read()
names = re.findall(r'graph_run_names\[(\d+)\] := "([^"]+)"', build)
names = [name for number, name in sorted(names, key=lambda item: int(item[0]))]
launch = io.open(os.path.dirname(frontend) + '/launch.txt', encoding='utf-8').read().splitlines()[0].split()
args = [frontend] + launch + ['--library']
for name in names:
    args += ['--machine', name]
args += ['--header', 'l2src/lmx_graph_run.h.lm1', 'l2src/lmx_graph_run.lm2', 'l2src/convert.lm2',
         'l2src/primitive.lm2', out]
log = io.open(out + '.log', 'w', encoding='utf-8', newline='\n')
done = subprocess.run(args, cwd=stage + '/src', stdout=log, stderr=subprocess.STDOUT)
log.close()
print('frontend exit', done.returncode, '| names', len(names), '| launch', ' '.join(launch))
for line in io.open(out + '.log', encoding='utf-8', errors='replace').read().splitlines():
    if 'l2trans' in line:
        print('  ' + line[:300])
