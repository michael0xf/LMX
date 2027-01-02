# callers.py FILE: the reverse call graph of the group Tool in kernel/tool.lm2 (mac-haiku, 2 January 2027).
# Blocks are `name:` lines with nothing after the colon; a reference is a call `name(` or `name\\sub(` to a group item.
import re, sys, collections
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
stack = []          # (indent, name)
method_of = {}      # line -> tuple of block names
for n, l in enumerate(L, 1):
    s = l.strip()
    if s == '' or s.startswith('#'):
        method_of[n] = tuple(x[1] for x in stack)
        continue
    ind = len(l) - len(l.lstrip())
    while stack and stack[-1][0] >= ind:
        stack.pop()
    m = re.match(r'^([A-Za-z_]\w*):\s*$', s)
    if m:
        stack.append((ind, m.group(1)))
    method_of[n] = tuple(x[1] for x in stack)
items = set()
for n, l in enumerate(L, 1):
    if len(method_of[n]) >= 2 and method_of[n][0] != 'immutable':
        pass
# group items: blocks directly under Tool (path = immutable, Tool, X)
for n, path in method_of.items():
    if len(path) >= 3 and path[0] == 'immutable' and path[1] == 'Tool':
        items.add(path[2])
edges = []
for n, l in enumerate(L, 1):
    if l.strip().startswith('#'):
        continue
    caller = method_of[n]
    for m in re.finditer(r'(?<![\w\\.])Tool\\([A-Za-z_]\w*)((?:\\[A-Za-z_]\w*)*)\(', l):
        edges.append((n, caller, ('Tool', m.group(1)) + tuple(x for x in m.group(2).split('\\') if x)))
    for m in re.finditer(r'(?<![\w\\.])([a-z_]\w*)((?:\\[A-Za-z_]\w*)*)\(', l):
        head = m.group(1)
        if head in items and m.group(2):
            edges.append((n, caller, ('Tool', head) + tuple(x for x in m.group(2).split('\\') if x)))
mode = sys.argv[2] if len(sys.argv) > 2 else 'edges'
if mode == 'edges':
    for n, caller, target in edges:
        print('\t'.join([str(n), '\\'.join(caller[2:] if len(caller) > 2 else caller), '\\'.join(target[1:])]))
else:
    targets = sys.argv[3:]
    rev = collections.defaultdict(set)
    for n, caller, target in edges:
        rev['\\'.join(target[1:])].add((n, '\\'.join(caller[2:] if len(caller) > 2 else caller)))
    for t in targets:
        for n, c in sorted(rev.get(t, ())):
            print(f'{t}\tcalled at {n}\tfrom {c}')
