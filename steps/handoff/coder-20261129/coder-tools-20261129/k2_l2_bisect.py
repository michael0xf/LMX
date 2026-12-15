# coder: bisect a translation error of the kernel module with the fast by-hand translation (k2_l2_check.py): for each
# variant the TREE's kernel is changed by a named substitution, written into a private stage's src/l2src, translated,
# and the result printed. The stage's kernel is left as the LAST variant.
#   python -I k2_l2_bisect.py STAGE FRONTEND_EXE SELFBUILD_DIR TMP_DIR VARIANT [VARIANT ...]
import io
import subprocess
import sys

stage, frontend, tree, tmp = sys.argv[1:5]
text = io.open(tree + '/src/l2src/lmx_graph_run.lm2', encoding='utf-8', newline='').read()
GIVEN = 'lmx_graph_eval_launch_given'
variants = {
    'asis': [],
    'rename': [('lmx_graph_eval_launch_given', 'lmx_graph_eval_launch_kept')],
    'nocomment': [('# The record with actuals of a Structure that keeps the reading over itself (lmx_graph_callee_data: written inside the\n', '# kept reading\n')],
    'dashes': [('(lmx_graph_launch_formals: the forms [] and [data]; two', '(lmx_graph_launch_formals)'),
               ('gives no Structure answers as there. 0, or the answer of the launch.\nfn: ' + GIVEN, 'gives no Structure answers as there. 0, or the answer of the launch.\n\nfn: ' + GIVEN)],
}
for name in sys.argv[5:]:
    changed = text
    for old, new in variants[name]:
        assert changed.count(old) >= 1, (name, old[:60])
        changed = changed.replace(old, new)
    io.open(stage + '/src/l2src/lmx_graph_run.lm2', 'w', encoding='utf-8', newline='').write(changed)
    print('== variant', name)
    subprocess.run([sys.executable, '-I', 'C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k2_l2_check.py',
                    stage, frontend, tree, tmp + '/run.lm1'])
