import io, os, re
D = r'C:\Nyasha_Planet\LMX\selfbuild\src\l2src'
SITES = [
    ('l2_frontend_emit.lm2', 5079), ('l2_frontend_core.lm2', 12513), ('l2_frontend_emit.lm2', 801),
    ('l2_frontend_emit.lm2', 6540), ('l2_frontend_emit.lm2', 16134),
    ('l2_frontend_emit.lm2', 1736), ('l2_frontend_emit.lm2', 1795), ('l2_frontend_emit.lm2', 1843),
    ('l2_frontend_lower.lm2', 10037),
    ('l2_frontend_core.lm2', 1574), ('l2_frontend_core.lm2', 4874), ('l2_frontend_core.lm2', 4879),
    ('l2_frontend_core.lm2', 4900), ('l2_frontend_core.lm2', 1987),
    ('l2_frontend_helpers.lm2', 1960),
    ('l2_frontend_core.lm2', 3571), ('l2_frontend_emit.lm2', 5431), ('l2_frontend_emit.lm2', 5543),
    ('l2_frontend_emit.lm2', 5765),
]
fnp = re.compile(r'^fn: ([A-Za-z_][A-Za-z0-9_]*)')
cache = {}
for f, ln in SITES:
    if f not in cache:
        cache[f] = io.open(os.path.join(D, f), encoding='utf-8', newline='').read().split('\n')
    lines = cache[f]
    fn = '?'
    for i in range(ln - 1, -1, -1):
        m = fnp.match(lines[i])
        if m:
            fn = m.group(1)
            break
    print('=== %s:%d [%s]' % (f, ln, fn))
    for j in range(max(0, ln - 9), min(len(lines), ln + 1)):
        print('%d\t%s' % (j + 1, lines[j]))
    print()
