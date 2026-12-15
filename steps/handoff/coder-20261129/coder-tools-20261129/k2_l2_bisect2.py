# coder: bisect a translation error of the kernel module with the fast by-hand translation (k2_l2_check.py), second set:
# the new function lmx_graph_eval_launch_given against its neighbours. Each variant is a function of the whole text.
#   python -I k2_l2_bisect2.py STAGE FRONTEND_EXE SELFBUILD_DIR TMP_DIR VARIANT [VARIANT ...]
import io
import re
import subprocess
import sys

stage, frontend, tree, tmp = sys.argv[1:5]
text = io.open(tree + '/src/l2src/lmx_graph_run.lm2', encoding='utf-8', newline='').read()
START = 'fn: lmx_graph_eval_launch_given ('
STOP = 'end: lmx_graph_eval_launch_given\n'
i, j = text.index(START), text.index(STOP) + len(STOP)
fn = text[i:j]
rest = text[:i] + text[j:]
assert fn.count('    @: data void 0\n') == 1


def put(new_fn, new_rest=None):
    r = rest if new_rest is None else new_rest
    k = r.index('# The record with actuals of a Structure that keeps the reading over itself')
    return r[:k] + new_fn + '\n' + r[k:]


variants = {
    # the body identical to the function it came from (the two removed lines put back)
    'orig_body': put(fn.replace('    status := lmx_graph_launch_formals(g, 0, expression, formals)\n',
                                '    if: count = 0U\n        return: lmx_graph_call_data(g, 0, (cast: (c.Lmx@) structure), 1)\n    status := lmx_graph_launch_formals(g, 0, expression, formals)\n')),
    # the local named data renamed
    'no_data_local': put(fn.replace('@: data void 0', '@: given_data void 0').replace('@ data)', '@ given_data)').replace('(c.Lmx@) data)', '(c.Lmx@) given_data)')),
    # each single-statement if closed with its own dash line
    'dashed': put(fn.replace('        return: 4\n    status :=', '        return: 4\n        ---\n    status :=')
                     .replace('        return: status\n    raw :=', '        return: status\n        ---\n    raw :=')
                     .replace('        return: status\n    return: lmx_graph_call_data', '        return: status\n        ---\n    return: lmx_graph_call_data')),
    # the function dropped altogether
    'dropped': rest,
    # the function without its final end line
    'no_end': put(fn[:-len('end: lmx_graph_eval_launch_given\n')]),
}
for name in sys.argv[5:]:
    changed = variants[name]
    io.open(stage + '/src/l2src/lmx_graph_run.lm2', 'w', encoding='utf-8', newline='').write(changed)
    print('== variant', name, 'lines', changed.count('\n'))
    subprocess.run([sys.executable, '-I', 'C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k2_l2_check.py',
                    stage, frontend, tree, tmp + '/run.lm1'])
