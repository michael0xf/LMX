import io, re
p05 = io.open(r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\register_operator_depth_examples.lm2', encoding='utf-8', newline='').read()
part = io.open(r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\part\register_examples_common.lm2', encoding='utf-8', newline='').read()
run = p05[p05.index('fn: rd_run'):p05.index('end: rd_run')]
strpat = re.compile('"(?:[^"\\\\]|\\\\.)*"')
run2 = strpat.sub('""', run)
decl = set()
for l in run2.split('\n'):
    for m in re.finditer(r'(?:^|\s)(?:int|size_t|char|unsigned|char@@?|size_t@|double)(?:@@?)?: ([A-Za-z_][A-Za-z0-9_]*)', l):
        decl.add(m.group(1))
    for m in re.finditer(r'@ ([A-Za-z_][A-Za-z0-9_]*)', l):
        decl.add(m.group(1))
known = set(re.findall(r'fn: ([A-Za-z_][A-Za-z0-9_]*)', p05)) | set(re.findall(r'fn: ([A-Za-z_][A-Za-z0-9_]*)', part))
words = {'fn','end','int','size_t','char','unsigned','return','while','if','else','cast','true','false','null','double','in','not'}
sus = {}
for i, l in enumerate(run2.split('\n')):
    for m in re.finditer(r'(?<![A-Za-z0-9_@".])([A-Za-z_][A-Za-z0-9_]{1,})(?![A-Za-z0-9_])', l):
        n = m.group(1)
        if n in decl or n in known or n in words or n.startswith('c_'):
            continue
        sus.setdefault(n, []).append(i)
for n, idxs in sorted(sus.items(), key=lambda kv: kv[1]):
    print(idxs[0], n, idxs[:4])
