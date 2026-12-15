# coder: bisect a translation error of the kernel module with the fast by-hand translation, fifth set: where the new
# function stands. The function with its comment block is cut out and put elsewhere.
#   python -I k2_l2_bisect5.py STAGE FRONTEND_EXE SELFBUILD_DIR TMP_DIR VARIANT [VARIANT ...]
import io
import subprocess
import sys

stage, frontend, tree, tmp = sys.argv[1:5]
text = io.open(tree + '/src/l2src/lmx_graph_run.lm2', encoding='utf-8', newline='').read()
CSTART = '# The record with actuals of a Structure that keeps the reading over itself'
FSTOP = 'end: lmx_graph_eval_launch_given\n'
i, j = text.index(CSTART), text.index(FSTOP) + len(FSTOP)
block = text[i:j]
rest = text[:i] + text[j:]
REC = 'fn: lmx_graph_eval_launch_record ('
k = rest.index(REC)
k2 = rest.index('# The record that launches an ordinary Structure by name')
assert k2 < k
variants = {
    'before_record': rest[:k2] + block + '\n' + rest[k2:],
    'at_end': rest + '\n' + block,
    'after_declared_operand': rest.replace('# The value a declaration written as a field of a Structure gives', block + '\n# The value a declaration written as a field of a Structure gives', 1),
}
for name in sys.argv[5:]:
    changed = variants[name]
    io.open(stage + '/src/l2src/lmx_graph_run.lm2', 'w', encoding='utf-8', newline='').write(changed)
    print('== variant', name)
    subprocess.run([sys.executable, '-I', 'C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k2_l2_check.py',
                    stage, frontend, tree, tmp + '/run.lm1'])
