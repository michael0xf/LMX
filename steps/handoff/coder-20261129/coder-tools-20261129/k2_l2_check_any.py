# coder: translate one machine module of a stage by hand with a given frontend, as the tool's build does
# (bld_machine_module: --graph --library --machine NAME... --header l2src/STEM.h.lm1 STEM.lm2 convert primitive out),
# cwd = STAGE/src. The module's source is COPIED from the tree into the stage first (the stage must be private: the
# check rewrites the stage's generated header of the module). The export names are read from the tree's tools/build.lm2
# when a table name is given (graph_run_names), or listed after the module. Prints the frontend's error lines.
#   python -I k2_l2_check_any.py STAGE FRONTEND_EXE SELFBUILD_DIR MODULE TABLE
#   python -I k2_l2_check_any.py STAGE FRONTEND_EXE SELFBUILD_DIR MODULE NAME [NAME ...]
import io
import os
import re
import shutil
import subprocess
import sys

stage, frontend, tree, module = sys.argv[1:5]
rest = sys.argv[5:]
if len(rest) == 1 and rest[0].endswith('_names'):
    build = io.open(tree + '/tools/build.lm2', encoding='utf-8').read()
    found = re.findall(re.escape(rest[0]) + r'\[(\d+)\] := "([^"]+)"', build)
    names = [name for number, name in sorted(found, key=lambda item: int(item[0]))]
    count = re.findall(re.escape('"' + module + '", ' + rest[0]) + r', (\d+), 1\) != 0', build)
    assert count and int(count[0]) == len(names), (count, len(names))
else:
    names = rest
assert names, 'no export names'
shutil.copyfile(tree + '/src/l2src/' + module + '.lm2', stage + '/src/l2src/' + module + '.lm2')
out = stage + '/check-' + module + '.lm1'
launch = io.open(os.path.dirname(frontend) + '/launch.txt', encoding='utf-8').read().splitlines()[0].split()
args = [frontend] + launch + ['--library']
for name in names:
    args += ['--machine', name]
args += ['--header', 'l2src/%s.h.lm1' % module, 'l2src/%s.lm2' % module, 'l2src/convert.lm2', 'l2src/primitive.lm2', out]
log = io.open(out + '.log', 'w', encoding='utf-8', newline='\n')
done = subprocess.run(args, cwd=stage + '/src', stdout=log, stderr=subprocess.STDOUT)
log.close()
print('%s: frontend exit %d | names %d | launch %s' % (module, done.returncode, len(names), ' '.join(launch)))
for line in io.open(out + '.log', encoding='utf-8', errors='replace').read().splitlines():
    if 'l2trans' in line:
        print('  ' + line[:400])
