# `independent`, step 1 (mac, 26 December 2026; fable_pc and opus: the way (a) in two steps): the climbs by `\parent` that ask for the ROOT or for the MODULE a
# declaration is written in ask one helper, `Modifiers ... written_in`, which answers the parent today: no behaviour changes. Step 2 cuts the parent of an
# independent root and the helper answers its written place. apply.py KERNELFOLDER. The list of the loops: ../../../mac-finder/independent-climbs.tsv
import csv, os, re, sys
folder = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
# loops of the list that are left as they are: a search of a name outward (the parent is what is meant), a walk that is not a climb to a root or a module,
# and calls.lm2 `root`, which runs in the product and has no arena (step 2 looks at it)
LEFT = {('calls', 31), ('walk', 640), ('walk', 21622), ('walk', 18103), ('interpreter', 8272), ('unit', 319), ('graph_tool', 1552), ('l1_graph', 603)}
rows = []
for r in csv.reader(open(os.path.join(here, 'climbs.tsv'), encoding='utf-8'), delimiter='\t'):
    if len(r) >= 5 and r[4].split('?')[0].strip() in ('ROOT', 'MODULE'):
        f = os.path.basename(r[0])
        rows.append((f[:-4] if f.endswith('.lm2') else f, int(r[1]), r[3]))
files = {}
def lines(f):
    if f not in files:
        files[f] = open(os.path.join(folder, f + '.lm2'), encoding='utf-8', newline='').read().split('\n')
    return files[f]
def arena_of(L, i):
    # the arena as the method that holds line i names it: a local or an input of the method or of its group, else the arena of the state
    indent = lambda k: len(L[k]) - len(L[k].lstrip())
    group = next(k for k in range(i, -1, -1) if L[k].strip() and indent(k) == 8 and L[k].rstrip().endswith(':'))
    heads = [k for k in range(group + 1, i + 1) if indent(k) == 12 and re.match(r'\w+:$', L[k].strip())]
    method = heads[-1] if heads else group
    inputs = [L[k].strip() for k in range(group + 1, heads[0] if heads else i) if indent(k) == 12]
    own = [L[k].strip() for k in range(method, i + 1) if indent(k) > 12]
    if any(re.match(r'(const: )?arena :@KernelArena', t) for t in inputs + own):
        return 'arena'
    if any(re.match(r'(const: )?state :@', t) for t in inputs + own):
        return 'state\\arena'
    raise SystemExit('no arena at %d: %s (%s)' % (i + 1, L[i].strip(), inputs))
def helped(text, v, a):
    call = 'Modifiers\\arena_node_to_ref_lmx\\written_in(%s %s)'
    two = re.compile(r'(?<![\w\\])%s\\parent\\parent(?!\w)' % re.escape(v))
    one = re.compile(r'(?<![\w\\])%s\\parent(?!\w)' % re.escape(v))
    text = two.sub(lambda m: call % (a, call % (a, v)), text)
    return one.sub(lambda m: call % (a, v), text)
done = 0
for f, n, v in sorted(rows):
    if (f, n) in LEFT:
        continue
    L = lines(f)
    i = n - 1
    assert L[i].strip().startswith('while:'), (f, n, L[i].strip())
    ind = len(L[i]) - len(L[i].lstrip())
    j = i + 1
    while j < len(L) and (not L[j].strip() or len(L[j]) - len(L[j].lstrip()) > ind):
        j += 1
    a = arena_of(L, i)
    before = L[i:j]
    for k in range(i, j):
        if not L[k].lstrip().startswith('#'):
            L[k] = helped(L[k], v, a)
    assert L[i:j] != before, (f, n, v)
    done += 1
# module_level looks one and two levels up before and inside its loop
L = lines('walk')
for k, t in enumerate(L):
    if t.strip() == 'module_level:':
        a = 'arena'
        for m in range(k + 1, k + 6):
            L[m] = L[m].replace('node\\parent', 'Modifiers\\arena_node_to_ref_lmx\\written_in(arena node)')
        break
else:
    raise SystemExit('module_level is not there')
L = lines('modifiers')
at = next(k for k, t in enumerate(L) if t == '        arena_node_to_int:')
L[at:at] = '''        arena_node_to_ref_lmx:
            arena :@KernelArena
            node :@KernelLmx
            return: @KernelLmx
            # THE STRUCTURE node IS WRITTEN IN: its parent; asked by the climbs to the root of the graph and to the module of a declaration (their names, the C names),
            # not by a search of a name outward, which is the parent itself. A root cut by `independent` (parent 0) will answer here the place it is written at
            written_in:
                if: node = 0
                    return: 0
                return: node\\parent
        ---'''.split('\n')
for f, L in files.items():
    open(os.path.join(folder, f + '.lm2'), 'w', encoding='utf-8', newline='').write('\n'.join(L))
print('loops', done, 'files', sorted(files))
