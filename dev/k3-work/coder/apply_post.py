"""`answer:` under `sys.translate`: the answer's method stands in no tree of the Thread, so the ask keeps its node by
address (no path from a root), and the collector takes it for a root while the ask stands.

Usage: python3 -I apply_post.py TREE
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


edit('layout.lm2', [
    ('''            # a handler of the post itself, in the graph of the program: called in place of a path
            handler :@KernelLmx
''', '''            # a handler of the post itself, in the graph of the program: called in place of a path
            handler :@KernelLmx
            # the method of an answer of a translated Structure, which stands in no tree of the Thread: by its own address
            node :@KernelLmx
'''),
])

edit('exchange.lm2', [
    ('''        ask_text:
            ask :@ExchangeAsk
            const: text :@char
''', '''        # the method of an answer that stands in no tree of the Thread (a translated Structure): the ask keeps its address, and the collector takes it for a root while the ask stands
        ask_node:
            ask :@ExchangeAsk
            node :@KernelLmx
            return: int
            kept:
                if: ask = 0 || ask\\failed != 0
                    return: 1
                if: node = 0
                    ask\\failed := 1
                    return: 1
                ask\\node := node
                return: 0
        ---
        ask_text:
            ask :@ExchangeAsk
            const: text :@char
'''),
    ('''                if: ask\\handler != 0
                    return: ask\\handler
                return: Exchange\\arena_root_path\\method(''', '''                if: ask\\handler != 0
                    return: ask\\handler
                if: ask\\node != 0
                    return: ask\\node
                return: Exchange\\arena_root_path\\method('''),
    ('''                        made\\handler := each\\handler
''', '''                        made\\handler := each\\handler
                        made\\node := each\\node
'''),
])

edit('collection.lm2', [
    ('''                            if: state_value_ref_to_int\\push(state (cast: (@) at\\handler)) != 0 || state_value_ref_to_int\\push(state (cast: (@) at\\to)) != 0
''', '''                            if: state_value_ref_to_int\\push(state (cast: (@) at\\handler)) != 0 || state_value_ref_to_int\\push(state (cast: (@) at\\to)) != 0 || state_value_ref_to_int\\push(state (cast: (@) at\\node)) != 0
'''),
])

edit('walk.lm2', [
    ('''                if: answer != 0 && state\\arena\\lent != 0 && state\\arena\\lent = state\\code_root
                    return: Walk\\state_form_to_int\\note(state "post (an answer is named from the root of the Thread, and the translated Structure stands in no tree of it)" 0)
''', '''                # under `sys.translate` the answer's method is known by its node, which the ask keeps: the names are those of the translated Structure, found from its own top
                own_node :int (cast: (int) (answer != 0 && state\\arena\\lent != 0 && state\\arena\\lent = state\\code_root))
'''),
    ('''                here :@KernelLmx state\\method
                while: here != 0 && here\\parent != 0
                    here := here\\parent
                while: step < count
                    step_name :@KernelLmx Names\\arena_slot\\lookup(arena steps + step)
''', '''                here :@KernelLmx state\\method
                while: here != 0 && here\\parent != 0
                    here := here\\parent
                if: own_node != 0
                    here := state\\code_root
                while: step < count
                    step_name :@KernelLmx Names\\arena_slot\\lookup(arena steps + step)
'''),
    ('''                LowerOut\\text_number_to_int\\write(text count - from)
                LowerOut\\text_word_to_int\\add(text "U, ")
                LowerOut\\text_number_to_int\\write(text given)
                if: LowerOut\\text_word_to_int\\add(text "U)\\n") != 0
                    return: 2
                step := from
                while: step < count
''', '''                named_count :size_t count - from
                if: own_node != 0
                    named_count := 0U
                LowerOut\\text_number_to_int\\write(text named_count)
                LowerOut\\text_word_to_int\\add(text "U, ")
                LowerOut\\text_number_to_int\\write(text given)
                if: LowerOut\\text_word_to_int\\add(text "U)\\n") != 0
                    return: 2
                step := from
                if: own_node != 0
                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state "ask_node" number indent text)
                    if: outcome != 0
                        return: outcome
                    Walk\\state_word_number_indent_text_to_int\\ask(state "" number indent text)
                    LowerOut\\text_word_to_int\\add(text ", ")
                    kept_callee :@KernelLmx state\\bind_callee
                    kept_name :@KernelLmx state\\want_name
                    state\\bind_callee := state\\method
                    state\\want_name := Names\\arena_address\\lookup(state\\arena (cast: (@) here))
                    outcome := Walk\\state_owner_text_to_int\\graph_node(state here text)
                    state\\bind_callee := kept_callee
                    state\\want_name := kept_name
                    if: outcome != 0
                        return: outcome
                    if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                        return: 2
                    step := count
                while: step < count
'''),
])
print('applied post')
# the rows
HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in (HERE / 'post-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    (tree / 'lmx-dev/kernel-3/tests').mkdir(parents=True, exist_ok=True)
    (tree / 'lmx-dev/kernel-3/tests' / f).write_bytes((HERE / 'kernel-3/tests' / f).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
if q.exists():
    b = q.read_bytes()
    nl = '\r\n' if b'\r\n' in b else '\n'
    lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
    have = {line.split('\t')[0] for line in lines}
    rowed = {r.split('\t')[0]: r for r in rows}
    lines = [rowed.get(line.split('\t')[0], line) for line in lines]
    lines += [r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('post rows written')
