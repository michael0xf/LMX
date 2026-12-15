import io, re
p05 = io.open(r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\register_operator_depth_examples.lm2', encoding='utf-8', newline='').read()
part = io.open(r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\part\register_examples_common.lm2', encoding='utf-8', newline='').read()
run = p05[p05.index('fn: rd_run'):p05.index('end: rd_run')]
strpat = re.compile('"(?:[^"\\\\]|\\\\.)*"')
run2 = strpat.sub('""', run)
lines = run2.split('\n')
known = set(re.findall(r'fn: ([A-Za-z_][A-Za-z0-9_]*)', p05)) | set(re.findall(r'fn: ([A-Za-z_][A-Za-z0-9_]*)', part))
words = {'fn','end','int','size_t','char','unsigned','return','while','if','else','cast','true','false','null','double','in','not'}
first_use = {}
decl_at = {}
for i, l in enumerate(lines):
    dm = re.search(r'(?:^|\s)(?:int|size_t|char|unsigned|char@@?|size_t@|double)(?:@@?)?: ([A-Za-z_][A-Za-z0-9_]*)', l)
    am = re.search(r'@ ([A-Za-z_][A-Za-z0-9_]*)', l)
    if dm:
        decl_at.setdefault(dm.group(1), i)
    if am:
        decl_at.setdefault(am.group(1), i)
for i, l in enumerate(lines):
    for m in re.finditer(r'(?<![A-Za-z0-9_@".])([a-z][A-Za-z0-9_]{1,})(?![A-Za-z0-9_])', l):
        n = m.group(1)
        if n in known or n in words or n.startswith('c_'):
            continue
        first_use.setdefault(n, i)
for n, fu in sorted(first_use.items(), key=lambda kv: kv[1]):
    da = decl_at.get(n)
    if da is not None and da > fu:
        print('USE-BEFORE-DECL', n, 'use', fu, 'decl', da)
# names never declared at all
for n, fu in sorted(first_use.items(), key=lambda kv: kv[1]):
    if n not in decl_at:
        print('NEVER-DECL', n, 'first use', fu)
