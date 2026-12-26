# apply.py KERNELFOLDER: a call through a place whose TYPE is a signature, wherever the place and the signature are written: `S :: (int: a b; return: int)`, `f :@S @(G\sum)` in a Structure or in the root of a
# file, `f(b := 3, a := 2)` (html/LMX_semantics_guide 5.3; over kernel 221, 18faae8e54, after ../front-observer/apply.py). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# a signature written where its alias stands: the TYPE of the record is written by the alias
edit('builder.lm2',[(r'''                                # a signature written where its alias stands has no name of its own, and the text of the program could not spell the TYPE of the record: the field stays as written
''',r'''                                # a signature written where its alias stands, `S :: (int: a b; return: int)`, has no name of its own: its TYPE is written by the alias (Printer state_value type)
                                if: Printer\arena_place\field(arena sides + 1U) = Printer\field\group && answers(arena right 0) != 0
                                    return: right
''')])
edit('printer.lm2',[(r'''                        if: described_by != 0
                            Printer\state_bytes_count\write(state (cast: (@char) described_by\storage) length(described_by))
                            return
''',r'''                        # … or by the alias it stands under, `S :: (int: a b; return: int)`
                        if: described_by = 0
                            aliased_in :@KernelLmx (cast: (@KernelLmx) (fields\target)@)\parent
                            if: aliased_in != 0 && length(aliased_in) = 2U
                                alias_word :@KernelLmx Names\arena_address\lookup(arena (cast: (@) aliased_in))
                                if: alias_word != 0 && Printer\arena_name_word\equals(arena alias_word "::") != 0
                                    described_by := Names\arena_slot\lookup(arena (cast: (@@) aliased_in\storage))
                        if: described_by != 0
                            Printer\state_bytes_count\write(state (cast: (@char) described_by\storage) length(described_by))
                            return
''')])
# only in a Structure that is data and holds no method: in the root of a file such a declaration stays code of the root, and a place of a method's own group is its input, called through the variable; both were
# right before and stay so
edit('builder.lm2',[(r'''                        if: signature != 0 && signature != reached && Builder\arena_level_name_to_ref_lmx\answers(arena signature 0) != 0
''',r'''                        if: signature != 0 && Names\arena_address\lookup(arena (cast: (@) signature)) = 0 && (structure\parent = 0 || Builder\arena_level_to_int\holds_method(arena structure) != 0)
                            return: 0
                        if: signature != 0 && signature != reached && Builder\arena_level_name_to_ref_lmx\answers(arena signature 0) != 0
''')])
