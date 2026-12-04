# Read-only check of code citations in the delivered tensor plan against the current repo (haiku, stage B).
# Prints, for each citation, whether the file exists, its line count, and the first and last cited line.
import os

ROOT = 'C:/Nyasha_Planet/LMX'
L2 = 'selfbuild/src/l2src/'
CITES = [
    (L2 + 'l2_graph_build.lm2', 1171, 1201, 'slice/conditional/depth refusal (plan 1.24)'),
    (L2 + 'lmx_graph.lm2', 3879, 3921, 'emit_tree scalar (plan 1.26)'),
    (L2 + 'l2_graph_tool.lm2', 849, 893, 'emit_tree (plan 1.26)'),
    (L2 + 'lmx_types.lm2', 514, 698, 'TypeRef canonicalisation (plan 1.27)'),
    (L2 + 'lmx_graph_run.lm2', 6066, 6276, 'Array int path (plan 1.27)'),
    (L2 + 'lmx_walk_values.lm2', 22, 49, 'typed read/write (plan 1.28)'),
    (L2 + 'lmx_walk_values.lm2', 3253, 3350, 'scalar admission (plan 1.28)'),
    (L2 + 'lmx_walk_values.lm2', 3429, 3540, 'signed pointer helper (plan 7)'),
    (L2 + 'l2_graph_tool.lm2', 898, 907, 'native lmx_expr_tree (plan 1.29)'),
    (L2 + 'l2_graph_tool.lm2', 3631, 3745, 'dynamic heads to evaluator (plan 1.29)'),
    (L2 + 'p0_parser.lm2', 2283, 2389, 'INDEX delegation (plan 4.1)'),
    (L2 + 'p0_parser.lm2', 2461, 2468, 'close_index caller (plan 4.1)'),
    (L2 + 'p0_parser.lm2', 2789, 2849, 'scanner (plan 4.1)'),
    (L2 + 'p0_parser.lm2', 2943, 2957, 'old .op branch (plan 4.1)'),
    (L2 + 'p0_parser.lm2', 3057, 3109, 'designator without bracket op (plan 4.1)'),
    (L2 + 'p0_parser.lm2', 3385, 4161, 'cursor/stack machine (plan 4.1)'),
    (L2 + 'p0_parser.lm2', 4164, 4173, 'wrapper (plan 4.1)'),
    (L2 + 'p0_parser.lm2', 1968, 1968, 'record_mix_mark nested parser (plan 4.1)'),
    (L2 + 'p0_parser.lm2', 6791, 6820, 'legacy lowering refusals (plan 4.1)'),
    ('selfbuild/tools/build.lm2', 4511, 4534, 'parser exports (plan 4.1)'),
    ('selfbuild/tools/suite.lm2', 1, 27, 'suite rules (plan 3)'),
    ('selfbuild/tools/suite.lm2', 1745, 1846, 'parser-suite (plan 3)'),
    (L2 + 'lmx_graph.lm2', 3907, 3920, 'graph Expression scale +100/*110 (plan 4.2)'),
    (L2 + 'lmx_graph.lm2', 4013, 4025, 'graph Expression (plan 4.2)'),
    (L2 + 'lmx_graph.lm2', 4135, 4139, 'graph Expression prefix 130/140 (plan 4.2)'),
    (L2 + 'l2_graph_build.lm2', 154, 171, 'builder scale +5/*6 (plan 4.2)'),
    (L2 + 'l2_graph_build.lm2', 289, 292, 'builder RHS (plan 4.2)'),
    (L2 + 'l2_graph_build.lm2', 356, 369, 'builder prefix 7 / index 8 (plan 4.2)'),
    (L2 + 'l2_frontend_helpers.lm2', 3022, 3037, 'frontend +9/*10 (plan 4.2)'),
    (L2 + 'l2_frontend_helpers.lm2', 3222, 3244, 'frontend bestp=99 (plan 4.2)'),
    (L2 + 'l2_frontend_lower.lm2', 9616, 9727, 'frontend consumer (plan 4.2)'),
    (L2 + 'lmx_graph_run.lm2', 7297, 7402, 'select_call / call_selected (plan 5)'),
    (L2 + 'lmx_walk_values.lm2', 1729, 1815, 'binary ops list (plan 5)'),
    (L2 + 'l2_graph_tool.lm2', 889, 889, 'infix spelling of power (plan 5)'),
    ('selfbuild/tests/full-suite.tsv', 1, 1, 'manifest (plan 3)'),
]
SYMBOLS = ['lmx_expr_row', 'lm_graph_emit_tree', 'lmx_expr_tree', 'lmx_graph_select_call',
           'lmx_graph_call_selected', 'bestp', 'record_mix_mark', 'close_index', 'lm_p0_parse_group']

for rel, a, b, note in CITES:
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        print('MISSING', rel, '|', note)
        continue
    with open(p, 'rb') as f:
        lines = f.read().decode('utf-8', 'replace').split('\n')
    if b > len(lines):
        print('SHORT', rel, 'has', len(lines), 'lines; cited', a, b, '|', note)
        continue
    first = lines[a - 1].strip()[:110]
    last = lines[b - 1].strip()[:110]
    print(f'OK {rel}:{a}-{b} (of {len(lines)}) | {note}')
    print(f'     first: {first}')
    if b != a:
        print(f'     last : {last}')

print('== symbol locations (first hit per file, selected files)')
for rel in [L2 + 'lmx_graph.lm2', L2 + 'l2_graph_build.lm2', L2 + 'l2_frontend_helpers.lm2', L2 + 'lmx_graph_run.lm2',
            L2 + 'lmx_walk_values.lm2', L2 + 'l2_graph_tool.lm2', L2 + 'p0_parser.lm2', L2 + 'l2_frontend_lower.lm2']:
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        continue
    text = open(p, 'rb').read().decode('utf-8', 'replace').split('\n')
    for sym in SYMBOLS:
        hits = [i + 1 for i, ln in enumerate(text) if sym in ln]
        if hits:
            print(f'  {rel}: {sym} at {hits[:6]}{" ..." if len(hits) > 6 else ""}')

print('== tests/graph expr files and suite registration')
import glob
expr = sorted(glob.glob(ROOT + '/selfbuild/tests/graph/expr_*.lm3'))
print('  expr_*.lm3 count under selfbuild/tests/graph:', len(expr))
suite = ROOT + '/selfbuild/tests/full-suite.tsv'
if os.path.isfile(suite):
    txt = open(suite, 'rb').read().decode('utf-8', 'replace')
    print('  full-suite.tsv mentions "expr_":', txt.count('expr_'))
else:
    print('  full-suite.tsv not found at selfbuild/tests/')
