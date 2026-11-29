import io, re
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\register_operator_depth_examples.lm2'
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')
BS = chr(92)
run_start = next(i for i, l in enumerate(lines) if l.startswith('fn: rd_run '))
run_end = next(i for i, l in enumerate(lines) if l == 'end: rd_run')
part = io.open(r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\part\register_examples_common.lm2', encoding='utf-8', newline='').read()
known = set(re.findall(r'fn: ([A-Za-z_][A-Za-z0-9_]*)', part))
known |= set(re.findall(r'fn: ([A-Za-z_][A-Za-z0-9_]*)', chr(10).join(lines)))
words = {'fn', 'end', 'int', 'size_t', 'char', 'unsigned', 'return', 'while', 'if', 'else', 'cast',
         'true', 'false', 'null', 'double', 'continue', 'in', 'not', 'and', 'or'}
strpat = re.compile(BS + BS + BS + '"|"' + '[^' + BS + BS + ']*' + '"')
stack = {}
for i in range(run_start + 1, run_end):
    l = lines[i]
    if not l.strip():
        continue
    indent = len(l) - len(l.lstrip())
    for d in list(stack):
        if d >= indent and d != 0:
            del stack[d]
    s = l.strip()
    dm = re.match(r'(int|size_t|char|unsigned|char@+|size_t@|double)(@@?)?: ([A-Za-z_][A-Za-z0-9_]*)', s)
    if dm:
        stack.setdefault(indent, set()).add(dm.group(3))
    clean = strpat.sub('""', s)
    for m in re.finditer(r'(?<![A-Za-z0-9_@])([a-z][A-Za-z0-9_]{1,})(?![A-Za-z0-9_])', clean):
        n = m.group(1)
        if n in known or n in words:
            continue
        visible = set()
        for d, names in stack.items():
            if d <= indent:
                visible |= names
        if n not in visible:
            print('line', i + 1, 'indent', indent, 'UNRESOLVED:', n)
PYEOF
