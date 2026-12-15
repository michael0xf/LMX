import io, os
base = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05-m15'
BS = chr(92)
for d in sorted(os.listdir(base)):
    srcdir = os.path.join(base, d, 'new', 'docs', 'spec', 'examples', 'operator_depth', 'doc_examples', 'src')
    if not os.path.isdir(srcdir):
        continue
    for n in sorted(os.listdir(srcdir)):
        print(d, repr(n))
for d in sorted(os.listdir(base)):
    rm = os.path.join(base, d, 'new', 'docs', 'spec', 'examples', 'operator_depth', 'README.md')
    rr = os.path.join(base, d, 'old', 'docs', 'spec', 'examples', 'operator_depth', 'README.md')
    if os.path.exists(rm) and os.path.exists(rr):
        a = io.open(rm, 'rb').read().replace(b'\r\n', b'\n')
        b = io.open(rr, 'rb').read().replace(b'\r\n', b'\n')
        if a != b:
            i = 0
            while i < min(len(a), len(b)) and a[i] == b[i]:
                i += 1
            print('README diff', d, repr(a[max(0, i - 40):i + 60]))
