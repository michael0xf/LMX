# A Thread made of a branch of a graph that was read from a text while running fell (exit 139; dev/k3-work/cloud-opus/found/thread_of_read_graph.lm2): the
# entry of a block method (`..._lm_entry`) takes the node of its own method by the numbers it has in the product's graph, from the root of `lexical`, and the
# root of a graph read from a text is another. A method of the kernel stands in the product's graph and nowhere else: its entry takes the root of THAT graph
# (the canonical arena's program_graph). apply.py KERNELFOLDER
import os, sys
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

sub('calls', '''        method_to_ref_lmx:
            method :@char
''', '''        # the graph of the product, where the methods of the kernel stand by their numbers, whatever graph `lexical` is of (a Thread of a graph read from a text
        # while running has another root); where no start has noted it, the root of lexical
        product_graph:
            lexical :@KernelLmx
            return: @KernelLmx
            root:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: arena != 0
                    product :@KernelLmx Types\\arena_to_ref_KernelArena\\canonical(arena)\\program_graph
                    if: product != 0
                        return: product
                return: Calls\\lexical_graph\\root(lexical)
        ---
        method_to_ref_lmx:
            method :@char
''')
sub('walk', '''                    state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "lexical_graph" "root")
                    if: state\\callee = 0
                        return: Walk\\state_form_to_int\\note(state "entry_lexical" "The lexical entry of a block call is not written yet.")
                    if: LowerOut\\text_word_to_int\\add(made "    lm0_graph :@KernelLmx ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_char_to_int\\put(made '(') != 0 || ''',
    '''                    # a method of the kernel is taken from the product's graph: its numbers are of that graph, and `lexical` may be of another
                    of_kernel :int Walk\\arena_node_to_int\\of_kernel(state\\arena state\\method)
                    state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "lexical_graph" "root")
                    if: of_kernel != 0
                        state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "product_graph" "root")
                    if: state\\callee = 0
                        return: Walk\\state_form_to_int\\note(state "entry_lexical" "The lexical entry of a block call is not written yet.")
                    if: LowerOut\\text_word_to_int\\add(made "    lm0_graph :@KernelLmx ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_char_to_int\\put(made '(') != 0 || ''')
sub('walk', '''        state_node_to_ref_char:
''', '''        arena_node_to_int:
            arena :@KernelArena
            node :@KernelLmx
            return: int
            # 1 where node stands under an `immutable:` module, as every method of the kernel does
            of_kernel:
                at :@KernelLmx node
                while: at != 0
                    word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) at))
                    if: word != 0 && length(word) = 9U && Memory\\left_right_count\\compare(word\\storage "immutable" 9U) = 0
                        return: 1
                    at := at\\parent
                return: 0
        ---
        state_node_to_ref_char:
''')
for f, s in files.items():
    open(os.path.join(folder, f + '.lm2'), 'w', encoding='utf-8', newline='').write(s)
print('the entry of a kernel block method takes the product graph', sorted(files))
