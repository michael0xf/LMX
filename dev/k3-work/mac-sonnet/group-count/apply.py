# apply.py KERNELFOLDER, over ../lists-groups (in 209): `(a b c) := f()` with another number of values is refused by the translator's words, before anything is stored
# (the compiled program: root_group_count). Rows of interpreter_check for it, and for a group by a path, which works already.
import sys, os

kernel = sys.argv[1]
words = 'the two sides of a group assignment have different numbers of places (html #group-assign: count is checked before the first store)'


def lay(path, old, new):
    text = open(path, encoding='utf-8').read()
    assert text.count(old) == 1, (path, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='\n').write(text.replace(old, new))


lay(os.path.join(kernel, 'interpreter.lm2'), '''                if: length(lefts) != length(rights) || length(lefts) = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
                right_cells''', '''                if: length(lefts) != length(rights)
                    return: Interpreter\\state_rule_to_int\\refuse(state "''' + words + '''")
                if: length(lefts) = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
                right_cells''')


def row(source, expected, said):
    escaped = source.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
    last = '"' + said + '"' if said else '0'
    return '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("%s" %d %s)' % (escaped, expected, last)


pair = 'P:\n    two:\n        return: @\n        of:\n            return: (3 4)\n'
rows = ['        # a group on the left of what a call gives, and of a group, by paths; another number of values is refused (LMX_semantics, group assignment)',
        row(pair + 'S:\n    b :int 0\nmain:\n    return: int\n    run:\n        p :int 0\n        (p S\\b) := P\\two\\of()\n        return: p * 10 + S\\b\n', 34, ''),
        row('S:\n    a :int 1\n    b :int 2\nmain:\n    return: int\n    run:\n        (S\\a S\\b) := (S\\b S\\a)\n        return: S\\a * 10 + S\\b\n', 21, ''),
        row(pair + 'main:\n    return: int\n    run:\n        a :int 1\n        b :int 2\n        c :int 3\n        (a b c) := P\\two\\of()\n        return: a\n', 0, words)]
path = os.path.join(kernel, '..', 'tests', 'interpreter_check.lm2')
text = open(path, encoding='utf-8').read().split('\n')
last = max(i for i, line in enumerate(text) if 'InterpreterCheck\\text_expected_rule_to_int\\program(' in line)
text[last + 1:last + 1] = rows
open(path, 'w', encoding='utf-8', newline='\n').write('\n'.join(text))
print('group-count laid')
