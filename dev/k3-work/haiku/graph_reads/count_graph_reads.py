# count_graph_reads.py KERNEL_DIR PRODUCTS_DIR — haiku, 24 December 2026, for speed (order 0 of COMPILED-CODE-AND-THE-GRAPH-20261224.md).
# Over the C of the finished acceptance (PRODUCTS_DIR/<case>/product/lmx.c): how many PROGRAM methods take the graph (`KernelLmx * lm0_graph`
# as their first input), and their reads of a graph place by «up k, down d».
# Program part: a function whose group is not a kernel group; a kernel group is the CamelCase name of a file of KERNEL_DIR (walk.lm2 -> Walk).
# A read: a maximal chain of nested owner-index reads `l_Records_owner_index_..._<hash>(...)`; d = the number of read calls in the chain
# (casts and dereferences between them are skipped); k = the number of `parent` climbs in the base of the chain. The base lm0_graph is the
# root of the graph (k = 0). Any other base is a local value and is listed apart. Methods are counted once by their C name.
import glob, os, re, sys, collections
KERNEL_DIR, PRODUCTS_DIR = sys.argv[1], sys.argv[2]
def camel(stem):
    return ''.join(p[:1].upper() + p[1:] for p in stem.split('_') if p)
kernel_groups = {camel(os.path.basename(f)[:-4]) for f in glob.glob(os.path.join(KERNEL_DIR, '*.lm2'))}
GROUP = re.compile(r'\bl_(?:lm_program__)?([A-Z][A-Za-z0-9]*)_')
NAME = re.compile(r'(l_[A-Za-z0-9_]+)\(')
GRAPH = re.compile(r'\(\s*KernelLmx\s*\*\s*lm0_graph\s*[,)]')
READ = re.compile(r'l_Records_owner_index_[A-Za-z0-9_]*?_[0-9a-f]{16}\(')
READ_BEFORE = re.compile(r'l_Records_owner_index_[A-Za-z0-9_]*?_[0-9a-f]{16}\([ \t\n*(]*$')
CAST = re.compile(r'\(\s*(?:KernelLmx|KernelArena|LowerText|unsigned char|unsigned|int|size_t|char|void|long|longlong|uint64_t|double|float)\s*\**\s*\)')
SKIP = ' \t\n*('
methods = {}   # C name -> (group, [(k, d, base)])
def reads_of(raw):
    body = CAST.sub('', raw)
    out = []
    for m in READ.finditer(body):
        if READ_BEFORE.search(body[max(0, m.start() - 300):m.start()]):
            continue                       # an inner read: counted with its outer chain
        depth, p = 0, m.start()
        while True:
            q = p
            while q < len(body) and body[q] in SKIP:
                q += 1
            r = READ.match(body, q)
            if not r:
                break
            depth += 1
            p = r.end()
        q = p
        while q < len(body) and body[q] in SKIP:
            q += 1
        level, e = 0, q
        while e < len(body):
            c = body[e]
            if c == '(':
                level += 1
            elif c == ')':
                if level == 0:
                    break
                level -= 1
            elif c == ',' and level == 0:
                break
            e += 1
        base = ' '.join(body[q:e].split())
        k = base.count('parent')
        kind = 'root' if base == 'lm0_graph' else ('climb' if k else 'local')
        out.append((k, depth, kind, base if kind == 'local' else ''))
    return out
def handle(sig, body):
    g = GROUP.search(sig)
    if not g or g.group(1) in kernel_groups or not GRAPH.search(sig):
        return
    n = NAME.search(sig)
    if not n or n.group(1) in methods:
        return
    methods[n.group(1)] = (g.group(1), reads_of(body))
def scan(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        lines = f.read().split('\n')
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        if line.startswith('static ') and 'l_' in line:
            j, sig_lines, term = i, [line], None
            while True:
                if ';' in lines[j] or '{' in lines[j]:
                    term = '{' if ('{' in lines[j] and (';' not in lines[j] or lines[j].index('{') < lines[j].index(';'))) else ';'
                    break
                j += 1
                if j >= n or j - i > 60:
                    break
                sig_lines.append(lines[j])
            if term == '{':
                k = j + 1
                while k < n and lines[k] != '}':
                    k += 1
                handle(' '.join(sig_lines), '\n'.join(lines[j + 1:k]))
                i = k + 1
                continue
            i = j + 1
            continue
        i += 1
cases = sorted(d for d in os.listdir(PRODUCTS_DIR) if os.path.isfile(os.path.join(PRODUCTS_DIR, d, 'product', 'lmx.c')))
for c in cases:
    scan(os.path.join(PRODUCTS_DIR, c, 'product', 'lmx.c'))
print('cases with C: %d; kernel groups: %d' % (len(cases), len(kernel_groups)))
print('program methods taking lm0_graph (distinct by C name): %d' % len(methods))
print('of them with at least one read: %d' % sum(1 for g, r in methods.values() if r))
print('of them with at least one read from the root: %d' % sum(1 for g, r in methods.values() if any(x[2] == 'root' for x in r)))
table, other, groups = collections.Counter(), collections.Counter(), collections.Counter()
for name, (g, reads) in methods.items():
    groups[g] += 1
    for k, d, kind, base in reads:
        if kind == 'root':
            table[(k, d)] += 1
        else:
            other[(kind, k, base)] += 1
print('reads from the root (lm0_graph), by up k and down d (k, d, reads):')
for (k, d), c in sorted(table.items()):
    print('%d\t%d\t%d' % (k, d, c))
print('total reads from the root: %d' % sum(table.values()))
print('reads from another base (local values; climbs marked):')
for (kind, k, base), c in other.most_common():
    print('%s\tk=%d\t%d\t%s' % (kind, k, c, base[:110]))
print('methods by group:')
for g, c in groups.most_common():
    print('%s\t%d' % (g, c))
