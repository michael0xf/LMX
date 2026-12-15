# coder: bisect a translation error of the kernel module with the fast by-hand translation, third set: the comment
# block before lmx_graph_eval_launch_given, line by line. Each variant writes the TREE's kernel with a change.
#   python -I k2_l2_bisect3.py STAGE FRONTEND_EXE SELFBUILD_DIR TMP_DIR VARIANT [VARIANT ...]
import io
import subprocess
import sys

stage, frontend, tree, tmp = sys.argv[1:5]
text = io.open(tree + '/src/l2src/lmx_graph_run.lm2', encoding='utf-8', newline='').read()
START = '# The record with actuals of a Structure that keeps the reading over itself'
i = text.index(START)
j = text.index('fn: lmx_graph_eval_launch_given (')
comment = text[i:j]
lines = [line for line in comment.split('\n') if line != '']
assert len(lines) == 5, lines
head, tail = text[:i], text[j:]


def with_comment(new):
    return head + new + '\n' + tail


variants = {'no_comment': with_comment('')}
for number in range(5):
    variants['drop_line_%d' % (number + 1)] = with_comment('\n'.join(line for k, line in enumerate(lines) if k != number))
for name in sys.argv[5:]:
    changed = variants[name]
    io.open(stage + '/src/l2src/lmx_graph_run.lm2', 'w', encoding='utf-8', newline='').write(changed)
    print('== variant', name)
    subprocess.run([sys.executable, '-I', 'C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k2_l2_check.py',
                    stage, frontend, tree, tmp + '/run.lm1'])
