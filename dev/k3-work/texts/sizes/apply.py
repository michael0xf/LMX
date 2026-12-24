# apply.py KERNELFOLDER: `sizeof(Record)` of a record of the registry of C, in the interpreter. interpreter.lm2; over ../bare
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''            # the field name of the record that owner declares: its offset and its TYPE. 0; 1 where the record has none of the name, 2 where a TYPE before it has no size that is known here
''','''            # the bytes of the whole record that owner declares, as C lays a struct out: its end taken up to the widest alignment of its fields; 0 where a field of it has no size that is known here
            whole:
                total :size_t 0U
                last :@KernelLmx 0
                if: field(name := 0, offset := @total, type := (cast: (@@KernelLmx) @last)) != 1
                    return: 0
                return: (cast: (int) total)
            # the field name of the record that owner declares: its offset and its TYPE. 0; 1 where the record has none of the name (offset is then the size of the whole record), 2 where a TYPE
            # before it has no size that is known here
''')
lay('''                from :size_t 0U
                at :size_t 0U
                while: at < list\\count
                    entry :@PlaceEntry (list\\entries + at)
                    if: entry\\name = 0
                        return: 1
''','''                from :size_t 0U
                widest :size_t 1U
                at :size_t 0U
                while: at < list\\count
                    entry :@PlaceEntry (list\\entries + at)
                    if: entry\\name = 0
                        return: 2
''')
lay('''                    from := (from + alignment - 1U) & (0U - alignment)
                    if: entry\\name = name
''','''                    if: alignment > widest
                        widest := alignment
                    from := (from + alignment - 1U) & (0U - alignment)
                    if: entry\\name = name
''')
lay('''                    from := from + bytes
                    at := at + 1U
                return: 1
''','''                    from := from + bytes
                    at := at + 1U
                offset@ := (from + widest - 1U) & (0U - widest)
                return: 1
''')
lay('''                if: width = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a sizeof of what is no system TYPE and no pointer is not interpreted yet")
''','''                # a record of the registry of C, `sizeof(KernelLmx)`: by its declaration
                if: width = 0U && arrayed_type = 0
                    record_kind :@KernelLmx kind
                    if: record_kind = 0
                        record_kind := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_slot\\lookup(arena cells))
                    if: record_kind != 0
                        owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\registered(state Builder\\arena_type_count\\pointers(arena record_kind 1U 0))
                        if: owner != 0
                            width := (cast: (size_t) Interpreter\\state_owner_name_offset_type_to_int\\whole(state owner 0 0 0))
                if: width = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a sizeof of what is no system TYPE and no pointer is not interpreted yet")
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
