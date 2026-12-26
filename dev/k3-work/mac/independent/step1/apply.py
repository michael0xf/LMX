# `independent`, step 1 (mac, 26 December 2026; fable_pc and opus: the way (a) in two steps): the climbs by `\parent` that ask for the ROOT or for the MODULE a
# declaration is written in ask one helper, `Modifiers ... written_in`, which answers the parent today: no behaviour changes. Step 2 cuts the parent of an
# independent root and the helper answers its written place. apply.py KERNELFOLDER. anchors.tsv names each loop by what it is, not by a line number: the file,
# the headers it stands under, its `while:` line and which of the equal lines under those headers it is, the climbing name, ROOT or MODULE. The loops left as
# they are climb for something else: a search of a name outward (the parent is what is meant), a walk to a block or to find a cycle, and calls.lm2 `root`, which
# runs in the product and has no arena (step 2 looks at it). The first 49 are of ../../../mac-finder/independent-climbs.tsv, five more came with kernel 221, the last (the root of the graph a run owns) was not in the list
import csv, os, re, sys
folder = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
def read(folder, f):
    return open(os.path.join(folder, f + '.lm2'), encoding='utf-8').read().split('\n')
def indent(t):
    return len(t) - len(t.lstrip())
def path(L, i):
    low, out = indent(L[i]), []
    for k in range(i - 1, -1, -1):
        t = L[k].strip()
        if t and indent(L[k]) < low and not t.startswith('#'):
            low = indent(L[k])
            if re.match(r'\w+:$', t) and t != 'else:':
                out.append(t[:-1])
    return '\\'.join(reversed(out))
def loops(folder):
    "every while of the kernel that climbs by a parent: (file, path, the while line, ordinal) -> line index"
    out = {}
    for name in sorted(os.listdir(folder)):
        if not name.endswith('.lm2'):
            continue
        f = name[:-4]
        L = read(folder, f)
        seen = {}
        for i, t in enumerate(L):
            if not t.strip().startswith('while:'):
                continue
            j = i + 1
            while j < len(L) and (not L[j].strip() or indent(L[j]) > indent(L[i])):
                j += 1
            key = (f, path(L, i), t.strip())
            seen[key] = seen.get(key, 0) + 1
            if any(re.search(r'\\parent\b', x) for x in L[i:j] if not x.lstrip().startswith('#')):
                out[key + (seen[key],)] = i
    return out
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
found = loops(folder)
with open(os.path.join(here, 'anchors.tsv'), encoding='utf-8') as o:
    anchors = [line.rstrip('\n').split('\t') for line in o]
missing = [a for a in anchors if (a[0], a[1], a[2], int(a[3])) not in found]
if missing:
    raise SystemExit('a loop of anchors.tsv is not there: %s' % missing[:3])
for f, under, head_line, nth, v, kind in anchors:
    L = lines(f)
    i = found[(f, under, head_line, int(nth))]
    j = i + 1
    while j < len(L) and (not L[j].strip() or indent(L[j]) > indent(L[i])):
        j += 1
    a = arena_of(L, i)
    before = L[i:j]
    for k in range(i, j):
        if not L[k].lstrip().startswith('#'):
            L[k] = helped(L[k], v, a)
    assert L[i:j] != before, (f, under, head_line, v)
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
