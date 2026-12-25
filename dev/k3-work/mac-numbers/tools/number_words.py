# mac-numbers, 25 December: the kernel names the number libraries by their path in the one package `number:`; run once over copies of main's walk, interpreter_numbers and unit
D = 'dev/k3-work/mac-numbers/number/kernel-3/kernel/'
def load(n): return open(D + n, encoding='utf-8').read()
def save(n, s): open(D + n, 'w', encoding='utf-8').write(s)
def one(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a))
    return s.replace(a, b)
NAMES = (('Decimal', 'decimal'), ('BigInt', 'bigint'), ('Power', 'power'), ('Real', 'real'))

w = load('walk.lm2')
a = w.index('                slot_here :@@ Walk\\arena_named_to_ref_ref\\found(arena top Names\\arena_bytes_count\\intern(arena module_word Memory\\text\\measure(module_word)))\n                if: slot_here != 0\n', w.index('        state_text_text_text_to_ref_lmx:\n'))
b = w.index('                return: 0\n        ---\n        state_shadow_to_int:\n', a)
block = w[a:b]
inner = block[block.index('                        members :@@ (cast: (@@) module\\storage)\n'):]
inner = '\n'.join(l[8:] if l.startswith('        ') else l for l in inner.split('\n'))
new = '''                # the words of the path of the module, parted by `\\`: the first is a group of the root, each next one a member of the last
                module :@KernelLmx 0
                start :@char module_word
                more :int 1
                while: more != 0
                    size :size_t 0U
                    while: start[size] != '\\0' && start[size] != '\\\\'
                        size := size + 1U
                    piece :@KernelLmx Names\\arena_bytes_count\\intern(arena start size)
                    next :@KernelLmx 0
                    if: module = 0
                        slot_here :@@ Walk\\arena_named_to_ref_ref\\found(arena top piece)
                        if: slot_here != 0
                            if: Printer\\arena_place\\field(arena slot_here) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena slot_here) = piece
                                next := (cast: (@KernelLmx) slot_here@)
                            ---
                        ---
                    else:
                        above :@@ (cast: (@@) module\\storage)
                        at :size_t 0U
                        while: at < length(module) && next = 0
                            if: Printer\\arena_place\\field(arena above + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena above + at) = piece
                                next := (cast: (@KernelLmx) (above + at)@)
                            at := at + 1U
                        ---
                    if: next = 0
                        return: 0
                    module := next
                    if: start[size] = '\\0'
                        more := 0
                    else:
                        start := start + size + 1U
'''
w = w[:a] + new + inner + w[b:]
w = one(w, '# the method named method_word of the group named group_word in the module named module_word at the root of the tree', '# the method named method_word of the group named group_word in the module at the path module_word from the root of the tree')
for old, name in NAMES:
    w = w.replace('text_text_text_to_ref_lmx\\library(state "%s"' % old, 'text_text_text_to_ref_lmx\\library(state "number\\\\%s"' % name)
    w = w.replace('(packages: numbers): %s"' % old, '(packages: number): number.%s"' % name)
save('walk.lm2', w)

n = load('interpreter_numbers.lm2')
for old, name in NAMES:
    n = n.replace('(packages: numbers): %s"' % old, '(packages: number): number.%s"' % name)
    n = n.replace('"%s"' % old, '"number\\\\%s"' % name)
n = n.replace("if: module@ = 'P'", "if: (module + 7)@ = 'p'").replace("if: module@ = 'B'", "if: (module + 7)@ = 'b'")
# the row of a method of a nested module carries the names of the modules under the root joined by `_`
n = one(n, 'c.snprintf(@path[0] 128U "%s\\\\%s\\\\%s" module group method)', 'c.snprintf(@path[0] 128U "%s_%s\\\\%s" module group method)')
save('interpreter_numbers.lm2', n)

u = load('unit.lm2')
u = one(u, '''                        decimal_module :@@ Walk\\arena_named_to_ref_ref\\found(arena root Names\\arena_bytes_count\\intern(arena "Decimal" 7U))
                        if: decimal_module != 0 && Printer\\arena_place\\field(arena decimal_module) = Printer\\field\\frame
                            if: UnitDeclarations\\arena_holder_out_to_int\\lines(arena (cast: (@KernelLmx) decimal_module@) declarations) != 0
                                outcome := 2
''', '''                        number_module :@@ Walk\\arena_named_to_ref_ref\\found(arena root Names\\arena_bytes_count\\intern(arena "number" 6U))
                        if: number_module != 0 && Printer\\arena_place\\field(arena number_module) = Printer\\field\\frame
                            package :@KernelLmx (cast: (@KernelLmx) number_module@)
                            members :@@ (cast: (@@) package\\storage)
                            decimal_word :@KernelLmx Names\\arena_bytes_count\\intern(arena "decimal" 7U)
                            at :size_t 0U
                            while: at < length(package)
                                if: Printer\\arena_place\\field(arena members + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena members + at) = decimal_word
                                    if: UnitDeclarations\\arena_holder_out_to_int\\lines(arena (cast: (@KernelLmx) (members + at)@) declarations) != 0
                                        outcome := 2
                                at := at + 1U
''')
u = u.replace('the module `Decimal`', 'the module `number\\decimal`')
save('unit.lm2', u)
