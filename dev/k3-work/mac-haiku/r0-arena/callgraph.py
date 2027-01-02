# callgraph.py FILE: the methods of the group Tool in kernel/tool.lm2 as a call graph (mac-haiku, 2 January 2027).
# A definition is a line `name:` (the indentation gives the nesting). A reference is `Tool\a\b(` inside a definition.
import re, sys, collections
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
defs = []   # (line, indent, path)
stack = []
for n, l in enumerate(L, 1):
    m = re.match(r'^(\s*)([A-Za-z_]\w*)\s*:', l)
    if m and not l.lstrip().startswith('#'):
        ind = len(m.group(1))
        while stack and stack[-1][1] >= ind:
            stack.pop()
        stack.append((n, ind, m.group(2)))
        defs.append((n, ind, tuple(s[2] for s in stack)))
def owner(n):
    best = None
    for dn, ind, path in defs:
        if dn > n: break
        best = (dn, path)
    return best
# the innermost definition that contains line n: walk defs whose range contains n
ranges = []
for i, (dn, ind, path) in enumerate(defs):
    end = len(L)
    for dn2, ind2, path2 in defs[i + 1:]:
        if ind2 <= ind:
            end = dn2 - 1
            break
    ranges.append((dn, end, path))
def innermost(n):
    best = None
    for s, e, path in ranges:
        if s <= n <= e and (best is None or len(path) > len(best)):
            best = path
    return best
tool_paths = {p for _, _, p in defs if p[0] == 'Tool' or (len(p) >= 2 and p[0] == 'Tool')}
edges = collections.defaultdict(set)
refs = []
for n, l in enumerate(L, 1):
    if l.lstrip().startswith('#'):
        continue
    for m in re.finditer(r'Tool((?:\\[A-Za-z_]\w*)+)\(', l):
        target = tuple(['Tool'] + m.group(1)[1:].split('\\'))
        src = innermost(n)
        refs.append((n, src, target))
        if src:
            edges[src].add(target)
if len(sys.argv) > 2 and sys.argv[2] == 'refs':
    for n, src, target in refs:
        print(n, '\\'.join(src or ()), '->', '\\'.join(target), sep='\t')
else:
    print('methods', len(defs), 'refs', len(refs), file=sys.stderr)
