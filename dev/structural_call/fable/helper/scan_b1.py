import io, os, re
D = r'C:\Nyasha_Planet\LMX\selfbuild\src\l2src'
FILES = ['l2_frontend_alloc.lm2','l2_frontend_context.lm2','l2_frontend_coords.lm2','l2_frontend_core.lm2',
         'l2_frontend_emit.lm2','l2_frontend_graph.lm2','l2_frontend_helpers.lm2','l2_frontend_intern.lm2',
         'l2_frontend_lower.lm2','l2_frontend_resolve.lm2','l2_frontend_types.lm2','l2_frontend_useplan.lm2',
         'l2_frontend_values.lm2','l2_frontend_views.lm2','l2_driver.lm2','lmx_language_words.lm2']
pat = re.compile(r'"fn"|"sub"')
fnp = re.compile(r'^fn: ([A-Za-z_][A-Za-z0-9_]*)')
for f in FILES:
    p = os.path.join(D, f)
    if not os.path.exists(p):
        print('MISSING', f)
        continue
    lines = io.open(p, encoding='utf-8', newline='').read().split('\n')
    cur = '?'
    found = []
    for i, l in enumerate(lines):
        m = fnp.match(l)
        if m:
            cur = m.group(1)
        if pat.search(l):
            found.append((i + 1, cur, l.strip()[:150]))
    if found:
        print('=== %s (%d)' % (f, len(found)))
        for ln, fn, txt in found:
            print('%d [%s] %s' % (ln, fn, txt))
