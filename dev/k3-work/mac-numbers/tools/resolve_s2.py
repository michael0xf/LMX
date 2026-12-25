# mac-numbers: resolve the merge of real slice 2 over the kernel with the package number: (build/mac-numbers/s2m/out/walk.lm2, interpreter_numbers.lm2)
import re
O = 'build/mac-numbers/s2m/out/'
pat = re.compile(r'^<<<<<<< [^\n]*\n(.*?)^=======\n(.*?)^>>>>>>> [^\n]*\n', re.S | re.M)
def resolve(name, pick):
    s = open(O + name, encoding='utf-8').read()
    n = [0]
    def one(m):
        n[0] += 1
        return pick(n[0], m.group(1), m.group(2))
    s = pat.sub(one, s)
    return s, n[0]

NAMES = (('Decimal', 'decimal'), ('BigInt', 'bigint'), ('Power', 'power'), ('Real', 'real'))
def words(s):
    for old, new in NAMES:
        s = s.replace('(packages: numbers): %s"' % old, '(packages: number): number.%s"' % new)
        s = re.sub(r'(?<![\w.])"%s"' % old, '"number\\\\\\\\%s"' % new, s)
    for v in ('library_name', 'sign_library', 'module'):
        for old, new in NAMES:
            s = s.replace("if: %s@ = '%s'" % (v, old[0]), "if: (%s + 7)@ = '%s'" % (v, new[0]))
    return s

walk, k = resolve('walk.lm2', lambda i, ours, theirs: ours)
assert k == 9
open(O + 'walk.lm2', 'w', encoding='utf-8').write(words(walk))

def numbers(i, ours, theirs):
    if i == 1:
        return theirs.replace('return: "number\\\\bigint"\n', 'return: "number\\\\bigint"\n') + '                if: Types\\arena_type_to_int\\real_cell(arena type) != 0\n                    return: "number\\\\real"\n'
    if i == 2:
        return theirs.replace("                    if: (module + 7)@ = 'b'\n", "                    if: (module + 7)@ = 'r'\n                        return: InterpreterNumbers\\state_rule_to_int\\refuse(state \"the library of this method is not among the components of the build (packages: number): number.real\")\n                    if: (module + 7)@ = 'b'\n")
    if i in (3, 4, 6):
        return ours
    if i == 5:
        return theirs
    if i == 7:
        return ours.split('                    flow :int ')[0] + theirs
    if i == 8:
        return ours.replace('"Power"', '"number\\\\power"')
    if i == 9:
        return ours
    raise SystemExit('a conflict not foreseen %d' % i)
num, k = resolve('interpreter_numbers.lm2', numbers)
assert k == 9, k
open(O + 'interpreter_numbers.lm2', 'w', encoding='utf-8').write(words(num))
print('resolved')
