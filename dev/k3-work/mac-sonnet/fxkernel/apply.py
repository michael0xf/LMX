# apply.py KERNELFOLDER: the two places of the walk that the module kernel/fxkernel.lm2 needs
import pathlib, sys
K = pathlib.Path(sys.argv[1]) / 'kernel'
def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n != count:
        sys.exit('%s: %d places, %d expected: %r' % (name, n, count, old[:80]))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')
# a program sees the bridge bare, as the library on the system's side does
lay('walk.lm2', 'among(word "layout sys tls prototype include import end os external") != 0 || Modifiers',
    'among(word "layout sys tls prototype include import end os external FxKernel") != 0 || Modifiers')
# a compiled product that calls a name of the bridge carries the module
lay('walk.lm2', '''                if: at = 11U
                    return: "number\\\\power\\\\case"
                return: 0
''', '''                if: at = 11U
                    return: "number\\\\power\\\\case"
                if: at = 12U
                    return: "FxKernel"
                if: at = 13U
                    return: "FxKernelBody"
                return: 0
''')
# the comparer of tests/pair.lm2 knows one more counted case: an address that the Builder resolved from `@(path)` is another after the text is read again, and the two
# cells are one where the Structures they point to stand at the same names up to their roots (the face of FxKernel holds such addresses)
T = pathlib.Path(sys.argv[1]) / 'tests' / 'pair.lm2'
def lay_test(old, new, count=1):
    s = T.read_text(encoding='utf-8')
    n = s.count(old)
    if n != count:
        sys.exit('pair.lm2: %d places, %d expected: %r' % (n, count, old[:80]))
    T.write_text(s.replace(old, new), encoding='utf-8', newline='\n')
lay_test('allocate(4U sizeof(int))', 'allocate(5U sizeof(int))', 2)
lay_test('while: rule < 4U\n', 'while: rule < 5U\n', 2)
lay_test("""                    if: Pair\\arena_type_left_right\\records(arena type x_value y_value) = 0
                        Pair\\arena_left_right_at_part\\difference(arena x y i 0)
""", """                    if: Pair\\arena_type_left_right\\records(arena type x_value y_value) = 0
                        if: Pair\\arena_type_value_value_to_int\\targets(arena type x_value y_value) != 0
                            rules[4] := rules[4] + 1
                            i := i + 1U
                            continue
                        Pair\\arena_left_right_at_part\\difference(arena x y i 0)
""")
lay_test("""    ---
    arena_left_right:
        arena :@KernelArena
        @KernelLmx: left right
""", """    ---
    arena_type_value_value_to_int:
        arena :@KernelArena
        type :@KernelLmx
        value :@byte
        other_value :@byte
        return: int
        # the rule of the comparer for an address that the Builder resolved: two addresses are one where both point to Structures of the graph that stand at the same
        # names up to their roots
        targets:
            if: type = 0
                return: 0
            fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
            if: fields\\family != Types\\arena_to_ref_lmx\\pointer(arena)
                return: 0
            left :@KernelLmx (cast: (@KernelLmx) (cast: (@@) value)@)
            right :@KernelLmx (cast: (@KernelLmx) (cast: (@@) other_value)@)
            if: left = 0 || right = 0
                return: 0
            while: left != 0 && right != 0
                if: Arena\\arena_address\\owns_value(arena (cast: (@byte) left)) = 0 || Arena\\arena_address\\owns_value(arena (cast: (@byte) right)) = 0
                    return: 0
                if: Pair\\arena_slot\\structure(arena (cast: (@byte) left)) = 0 || Pair\\arena_slot\\structure(arena (cast: (@byte) right)) = 0
                    return: 0
                mine :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) left))
                theirs :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) right))
                if: (mine = 0 && theirs != 0) || (mine != 0 && theirs = 0)
                    return: 0
                if: mine != 0 && Pair\\arena_left_right\\names(arena mine theirs) = 0
                    return: 0
                left := left\\parent
                right := right\\parent
            return: (cast: (int) (left = 0 && right = 0))
    ---
    arena_left_right:
        arena :@KernelArena
        @KernelLmx: left right
""")
lay_test('rules[2] = 0 && rules[3] = 0\n', 'rules[2] = 0 && rules[3] = 0 && rules[4] = 0\n')
lay_test('            Pair\\line_count_words\\one(line rules[3] " of the Reader: the least long long")\n',
         '            Pair\\line_count_words\\one(line rules[3] " of the Reader: the least long long")\n            Pair\\line_count_words\\one(line rules[4] " address(es) of a Structure at the same path")\n')
lay_test('            if: number = 22\n                return: "the_least_long_long"\n',
         '            if: number = 22\n                return: "the_least_long_long"\n            if: number = 23\n                return: "addresses_to_the_same_path"\n')
print('fxkernel laid')
