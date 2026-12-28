# apply.py KERNELFOLDER, for 230: `merge` keeps the original of a branch qualified both `independent` and `immutable` (LMX_semantics.en.md:2606). Such a branch is one constructed value that nothing changes: the copy
# refers to it where it stands. What it holds was checked when it was built (9.3.2), and no name from outside is reached inside `independent` (9.3.3), so nothing is asked again
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('layout.lm2',('''            error :@int, external :@int, materialize :@int
''','''            error :@int, external :@int, materialize :@int
            # 1 in a merge: a branch under both `independent` and `immutable` stays where it is (kernel/graph_transfer.lm2 arena_node_to_int_retained)
            keeps :@int
'''))
q=sys.argv[1]+'/graph_transfer.lm2'; s=open(q,encoding='utf-8').read()
i=s.index('        # 1 where a Structure the map has copied (not one mapped for its references alone) stands under both'); j=s.index('        # THE NAMES THE METHODS OF A COPIED STRUCTURE READ FROM ABOVE IT')
s=s[:i]+'''        arena_node_to_int_retained:
            arena :@KernelArena
            node :@KernelLmx
            return: int
            # 1 where the Structure stands under both `independent` and `immutable`: each is a Structure above it, or an empty one beside it or beside a Structure above it
            qualified:
                above :@KernelLmx node
                has_independent :int 0
                has_immutable :int 0
                while: above != 0
                    label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) above))
                    if: label != 0 && Printer\\arena_name_word\\equals(arena label "independent") != 0
                        has_independent := 1
                    if: label != 0 && Printer\\arena_name_word\\equals(arena label "immutable") != 0
                        has_immutable := 1
                    holder :@KernelLmx above\\parent
                    if: holder != 0
                        cells :@@ (cast: (@@) holder\\storage)
                        at :size_t 0U
                        while: at < length(holder) && (has_independent = 0 || has_immutable = 0)
                            beside :@KernelLmx (cast: (@KernelLmx) cells[at])
                            if: beside != 0 && beside != above
                                word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) beside))
                                if: word != 0 && Printer\\arena_name_word\\equals(arena word "independent") != 0 && length(beside) = 0U
                                    has_independent := 1
                                if: word != 0 && Printer\\arena_name_word\\equals(arena word "immutable") != 0 && length(beside) = 0U
                                    has_immutable := 1
                            at := at + 1U
                    if: has_independent != 0 && has_immutable != 0
                        return: 1
                    above := holder
                return: 0
        ---
'''+s[j:]
def r(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,c)
r('''                fields\\materialize := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
''','''                fields\\materialize := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
                fields\\keeps := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
''')
r('''                # a value that is itself a description made outside the prepared set (a `:T` cell of the graph) is found or made in the destination, never copied byte for byte
''','''                # a merge leaves a branch under both `independent` and `immutable` where it stands (LMX_semantics :2606)
                if: (fields\\keeps)@ != 0 && description = Types\\arena_to_ref_lmx\\structure(source_arena) && GraphTransfer\\arena_node_to_int_retained\\qualified(source_arena (cast: (@KernelLmx) source)) != 0
                    if: context_source_value_description_bytes\\append(session source source description sizeof(KernelLmx)) != 0
                        (fields\\error)@ := 1
                        return: 0
                    return: source
                # a value that is itself a description made outside the prepared set (a `:T` cell of the graph) is found or made in the destination, never copied byte for byte
''')
r('''                    result := GraphTransfer\\context_merge\\merged(context sources why)
''','''                    held_fields :@TransferFields (cast: (@TransferFields) context\\storage)
                    (held_fields\\keeps)@ := 1
                    result := GraphTransfer\\context_merge\\merged(context sources why)
''')
r('''                    if: result != 0 && GraphTransfer\\context_retained\\copied(context) != 0
                        why@ := 5
                        result := 0
                    ---
''','')
open(q,'w',encoding='utf-8').write(s)
ed('arrays.lm2',('''                    if: why = 5
                        Platform\\text\\abort("lmx: merge: a branch qualified `independent` and `immutable` was to be copied: retaining it is not written yet\\n")
''',''))
print('merge-held lies')
