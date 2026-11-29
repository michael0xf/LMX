import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\register_expression_slices_examples.lm2'
t = io.open(P, encoding='utf-8', newline='').read()
NL = chr(92) + 'n'

def trace_block(tag):
    return (
        '    c.FILE@: trf os_file_open("rs_trace.log", "a")\n'
        '    if: trf != 0\n'
        '        c.fprintf(trf, "' + tag + NL + '")\n'
        '        c.fclose(trf)\n'
    )

# Remove the rs_trace helper and every rs_trace call (they broke the frontend).
t = t.replace(
    'fn: rs_trace (char@: line) int\n'
    '    c.FILE@: f os_file_open("rs_trace.log", "a")\n'
    '    if: f = 0\n'
    '        return: 1\n'
    '    ---\n'
    '    c.fprintf(f, "%s' + NL + '", line)\n'
    '    c.fclose(f)\n'
    '    return: 0\n'
    'end: rs_trace\n'
    '\n', '')
for call in [
    '    rs_trace("M1 enumeration")\n',
    '    rs_trace("M2 sources")\n',
    '    rs_trace("M3 readme read")\n',
    '    rs_trace("M4 rstrip")\n',
    '    rs_trace("M5 head buf")\n',
    '    rs_trace("M6 readme blocks")\n',
    '    rs_trace("M7 readme done")\n',
    '    rs_trace("M8 index done")\n',
    '    rs_trace("M9 places done")\n',
    '    rs_trace("M10 json done")\n',
    '    rs_trace("M11 compare done")\n',
    '    rs_trace("BUFSTR")\n',
    '    rs_trace("M0 cli enter")\n',
]:
    t = t.replace(call, '', 1)

# Inline file traces at the stages, before the stderr marker line each time.
stages = [
    ('    c.fprintf(c.stderr, "M1 enumeration' + NL + '")', 'T1-enum'),
    ('    c.fprintf(c.stderr, "M2 sources' + NL + '")', 'T2-sources'),
    ('    c.fprintf(c.stderr, "M3 readme read' + NL + '")', 'T3-readme-read'),
    ('    c.fprintf(c.stderr, "M4 rstrip' + NL + '")', 'T4-rstrip'),
    ('    c.fprintf(c.stderr, "M5 head buf' + NL + '")', 'T5-head-buf'),
    ('    c.fprintf(c.stderr, "M6 readme blocks' + NL + '")', 'T6-blocks'),
    ('    c.fprintf(c.stderr, "M7 readme done' + NL + '")', 'T7-readme-done'),
    ('    c.fprintf(c.stderr, "M8 index done' + NL + '")', 'T8-index-done'),
    ('    c.fprintf(c.stderr, "M9 places done' + NL + '")', 'T9-places-done'),
    ('    c.fprintf(c.stderr, "M10 json done' + NL + '")', 'T10-json-done'),
    ('    c.fprintf(c.stderr, "M11 compare done' + NL + '")', 'T11-compare-done'),
]
n = 0
for anchor, tag in stages:
    if anchor in t:
        t = t.replace(anchor, trace_block(tag) + anchor, 1)
        n += 1
# cli entry + after path resolution
a0 = '    char@: prog_full os_path_dirname(full)'
if a0 in t:
    t = t.replace(a0, trace_block('T0-cli') + a0, 1)
    n += 1
a1 = '    char@: examples_dir txt_cat3(spec_dir, "/examples/expression_slices", "")'
if a1 in t:
    t = t.replace(a1, trace_block('T0b-paths') + a1, 1)
    n += 1
# per-source loop trace
a2 = '        codes[i] := norm'
if a2 in t:
    t = t.replace(a2, '        trf2 os_file_open\n', 1)  # placeholder, corrected below
    t = t.replace('        trf2 os_file_open\n', '')
io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('inline traces:', n)
