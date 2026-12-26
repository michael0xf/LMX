# apply.py KERNELFOLDER: a pointer to a Structure that holds methods (over 7c4fa9e4ae, after ../nested-rows/apply.py and ../field-call/apply.py). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('walk.lm2',[
('''                owner :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) target\\storage)\\target)@)
                if: Walk\\state_holder_to_int\\holds_code(state owner) != 0
                    return: 0
                return: owner
''','''                owner :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) target\\storage)\\target)@)
                # a Structure that holds groups of methods beside its data is a Model as one of data alone (STRUCTURE-AND-MODEL-20261225.md, the ruling of 26 December); a method, a group
                # with inputs and a `return:` of its own, and a signature are none
                if: Walk\\state_holder_to_int\\holds_code(state owner) != 0
                    if: owner = 0 || Walk\\state_group_to_int\\declares_result(state owner) != 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @owner)) = 0
                        return: 0
                return: owner
'''),
('''                    if: Names\\arena_slot\\lookup(arena ours + at) != Names\\arena_slot\\lookup(arena theirs + at)
                        return: 1
                    if: Printer\\arena_place\\field(arena ours + at) = Printer\\field\\record && Printer\\arena_place\\field(arena theirs + at) = Printer\\field\\record
''','''                    if: Names\\arena_slot\\lookup(arena ours + at) != Names\\arena_slot\\lookup(arena theirs + at)
                        return: 1
                    # a cell that is a method or holds methods is equal to itself only: another body is another function, and compiled code would call the Model's
                    if: (ours + at)@ != (theirs + at)@ && (UnitDeclarations\\arena_slot_to_int\\is_method(arena ours + at) != 0 || UnitDeclarations\\arena_slot_to_int\\is_method(arena theirs + at) != 0)
                        return: 1
                    if: Printer\\arena_place\\field(arena ours + at) = Printer\\field\\record && Printer\\arena_place\\field(arena theirs + at) = Printer\\field\\record
''')])
