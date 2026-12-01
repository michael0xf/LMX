import io, os
base = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05-m20'
FOCUS = {'negative_scalar', 'note_unicode', 'id_backslash', 'source_trailing_slash'}
# map case index -> name by replaying matrix CASES order from the txt? Not stored.
# instead: diff every cNNN, print index + first differing file + first byte diff
for d in sorted(os.listdir(base)):
    if not d.startswith('c'):
        continue
    for side in ('old', 'new'):
        pass
    od = os.path.join(base, d, 'old')
    nd = os.path.join(base, d, 'new')
    if not (os.path.isdir(od) and os.path.isdir(nd)):
        continue
    diffs = []
    for root, dirs, files in os.walk(nd):
        for f in files:
            p2 = os.path.join(root, f)
            rel = os.path.relpath(p2, nd)
            p1 = os.path.join(od, rel)
            if not os.path.exists(p1):
                diffs.append((rel, 'ONLY-IN-NEW', b'', b''))
                continue
            a = io.open(p1, 'rb').read()
            b = io.open(p2, 'rb').read()
            if a != b:
                i = 0
                while i < min(len(a), len(b)) and a[i] == b[i]:
                    i += 1
                diffs.append((rel, 'DIFF@%d' % i, a[i:i+40], b[i:i+40]))
    for root, dirs, files in os.walk(od):
        for f in files:
            p1 = os.path.join(root, f)
            rel = os.path.relpath(p1, od)
            if not os.path.exists(os.path.join(nd, rel)):
                diffs.append((rel, 'ONLY-IN-OLD', b'', b''))
    if diffs:
        print('==', d, '(%d files)' % len(diffs))
        for rel, kind, a, b in diffs[:4]:
            print('  ', rel, kind)
            print('    old:', repr(a))
            print('    new:', repr(b))
