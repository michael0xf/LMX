# `independent`, step 2 (mac, 26 December 2026; over step 1): the Structure a declaration under `independent:` builds is a root, its parent 0 (LMX_semantics
# :1677); the arena keeps {root, place it is written at} and `written_in` answers the place, so names of the C and of modules are as before; a name asked
# inside it and reached only through the removed link is refused by name (:1680). apply.py KERNELFOLDER, after step1/apply.py
import os, re, sys
folder = sys.argv[1]
files = {}
def get(f):
    if f not in files:
        files[f] = open(os.path.join(folder, f + '.lm2'), encoding='utf-8', newline='').read()
    return files[f]
def sub(f, old, new, count=1):
    s = get(f)
    assert s.count(old) == count, (f, s.count(old), count, old[:120])
    files[f] = s.replace(old, new)

sub('layout', '''            aimed_methods :@
''', '''            aimed_methods :@
            # the roots that `independent:` cut, a chain of three words {root, the node it is written in, next} (kernel/builder.lm2 cut; modifiers written_in)
            cut_roots :@
''')
sub('arena', '''                arena\\aimed_methods := 0
''', '''                arena\\aimed_methods := 0
                arena\\cut_roots := 0
''')
sub('builder', '''                        declared_at := declared_at + 1U
                Memory\\address\\free(steps)
''', '''                        declared_at := declared_at + 1U
                    if: failed = 0
                        failed := Builder\\arena_structure_to_int_cut\\cut(arena at)
                Memory\\address\\free(steps)
''')
sub('builder', '''        arena_root_bytes_count_refusal:''', '''        # the declarations of a node `independent:` are roots: their outer lexical link is cut, and the arena keeps where each is written; a modifier's line among
        # them is no declaration (its own names are cut with what it declares, when that level is settled)
        arena_structure_to_int_cut:
            arena :@KernelArena
            node :@KernelLmx
            return: int
            cut:
                word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) node))
                if: word = 0 || length(word) != 11U || Memory\\left_right_count\\compare(word\\storage "independent" 11U) != 0
                    return: 0
                at :size_t 0U
                while: at < length(node)
                    slot :@@ (cast: (@@) node\\storage) + at
                    at := at + 1U
                    if: slot@ = 0 || Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\structure(arena)
                        continue
                    child :@KernelLmx (cast: (@KernelLmx) slot@)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: child\\parent = node && (label = 0 || Modifiers\\arena_name_to_int\\modifier(arena label) = 0)
                        link :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 3U * sizeof(@) sys.alignof(@)))
                        if: link = 0
                            return: 1
                        link[0] := (cast: (@) child)
                        link[1] := (cast: (@) node)
                        link[2] := arena\\cut_roots
                        arena\\cut_roots := (cast: (@) link)
                        child\\parent := 0
                return: 0
        ---
        arena_root_bytes_count_refusal:''')
sub('modifiers', '''            written_in:
                if: node = 0
                    return: 0
                return: node\\parent
        ---
''', '''            written_in:
                if: node = 0
                    return: 0
                if: node\\parent != 0 || arena\\cut_roots = 0
                    return: node\\parent
                link :@@ (cast: (@@) arena\\cut_roots)
                while: link != 0
                    if: link[0] = (cast: (@) node)
                        return: (cast: (@KernelLmx) link[1])
                    link := (cast: (@@) link[2])
                return: 0
        ---
        arena_node_to_int_apart:
            arena :@KernelArena
            node :@KernelLmx
            return: int
            # 1 where node stands in a root that `independent` cut: a search of a name outward stops there
            apart:
                if: node = 0 || arena\\cut_roots = 0
                    return: 0
                top :@KernelLmx node
                while: top\\parent != 0
                    top := top\\parent
                return: (cast: (int) (Modifiers\\arena_node_to_ref_lmx\\written_in(arena top) != 0))
        ---
''')
sentence = 'the name is not reached from inside `independent`: the link to the outer names is removed (LMX_semantics :1680)'
sub('walk', '''            note:
                if: state\\form = 0
                    state\\form := form
''', '''            note:
                arena :@KernelArena state\\arena
                if: state\\form = 0 && Text\\words\\among(form, Memory\\text\\measure(form), "name") != 0 && Modifiers\\arena_node_to_int_apart\\apart(arena state\\method) != 0
                    return: Walk\\state_rule_to_int\\refuse(state "%s")
                if: state\\form = 0
                    state\\form := form
''' % sentence)
sub('interpreter', '''Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")''',
    '''Interpreter\\state_rule_to_int\\refuse(state Interpreter\\state_to_ref_char\\no_place(state))''', 2)
files['interpreter'] = get('interpreter').replace('''        state_rule_to_int:''', '''        state_to_ref_char:
            state :@InterpreterState
            return: @char
            # why a name is not found: inside a root that `independent` cut, the outer names are unreached by the book's rule
            no_place:
                arena :@KernelArena state\\arena
                if: Modifiers\\arena_node_to_int_apart\\apart(arena state\\running_block) != 0 || Modifiers\\arena_node_to_int_apart\\apart(arena state\\running_method) != 0
                    return: "%s"
                return: "a name that no place of the method has is not interpreted yet"
        ---
        state_rule_to_int:''' % sentence, 1)

# the checks DOWN, «this child is written here» (`x\parent = holder`): a cut root's parent is 0, so they ask written_in, which answers the parent else.
# down.tsv names each: file, headers, line, which of the equal lines
def indent(t):
    return len(t) - len(t.lstrip())
def headers(L, i):
    low, out = indent(L[i]), []
    for k in range(i - 1, -1, -1):
        t = L[k].strip()
        if t and indent(L[k]) < low and not t.startswith('#'):
            low = indent(L[k])
            if re.match(r'\w+:$', t) and t != 'else:':
                out.append(t[:-1])
    return '\\'.join(reversed(out))
def arena_of(L, i):
    group = next(k for k in range(i, -1, -1) if L[k].strip() and indent(L[k]) == 8 and L[k].rstrip().endswith(':'))
    heads = [k for k in range(group + 1, i + 1) if indent(L[k]) == 12 and re.match(r'\w+:$', L[k].strip())]
    method = heads[-1] if heads else group
    inputs = [L[k].strip() for k in range(group + 1, heads[0] if heads else i) if indent(L[k]) == 12]
    own = [L[k].strip() for k in range(method, i + 1) if indent(L[k]) > 12]
    if any(re.match(r'(const: )?arena :@KernelArena', t) for t in inputs + own):
        return 'arena'
    if any(re.match(r'(const: )?state :@', t) for t in inputs + own):
        return 'state\\arena'
    raise SystemExit('no arena at %d: %s (%s)' % (i + 1, L[i].strip(), inputs))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'down.tsv'), encoding='utf-8') as o:
    downs = [line.rstrip('\n').split('\t') for line in o if line.strip()]
for f, under, text, nth in downs:
    L = get(f).split('\n')
    seen = 0
    for i, t in enumerate(L):
        if t.strip() == text and headers(L, i) == under:
            seen += 1
            if seen == int(nth):
                break
    else:
        raise SystemExit('a check of down.tsv is not there: %s %s %s' % (f, under, text))
    a = arena_of(L, i)
    new, n = re.subn(r'(\(\(cast: \(@KernelLmx\) mine\)\)|(?<![\w\\])[A-Za-z_][\w\\]*?)\\parent( !?= )(?!0\b)',
                     lambda m: 'Modifiers\\arena_node_to_ref_lmx\\written_in(%s %s)%s' % (a, m.group(1), m.group(2)), L[i])
    assert n == 1, (f, text)
    L[i] = new
    files[f] = '\n'.join(L)
# «is this the root?» (`x\\parent = 0`): a cut root has parent 0 and is no root, so these ask written_in too (where a method holds an arena). Loops are
# left: their bodies step by parent
roots = 0
skipped = []
for f in ('walk', 'interpreter', 'unit', 'tool', 'builder', 'catalogue'):
    L = get(f).split('\n')
    for i, t in enumerate(L):
        u = t.strip()
        if u.startswith('#') or u.startswith('while:') or not (u.startswith(('if:', 'return:')) or ' := ' in u):
            continue
        if not re.search(r'(?<![\w\\])[A-Za-z_][\w\\]*?\\parent (?:!?=) 0\b', t):
            continue
        try:
            a = arena_of(L, i)
        except (SystemExit, StopIteration):
            skipped.append((f, i + 1))
            continue
        L[i], k = re.subn(r'(?<![\w\\])([A-Za-z_][\w\\]*?)\\parent( !?= 0\b)', lambda m: 'Modifiers\\arena_node_to_ref_lmx\\written_in(%s %s)%s' % (a, m.group(1), m.group(2)), t)
        roots += k
    files[f] = '\n'.join(L)
print('root tests', roots, 'no arena', len(skipped), skipped[:12])
# the path a product takes from the current group to the owner of a place (walk, `based`): where each stands, the written places, not the lexical parents
def climbed(old, new):
    sub('walk', old, new)
w = 'Modifiers\\arena_node_to_ref_lmx\\written_in(state\\arena %s)'
climbed('''                while: common != 0 && common\\parent != 0
''', '''                while: common != 0 && %s != 0
''' % (w % 'common'))
climbed('''                        held := held\\parent
                    if: held = common
                        break
                    common := common\\parent
''', '''                        held := %s
                    if: held = common
                        break
                    common := %s
''' % (w % 'held', w % 'common'))
climbed('''                        inside := inside\\parent
''', '''                        inside := %s
''' % (w % 'inside'))
climbed('''                while: above != 0 && above\\parent != 0
                    level := level + 1U
                    above := above\\parent
                skip@ := level
''', '''                while: above != 0 && %s != 0
                    level := level + 1U
                    above := %s
                skip@ := level
''' % (w % 'above', w % 'above'))
# the number of a node in the one it is written in, along a climb from an owner: the written places
w2 = 'Modifiers\\arena_node_to_ref_lmx\\written_in(%s %s)'
s0 = get('walk').split('\n')
done_positions = 0
for i, t in enumerate(s0):
    m = re.search(r'Records\\arena_list_child_to_size_t\\position\((arena|state\\arena) (child|inner)\\parent \2\)', t)
    if not m:
        continue
    a, v = m.group(1), m.group(2)
    s0[i] = t.replace('%s\\parent %s)' % (v, v), '%s %s)' % (w2 % (a, v), v)).replace('state child\\parent Records', 'state %s Records' % (w2 % (a, v)))
    done_positions += 1
    for k in range(i - 1, i - 8, -1):
        if s0[k].strip() == 'child := child\\parent':
            s0[k] = s0[k].replace('child\\parent', w2 % (a, 'child'))
            break
    if i + 1 < len(s0) and s0[i + 1].strip() == 'step_holder := child\\parent':
        s0[i + 1] = s0[i + 1].replace('child\\parent', w2 % (a, 'child'))
files['walk'] = '\n'.join(s0)
assert done_positions == 4, done_positions
for f, s in files.items():
    open(os.path.join(folder, f + '.lm2'), 'w', encoding='utf-8', newline='').write(s)
print('step 2 over', sorted(files))
