# apply_reader_operators.py TREE (over refs/opus/233K): a text read in the builder's own arena (l1_graph read, Emit) took the operators of that fresh arena, so an operator the
# running program had registered in `sys.operators` did not group a text read after (operator_read_interp answered 1). The reader takes the operators of the ACTOR that reads
# (the arena of the current Thread), and interns the path it gathers in its own arena, where the words of the text are
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "reader.lm2")
s = io.open(path, "r", encoding="utf-8", newline="").read().replace("\r\n", "\n")


def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:140])
    s = s.replace(old, new)


swap(r'''                if: state\arena = 0 || state\arena\root = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) state\arena\root\storage)
                if: roots\operators = 0
''', r'''                if: state\arena = 0 || state\arena\root = 0
                    return: 0
                # the text may be built in an arena of its own (a builder's, Emit); the operators are those of the actor that reads
                built :@KernelArena state\arena
                actor :@KernelArena state\arena
                current :@KernelLmx Thread\ref_lmx\current()
                if: current != 0
                    mine :@KernelArena Thread\item_to_ref_KernelArena\arena(current)
                    if: mine != 0 && mine\root != 0
                        actor := mine
                roots :@KernelRootFields (cast: (@KernelRootFields) actor\root\storage)
                if: roots\operators = 0
''')
swap(r'''                    operation :@KernelLmx Reader\state_record_to_ref_lmx\held(state record "operation")
                    template :@KernelLmx Reader\state_record_to_ref_lmx\held(state record "template")
                    if: operation = 0 || template = 0
                        continue
                    if: Reader\state_record_to_int\side(state template "left") != 1 || Reader\state_record_to_int\side(state template "right") != 1
                        continue
                    path :@KernelLmx Reader\state_method_to_ref_lmx\path(state operation)
                    if: path = 0
                        continue
''', r'''                    # the record and the names of its method are the actor's
                    state\arena := actor
                    operation :@KernelLmx Reader\state_record_to_ref_lmx\held(state record "operation")
                    template :@KernelLmx Reader\state_record_to_ref_lmx\held(state record "template")
                    sided :int 0
                    if: operation != 0 && template != 0 && Reader\state_record_to_int\side(state template "left") = 1 && Reader\state_record_to_int\side(state template "right") = 1
                        sided := 1
                    path :@KernelLmx 0
                    if: sided != 0
                        path := Reader\state_method_to_ref_lmx\path(state operation)
                    state\arena := built
                    if: path = 0
                        continue
                    # the word of the path among the words of the text
                    path := Names\arena_bytes_count\intern(built (cast: (@char) path\storage) length(path))
                    if: path = 0
                        return: 1
''')
io.open(path, "w", encoding="utf-8", newline="").write(s)
print("ok the reader takes the operators of the actor that reads")
