# coder: K2 S1, second form of the pass (2026-11-25 16:05): the generator names a place once (lmx_graph_binding_name)
# and tests the input itself; the two predicates without a caller (lmx_graph_input_field, lmx_graph_input_place) are
# dropped. Exact replacements of whole blocks; a block that is not found exactly once stops the script.
#   python -I k2s1_pass2.py REPO_SELFBUILD [--check]
import io
import sys

path = sys.argv[1] + '/src/l2src/lmx_graph_run.lm2'
check = '--check' in sys.argv
text = io.open(path, 'r', encoding='utf-8', newline='').read()
assert '\r' not in text


def swap(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old[:80])
    text = text.replace(old, new)


start = text.index('# Is the unmarked field index of data an input of a structural call')
stop = text.index('end: lmx_graph_input_next\n') + len('end: lmx_graph_input_next\n')
new_block = '''# The one pass over the inputs of a data block (step 21.7 K2): each call answers the next input and moves the cursor; 0
# ends the pass. The fields are taken in written order. A field whose modifiers take declarations (lmx_graph_marked_count)
# gives each of them as an input of its own (lmx_graph_declared_at): its position is the arguments of the modifiers and
# its index there; any other field is one place, an input when it declares a place whose name is not `return` (the book
# #fn-signature: `return` describes a result and is no input; #binding-places, Р146; lmx_graph_binding_name names the
# place once). Structures, callables and executable records declare no place, stay visible by name
# (lmx_graph_space_declarations) and are no input. Three numbers are kept apart in input: the ordinal among the inputs,
# the physical slot of the data the input stands in, and the position of its declaration. formal is the number the
# formals of the data give the same input (lmx_graph_formal_width), apart from the ordinal: the Values of a legacy
# launch are indexed by it. The cursor starts zeroed. 1 and the next input in input; 0 at the end; 2 for a field whose
# declarations cannot be read.
fn: lmx_graph_input_next (c.LmxGraph@: g; c.Lmx@: data; c.LmxGraphInputCursor@: cursor; c.LmxGraphInput@: input) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    char@: name 0
    @: raw void 0
    size_t: marked 0U
    size_t: count c.lmx_graph_count(data)
    int: place 0
    if: cursor = 0 || input = 0
        return: 2
    while: cursor\\field < count
        marked := lmx_graph_marked_count(g, data, cursor\\field)
        if: marked != 0U
            if: c.lmx_graph_declared_at(g, data, cursor\\field, cursor\\declared, @ input\\holder, @ input\\at) != 0
                return: 2
            ---
            raw := c.lmx_graph_get_in(g, input\\holder, input\\at)
            input\\declared := raw
            input\\slot := cursor\\field
            input\\ordinal := cursor\\ordinal
            input\\formal := cursor\\formal
            input\\name := lmx_graph_binding_name(g, data, raw, 1, @ place)
            cursor\\ordinal := cursor\\ordinal + 1U
            cursor\\formal := cursor\\formal + 1U
            cursor\\declared := cursor\\declared + 1U
            if: cursor\\declared = marked
                cursor\\declared := 0U
                cursor\\field := cursor\\field + 1U
            ---
            return: 1
        ---
        raw := c.lmx_graph_binding_leaf(g, c.lmx_graph_get_in(g, data, cursor\\field))
        name := lmx_graph_binding_name(g, data, raw, 1, @ place)
        input\\formal := cursor\\formal
        cursor\\formal := cursor\\formal + 1U
        input\\slot := cursor\\field
        cursor\\field := cursor\\field + 1U
        if: state != 0 && name != 0 && name != state\\w_return && place != 0
            input\\holder := data
            input\\at := input\\slot
            input\\declared := raw
            input\\name := name
            input\\ordinal := cursor\\ordinal
            cursor\\ordinal := cursor\\ordinal + 1U
            return: 1
        ---
    ---
    return: 0
end: lmx_graph_input_next
'''
text = text[:start] + new_block + text[stop:]

swap('''    # `call(D; C)`) opens a row for each input of its data only (lmx_graph_input_field; the book #fn-signature: the
    # input positions are the declared input places of the data): a field that is no input opens no row and takes no
    # ordinal. A callable's data part (its body is its code part, not the callable) and a Structure over itself keep a
    # row per field, as before: the data of an fn may hold Structures, and they keep their positions there. The test
    # costs an FN call one comparison.
''', '''    # `call(D; C)`) opens a row for each input of its data only (the one pass, lmx_graph_input_next; the book
    # #fn-signature: the input positions are the declared input places of the data): a field that is no input opens no
    # row and takes no ordinal. A callable's data part (its body is its code part, not the callable) and a Structure
    # over itself keep a row per field, as before: the data of an fn may hold Structures, and they keep their positions
    # there. The test costs an FN call one comparison.
''')
swap('''        # A structural launch opens its rows by the one pass over the inputs (lmx_graph_input_next): a field that is no
        # input takes no number. The Values a legacy launch supplies are indexed by the number the formals of the data
        # give the input (lmx_graph_launch_value, lmx_graph_invoke_data_value). The two numbers differ when a Structure,
        # `return` or a callable stands before an input, so the supplied Value is read by the formal number.
''', '''        # A structural launch opens its rows by the one pass over the inputs (lmx_graph_input_next): a field that is no
        # input takes no number. The Values a launch supplies are indexed by the number the formals of the data give
        # the input (lmx_graph_bind_fields_mode, lmx_graph_invoke_data_value). The two numbers differ when a Structure,
        # `return` or a callable stands before an input: the supplied Value is read by the formal number.
''')
for gone in ('lmx_graph_input_field', 'lmx_graph_input_place'):
    assert gone not in text, gone
if check:
    print('check: the blocks are found')
    sys.exit(0)
io.open(path, 'w', encoding='utf-8', newline='').write(text)
print('written', path)
