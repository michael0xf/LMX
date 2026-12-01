# coder: bisect a translation error of the kernel module with the fast by-hand translation, fourth set: the short
# lmx_graph_eval_launch_record that precedes the new function.
#   python -I k2_l2_bisect4.py STAGE FRONTEND_EXE SELFBUILD_DIR TMP_DIR VARIANT [VARIANT ...]
import io
import subprocess
import sys

stage, frontend, tree, tmp = sys.argv[1:5]
text = io.open(tree + '/src/l2src/lmx_graph_run.lm2', encoding='utf-8', newline='').read()
REC = '''fn: lmx_graph_eval_launch_record (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression; @: structure) int
    c.LmxWalkValue: value
    if: c.lmx_graph_count(expression) = 0U
        return: lmx_graph_call_data(g, 0, (cast: (c.Lmx@) structure), 1)
    c.lmx_walk_value_clear(@ value)
    return: lmx_graph_eval_structural(g, scope, (cast: (c.Lmx@) structure), (cast: (c.Lmx@) expression), 0, @ value)
end: lmx_graph_eval_launch_record
'''
assert text.count(REC) == 1
variants = {
    # the single-statement if of the record closed with its own dash line
    'rec_dashed': text.replace(REC, REC.replace('        return: lmx_graph_call_data(g, 0, (cast: (c.Lmx@) structure), 1)\n',
                                                '        return: lmx_graph_call_data(g, 0, (cast: (c.Lmx@) structure), 1)\n        ---\n')),
    # the record as if ... else
    'rec_else': text.replace(REC, '''fn: lmx_graph_eval_launch_record (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression; @: structure) int
    c.LmxWalkValue: value
    if: c.lmx_graph_count(expression) = 0U
        return: lmx_graph_call_data(g, 0, (cast: (c.Lmx@) structure), 1)
    else:
        c.lmx_walk_value_clear(@ value)
        return: lmx_graph_eval_structural(g, scope, (cast: (c.Lmx@) structure), (cast: (c.Lmx@) expression), 0, @ value)
        ---
    ---
end: lmx_graph_eval_launch_record
'''),
}
for name in sys.argv[5:]:
    changed = variants[name]
    io.open(stage + '/src/l2src/lmx_graph_run.lm2', 'w', encoding='utf-8', newline='').write(changed)
    print('== variant', name)
    subprocess.run([sys.executable, '-I', 'C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k2_l2_check.py',
                    stage, frontend, tree, tmp + '/run.lm1'])
