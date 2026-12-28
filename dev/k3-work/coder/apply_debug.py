"""The debugger's control letter in `post` (opus, 28 December; fable_pc, DEBUG-STAND-AND-STEP-20261227.md «Section 5 completed»):
`ask: worker\\sys.interpreter(mode := "debug", action := "next")`, on both roads. The one step `sys.interpreter` is the kernel's
operation: no method is looked for, its actuals are named and admitted by the operation's inputs, declared once below (`Walk
arena_name_to_int_control`); the letter is formed as for any call, so the recipient reads the names it is given. A declaration in
code and not a graph group: a kernel method that reads the graph breaks calls from foreign threads. Over 229.
Usage: python3 -I apply_debug.py TREE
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


edit('walk.lm2', [
    ('''        state_slot_serial_answer_indent_text_to_int:
            state :@WalkState
''', '''        # THE INPUTS of the debugger's operation `worker\\sys.interpreter(...)`, declared here once for both roads: 1 a text, 2 a whole number, 3 a value of any TYPE (the owner admits it at the
        # place), 0 no input of this name. `action` is the one that must be given; `mode` is "debug" where left out, and the rest is of a write
        arena_name_to_int_control:
            arena :@KernelArena
            name :@KernelLmx
            return: int
            input:
                if: name = 0
                    return: 0
                if: Printer\\arena_name_word\\equals(arena name "mode") != 0 || Printer\\arena_name_word\\equals(arena name "action") != 0 || Printer\\arena_name_word\\equals(arena name "place") != 0
                    return: 1
                if: Printer\\arena_name_word\\equals(arena name "stand") != 0 || Printer\\arena_name_word\\equals(arena name "call") != 0
                    return: 2
                if: Printer\\arena_name_word\\equals(arena name "seen") != 0 || Printer\\arena_name_word\\equals(arena name "value") != 0
                    return: 3
                return: 0
        ---
        state_slot_serial_answer_indent_text_to_int:
            state :@WalkState
'''),
    ('''                if: count - from < 2U
                    return: Walk\\state_form_to_int\\note(state "post (a method that stands in no group of the Thread's graph)" 0)
''', '''                control :int (cast: (int) (answer = 0 && count - from = 1U && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena last) "sys.interpreter") != 0))
                if: count - from < 2U && control = 0
                    return: Walk\\state_form_to_int\\note(state "post (a method that stands in no group of the Thread's graph)" 0)
                action_given :int 0
'''),
    ('''                    state\\top := state\\top - 1U
                    if: typed != 0
                        return: typed
                    # what the letter carries: a number as it is;''', '''                    state\\top := state\\top - 1U
                    if: typed != 0
                        return: typed
                    if: control != 0
                        asked :int Walk\\arena_name_to_int_control\\input(arena (cast: (@KernelLmx) labels[at]))
                        if: asked = 0
                            return: Walk\\state_rule_to_int\\refuse(state "sys.interpreter takes its inputs by name: mode, action, and for a write stand, call, place, seen, value")
                        if: asked = 1 && (kind = 0 || Walk\\arena_type_to_int\\array(arena kind) = 0)
                            return: Walk\\state_rule_to_int\\refuse(state "sys.interpreter: mode, action and place take a text")
                        if: asked = 2 && (kind = 0 || Walk\\arena_type_to_int\\integral(arena kind) = 0)
                            return: Walk\\state_rule_to_int\\refuse(state "sys.interpreter: stand and call take a whole number")
                        if: Printer\\arena_name_word\\equals(arena (cast: (@KernelLmx) labels[at]) "action") != 0
                            action_given := 1
                    # what the letter carries: a number as it is;'''),
    ('''                number :size_t places + given
                outcome :int 0
                if: answer = 0
''', '''                if: control != 0 && action_given = 0
                    return: Walk\\state_rule_to_int\\refuse(state "sys.interpreter: action is not given")
                number :size_t places + given
                outcome :int 0
                if: answer = 0
'''),
])

edit('interpreter_post.lm2', [
    ('''                if: count < from + 2U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a post: to a method that stands in no group is not interpreted yet")
''', '''                control :int (cast: (int) (answer = 0 && count = from + 1U && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena steps + (count - 1U)) "sys.interpreter") != 0))
                if: count < from + 2U && control = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a post: to a method that stands in no group is not interpreted yet")
'''),
    ('''                done :int InterpreterPost\\state_ask_to_int\\filled(state ask steps + from count - from actuals)
                if: done != Interpreter\\flows\\next
''', '''                done :int Interpreter\\flows\\next
                if: control != 0
                    done := InterpreterPost\\state_actuals_to_int_control\\controlled(state actuals)
                if: done = Interpreter\\flows\\next
                    done := InterpreterPost\\state_ask_to_int\\filled(state ask steps + from count - from actuals)
                if: done != Interpreter\\flows\\next
'''),
    ('''        state_ask_to_int:
            state :@InterpreterState
''', '''        # the debugger's operation: its actuals named, `action` given, a text where a text is declared, a whole number where one is (`Walk arena_name_to_int_control`)
        state_actuals_to_int_control:
            state :@InterpreterState
            actuals :@KernelLmx
            return: int
            controlled:
                arena :@KernelArena state\\arena
                action_given :int 0
                cells :@@ 0
                given :size_t 0U
                if: actuals != 0
                    cells := (cast: (@@) actuals\\storage)
                    given := length(actuals)
                at :size_t 0U
                while: at < given
                    valued :@@ cells + at
                    label :@KernelLmx 0
                    if: Printer\\arena_place\\field(arena valued) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena valued) ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) valued@)
                        if: length(pair) = 2U
                            label := Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage))
                            valued := (cast: (@@) pair\\storage) + 1U
                    asked :int Walk\\arena_name_to_int_control\\input(arena label)
                    if: asked = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "sys.interpreter takes its inputs by name: mode, action, and for a write stand, call, place, seen, value")
                    if: asked != 3
                        text_written :int 0
                        written :@KernelLmx (cast: (@KernelLmx) valued@)
                        if: Builder\\list_place_to_int\\cell(state\\list valued) = Builder\\cells\\value
                            if: Records\\value\\type_of((cast: (@byte) written)) != Types\\arena_to_ref_lmx\\name(arena) && Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of((cast: (@byte) written))) != 0
                                text_written := 1
                        if: text_written = 0
                            flow :int Interpreter\\state_slot_to_int\\computed(state valued)
                            if: flow != Interpreter\\flows\\next
                                return: flow
                            if: Interpreter\\state_type_to_ref_lmx\\element(state state\\answer\\type) != 0
                                text_written := 1
                        if: asked = 1 && text_written = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "sys.interpreter: mode, action and place take a text")
                        if: asked = 2 && (text_written != 0 || state\\answer\\floating != 0 || Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0)
                            return: Interpreter\\state_rule_to_int\\refuse(state "sys.interpreter: stand and call take a whole number")
                    if: Printer\\arena_name_word\\equals(arena label "action") != 0
                        action_given := 1
                    at := at + 1U
                if: action_given = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "sys.interpreter: action is not given")
                return: Interpreter\\flows\\next
        ---
        state_ask_to_int:
            state :@InterpreterState
'''),
])
print('applied debug')
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'debug-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    sub_dir = 'programs' if f.startswith('../programs/') else 'tests'
    name = f.split('/')[-1]
    (tree / 'lmx-dev/kernel-3' / sub_dir).mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3' / sub_dir / name).write_bytes((HERE / 'kernel-3' / sub_dir / name).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('debug rows written')
