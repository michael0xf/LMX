import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\register_expression_slices_examples.lm2'
t = io.open(P, encoding='utf-8', newline='').read()

# A file-based trace helper appended before rs_cli.
helper = (
    'fn: rs_trace (char@: line) int\n'
    '    c.FILE@: f os_file_open("rs_trace.log", "a")\n'
    '    if: f = 0\n'
    '        return: 1\n'
    '    ---\n'
    '    c.fprintf(f, "%s\\n", line)\n'
    '    c.fclose(f)\n'
    '    return: 0\n'
    'end: rs_trace\n'
    '\n'
    'fn: rs_cli'
)
t = t.replace('fn: rs_cli', helper, 1)

# Insert file traces at the stage markers.
pairs = [
    ('    c.fprintf(c.stderr, "M1 enumeration\\n")', 'rs_trace("M1 enumeration")'),
    ('    c.fprintf(c.stderr, "M2 sources\\n")', 'rs_trace("M2 sources")'),
    ('    c.fprintf(c.stderr, "M3 readme read\\n")', 'rs_trace("M3 readme read")'),
    ('    c.fprintf(c.stderr, "M4 rstrip\\n")', 'rs_trace("M4 rstrip")'),
    ('    c.fprintf(c.stderr, "M5 head buf\\n")', 'rs_trace("M5 head buf")'),
    ('    c.fprintf(c.stderr, "M6 readme blocks\\n")', 'rs_trace("M6 readme blocks")'),
    ('    c.fprintf(c.stderr, "M7 readme done\\n")', 'rs_trace("M7 readme done")'),
    ('    c.fprintf(c.stderr, "M8 index done\\n")', 'rs_trace("M8 index done")'),
    ('    c.fprintf(c.stderr, "M9 places done\\n")', 'rs_trace("M9 places done")'),
    ('    c.fprintf(c.stderr, "M10 json done\\n")', 'rs_trace("M10 json done")'),
    ('    c.fprintf(c.stderr, "M11 compare done\\n")', 'rs_trace("M11 compare done")'),
    ('    c.fprintf(c.stderr, "BUFSTR textlen=%zu buflen=%zu\\n", c.strlen(text), len[0])',
     'rs_trace("BUFSTR")'),
]
n = 0
for a, b in pairs:
    if a in t:
        t = t.replace(a, b, 1)
        n += 1
# rs_cli entry trace
t = t.replace(
    '    char@: prog_full os_path_dirname(full)',
    '    rs_trace("M0 cli enter")\n    char@: prog_full os_path_dirname(full)', 1)
io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('file traces:', n + 1)
