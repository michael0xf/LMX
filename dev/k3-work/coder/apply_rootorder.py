"""The places of the root in the order of need (over apply_ownwords.py and apply_rootneed.py).

A statement of the root that needs a place declared below it (its value reads it, or a method it calls takes it as a
hidden formal) is written after that place; two first values that need each other are refused by the words «the declared
value of a place needs that place before it has a value», by the translator and by the interpreter alike.

Usage: python3 -I apply_rootorder.py TREE   (over the join that holds apply_rootneed.py)
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
KERNEL = tree / 'lmx-dev/kernel-3/kernel'


def edit(name, pairs):
    p = KERNEL / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:120])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


GROUP = '''        # THE PLACES OF THE ROOT IN THE ORDER OF NEED: a statement of the root that needs a place declared below it (its value reads it, or a method it calls takes it) is written after that place
        state_root_order_to_int:
            state :@WalkState
            body :@KernelLmx
            at :size_t
            written :@byte
            chain :@byte
            indent :size_t
            text :@LowerText
            return: int
            first:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) body\\storage)
                kind :int Printer\\arena_place\\field(arena cells + at)
                head :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                # only a declaration or a statement runs where it stands: a method, a group and a directive wait for their call
                if: kind != Printer\\field\\declaration && (kind != Printer\\field\\frame || head = 0 || Walk\\arena_name_to_int\\heads_statement(arena head) = 0)
                    return: 0
                held :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                if: held = 0 || Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                chain[at] := 1
                index :size_t 0U
                while: index < (cast: (size_t) -1)
                    index := Walk\\state_root_place_to_size_t\\next(state index)
                    if: index = (cast: (size_t) -1)
                        break
                    kept_name :@KernelLmx state\\want_name
                    kept_cell :@@ state\\want_cell
                    kept_on :int state\\want_on
                    kept_at :size_t state\\want_at
                    state\\want_name := 0
                    state\\want_on := 1
                    state\\want_at := index
                    total :size_t 0U
                    Walk\\state_container_cell_size_to_int\\before(state body 0 @total)
                    place :@KernelLmx state\\want_name
                    state\\want_name := kept_name
                    state\\want_cell := kept_cell
                    state\\want_on := kept_on
                    state\\want_at := kept_at
                    index := index + 1U
                    if: place = 0
                        break
                    later :size_t 0U
                    while: later < length(body) && ((Printer\\arena_place\\field(arena cells + later) != Printer\\field\\declaration && Printer\\arena_place\\field(arena cells + later) != Printer\\field\\record) || Names\\arena_slot\\lookup(arena cells + later) != place)
                        later := later + 1U
                    if: later >= length(body) || written[later] != 0
                        continue
                    if: Walk\\state_owner_to_int\\needed(state body held place) = 0
                        continue
                    if: chain[later] != 0
                        state\\wanted := place
                        return: Walk\\state_rule_to_int\\refuse(state "the declared value of a place needs that place before it has a value")
                    came :int Walk\\state_root_order_to_int\\first(state body later written chain indent text)
                    if: came != 0
                        return: came
                    state\\list := body
                    state\\index := later
                    came := Walk\\state_slot_indent_text_to_int_piece\\statement(state cells + later indent text)
                    if: came != 0
                        return: came
                    written[later] := 1
                chain[at] := 0
                return: 0
        ---
'''

edit('walk.lm2', [
    # the kernel's cells stand only in the program's own root: a graph lent to sys.translate has its cells from 0
    ('''                    if: state\\code_root != 0 && Walk\\state_node_root_to_int\\kernel_cell(state state\\code_root) = 0
                        from := state\\arena\\kernel_end
''', '''                    if: state\\code_root != 0 && state\\code_root\\parent = 0 && Walk\\state_node_root_to_int\\kernel_cell(state state\\code_root) = 0
                        from := state\\arena\\kernel_end
'''),
    ('''                blank_kept :size_t state\\ctx_blank_count
                while: at < length(body)
                    state\\list := body
                    state\\index := at
''', '''                blank_kept :size_t state\\ctx_blank_count
                # which statements of the root are written already, and which wait for a place of theirs
                written_marks :@byte 0
                chain_marks :@byte 0
                if: root_code != 0
                    written_marks := (cast: (@byte) Memory\\count_size\\allocate(length(body) + 1U sizeof(byte)))
                    chain_marks := (cast: (@byte) Memory\\count_size\\allocate(length(body) + 1U sizeof(byte)))
                    if: written_marks = 0 || chain_marks = 0
                        return: 2
                while: at < length(body)
                    state\\list := body
                    state\\index := at
                    if: written_marks != 0 && written_marks[at] != 0
                        at := at + 1U
                        continue
'''),
    ('''                    outcome :int Walk\\state_slot_indent_text_to_int_piece\\statement(state inner + at indent text)
                    state\\ret_word := 0
''', '''                    if: written_marks != 0
                        due :int Walk\\state_root_order_to_int\\first(state body at written_marks chain_marks indent text)
                        if: due != 0
                            return: due
                        state\\list := body
                        state\\index := at
                        written_marks[at] := 1
                    outcome :int Walk\\state_slot_indent_text_to_int_piece\\statement(state inner + at indent text)
                    state\\ret_word := 0
'''),
    ('''        state_table_size_to_int:
            state :@WalkState
''', GROUP + '''        state_table_size_to_int:
            state :@WalkState
'''),
])

# the interpreter: the same words where two first values need each other
edit('layout.lm2', [
    ('''        InterpreterState:
            # 1 where the first method of the run is that of a letter
            lettered :int
''', '''        InterpreterState:
            # 1 where the first method of the run is that of a letter
            lettered :int
            # the declarations whose first values are being computed, and 1 once two of them need each other
            declaring :@InitialPlace
            cycled :int
'''),
])
edit('interpreter.lm2', [
    ('''                state\\rule := rule
                if: state\\library_rule != 0
                    state\\rule := state\\library_rule
''', '''                state\\rule := rule
                if: state\\library_rule != 0
                    state\\rule := state\\library_rule
                if: state\\cycled != 0
                    state\\rule := "the declared value of a place needs that place before it has a value"
'''),
    ('''                            before :size_t state\\frame\\used
                            if: Interpreter\\state_slot_to_int\\declared(state cells + at) != Interpreter\\flows\\next
                                return: 0
''', '''                            before :size_t state\\frame\\used
                            asked :@InitialPlace state\\declaring
                            while: asked != 0
                                if: asked\\cell = cells + at
                                    state\\cycled := 1
                                    Interpreter\\state_rule_to_int\\refuse(state "the declared value of a place needs that place before it has a value")
                                    return: 0
                                asked := asked\\outer
                            waiting :@InitialPlace (cast: (@InitialPlace) Memory\\count_size\\allocate(1U sizeof(InitialPlace)))
                            if: waiting = 0
                                return: 0
                            waiting\\cell := cells + at
                            waiting\\outer := state\\declaring
                            state\\declaring := waiting
                            computed_flow :int Interpreter\\state_slot_to_int\\declared(state cells + at)
                            state\\declaring := waiting\\outer
                            Memory\\address\\free(waiting)
                            if: computed_flow != Interpreter\\flows\\next
                                return: 0
'''),
])
print('applied rootorder')
# the programs and the rows
HERE = pathlib.Path(__file__).resolve().parent
table = HERE / 'rootorder-rows.tsv'
rows = [r for r in table.read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    src = HERE / 'kernel-3' / f[3:] if f.startswith('../') else HERE / 'kernel-3/tests' / f
    (tree / 'lmx-dev/kernel-3/tests' / f).write_bytes(src.read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
b = q.read_bytes()
nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {line.split('\t')[0] for line in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('rootorder rows written')
