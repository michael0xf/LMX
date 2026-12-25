# apply.py KERNELFOLDER: `sys.translate(S)` and `sys.thread(S)`, written with the Structure alone, are handed the arena of the current Thread for their first input, in the interpreter as in the translator
# (walk.lm2, own_arena; LMX_semantics «the arena of the current Thread»). interpreter.lm2; over the files of 203 (509167264), after ../told
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read()
o='''                # the TYPE that the call states for an input whose TYPE comes with its value, `T := type(a)`: T takes no position, and the value handed has it
                stated :@KernelLmx 0
'''; assert t.count(o)==1
t=t.replace(o,'''                # `sys.translate(S)` and `sys.thread(S)`, written with the Structure alone: the arena of the current Thread goes to the first input, as the translator writes it
                sys_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) callee))
                sys_group :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) callee\\parent))
                if: flow = Interpreter\\flows\\next && inputs = 2U && sys_name != 0 && sys_group != 0
                    if: Printer\\arena_name_word\\equals(arena sys_group "sys") != 0 && Walk\\lmx_text_to_int\\among(sys_name "translate thread") != 0
                        written_count :size_t 0U
                        over :size_t 0U
                        while: over < count
                            over_as :int Printer\\arena_place\\field(arena cells + over)
                            if: over_as != Printer\\field\\comment && over_as != Printer\\field\\skip && over_as != Printer\\field\\mark && over_as != Printer\\field\\string_mark
                                written_count := written_count + 1U
                            over := over + 1U
                        arena_type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "KernelArena" 11U))
                        if: arena_type != 0
                            arena_type := Builder\\arena_type_count\\pointers(arena arena_type 1U 0)
                        if: written_count = 1U && arena_type = 0
                            flow := Interpreter\\state_rule_to_int\\refuse(state "the arena of the Thread has no TYPE in this graph")
                        if: written_count = 1U && arena_type != 0
                            own_arena :@StaticValue state\\values + from
                            Memory\\destination_value_count\\fill(own_arena 0 sizeof(StaticValue))
                            own_arena\\state := Static\\states\\known
                            own_arena\\type := arena_type
                            own_arena\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())))
                            present[0] := 1
                            next := 1U
'''+o)
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2 1')
# the address of a field is written `@(p\\field)`: a prefix `@` binds before a path (LMX_grammar, «To address the complete path result, write @(S\\field)»)
p=os.path.join(sys.argv[1],'walk.lm2'); t=open(p,encoding='utf-8').read()
for f in ('owner_above_slot','owner_index_slot'):
    assert t.count('@state\\%s)'%f)==1; t=t.replace('@state\\%s)'%f,'@(state\\%s))'%f)
open(p,'w',encoding='utf-8').write(t); print('walk.lm2 2')
