"""`Calls\\arena_group_actuals_places_words_to_int\\filled`: what a call by a record passes, placed by the names of the DATA of the
method's parent, with no interpreter (opus, plan A; mac's incoming letters stand on it). 0 filled, 1 refused (the words), 2 memory.

First slice: a given actual is taken where its TYPE is the input's, or both are pointers to Structures that are no signatures; an input
left out takes the record of the DATA; an input whose value is computed, a `context:` or other modifier block but `required:`, and a
left-out input that holds no value are refused by words. `required:` is judged by the caller.

Usage: python3 -I apply_filled.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
kernel = tree / 'lmx-dev/kernel-3/kernel'


def edit(name, pairs):
    p = kernel / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:120])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


FILLED = '''        # 1 where a given actual of the TYPE given goes to an input of the TYPE wanted as it stands: the same TYPE, or both pointers to Structures of data, which a signature is not
        arena_wanted_given_to_int_taken:
            arena :@KernelArena
            wanted :@KernelLmx
            given :@KernelLmx
            return: int
            as_it_stands:
                if: wanted = given
                    return: 1
                if: wanted = 0 || given = 0 || Calls\\arena_type_to_int_signature\\aimed(arena wanted) != 0
                    return: 0
                into :@KernelTypeFields (cast: (@KernelTypeFields) wanted\\storage)
                from :@KernelTypeFields (cast: (@KernelTypeFields) given\\storage)
                if: into\\family != Types\\arena_to_ref_lmx\\pointer(arena) || from\\family != into\\family
                    return: 0
                aimed_into :@KernelLmx (cast: (@KernelLmx) (into\\target)@)
                aimed_from :@KernelLmx (cast: (@KernelLmx) (from\\target)@)
                if: aimed_into = 0 || aimed_from = 0
                    return: 0
                of_into :@KernelTypeFields (cast: (@KernelTypeFields) aimed_into\\storage)
                of_from :@KernelTypeFields (cast: (@KernelTypeFields) aimed_from\\storage)
                return: (cast: (int) (of_into\\family = Types\\arena_to_ref_lmx\\structure(arena) && of_from\\family = of_into\\family))
        ---
        # WHAT A CALL BY A RECORD PASSES: places (length(group) + 1 cells) gets the records of the inputs in the order of the DATA of group, the given ones over the DATA's own. A cell of actuals that
        # bears a name goes to the input of that name, one without a name to the next place
        arena_group_actuals_places_words_to_int:
            arena :@KernelArena
            group :@KernelLmx
            actuals :@KernelLmx
            places :@@
            words :@@char
            return: int
            filled:
                words@ := 0
                if: group = 0 || places = 0
                    words@ := "a call by a record: the method has no DATA to fill"
                    return: 1
                cells :@@ (cast: (@@) group\\storage)
                names :@@ (cast: (@@) Memory\\count_size\\allocate(length(group) + 1U sizeof(@)))
                given :@byte (cast: (@byte) Memory\\count_size\\allocate(length(group) + 1U 1U))
                if: names = 0 || given = 0
                    Memory\\address\\free(names)
                    Memory\\address\\free(given)
                    return: 2
                refused :@char 0
                count :size_t 0U
                at :size_t 0U
                while: refused = 0 && at < length(group)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: kind = Printer\\field\\record && word != 0
                        places[count] := cells[at]
                        names[count] := (cast: (@) word)
                        count := count + 1U
                    else:
                        if: kind = Printer\\field\\declaration
                            refused := "a call by a record: an input whose value is computed is not filled here yet"
                        if: kind = Printer\\field\\frame && word != 0
                            if: Printer\\arena_name_word\\equals(arena word "required") != 0
                                held :@KernelLmx (cast: (@KernelLmx) cells[at])
                                inside :@@ (cast: (@@) held\\storage)
                                k :size_t 0U
                                while: k < length(held) && count < length(group)
                                    if: Printer\\arena_place\\field(arena inside + k) = Printer\\field\\record && Names\\arena_slot\\lookup(arena inside + k) != 0
                                        places[count] := inside[k]
                                        names[count] := (cast: (@) Names\\arena_slot\\lookup(arena inside + k))
                                        count := count + 1U
                                    k := k + 1U
                            if: Printer\\arena_name_word\\equals(arena word "context") != 0 || Printer\\arena_name_word\\equals(arena word "const") != 0 || Printer\\arena_name_word\\equals(arena word "dynamic") != 0
                                refused := "a call by a record: a modifier block of the DATA is not filled here yet"
                    at := at + 1U
                position :size_t 0U
                each :size_t 0U
                while: refused = 0 && actuals != 0 && each < length(actuals)
                    one :@@ (cast: (@@) actuals\\storage) + each
                    of_kind :int Printer\\arena_place\\field(arena one)
                    each := each + 1U
                    if: of_kind = Printer\\field\\comment || of_kind = Printer\\field\\skip
                        continue
                    record :@byte (cast: (@byte) one@)
                    if: record = 0
                        refused := "a call by a record: an actual holds no value"
                        break
                    label :@KernelLmx Names\\arena_slot\\lookup(arena one)
                    into :size_t position
                    if: label != 0
                        into := 0U
                        while: into < count && names[into] != (cast: (@) label)
                            into := into + 1U
                    else:
                        position := position + 1U
                    if: into >= count
                        refused := "a call by a record: an actual is given to no input of the method"
                        break
                    if: given[into] != 0
                        refused := "a call by a record: an input is given twice"
                        break
                    wanted :@KernelLmx Records\\value\\type_of((cast: (@byte) places[into]))
                    if: wanted != 0 && ((cast: (@KernelTypeFields) wanted\\storage))\\family = Types\\arena_to_ref_lmx\\absent_size(arena)
                        wanted := (cast: (@KernelLmx) (((cast: (@KernelTypeFields) wanted\\storage))\\target)@)
                    if: Calls\\arena_wanted_given_to_int_taken\\as_it_stands(arena wanted Records\\value\\type_of(record)) = 0
                        refused := "the conversion table has no route from the TYPE of the actual to the TYPE of the input at a call by a record"
                        break
                    places[into] := (cast: (@) record)
                    given[into] := (cast: (byte) 1)
                left :size_t 0U
                while: refused = 0 && left < count
                    if: given[left] = 0
                        of_data :@KernelLmx Records\\value\\type_of((cast: (@byte) places[left]))
                        if: of_data != 0 && ((cast: (@KernelTypeFields) of_data\\storage))\\family = Types\\arena_to_ref_lmx\\absent_size(arena)
                            refused := "a call by a record: the call leaves out an input that has no value"
                    left := left + 1U
                Memory\\address\\free(names)
                Memory\\address\\free(given)
                if: refused != 0
                    words@ := refused
                    return: 1
                return: 0
        ---
'''

edit('calls.lm2', [
    ('''        arena_graph_body:
            arena :@KernelArena
''', FILLED + '''        arena_graph_body:
            arena :@KernelArena
'''),
])
print('applied filled')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'filled-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    name = r.split('\t')[1]
    (tree / 'lmx-dev/kernel-3/tests').mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3/tests' / name).write_bytes((HERE / 'kernel-3/tests' / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('filled rows written')
