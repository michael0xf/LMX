#!/usr/bin/env python3
# `@X` of one name of a method (a Structure that declares a result) is the address of its C function, as `@(Ops\go)` writes it (LMX_semantics :2279); it was read as the value of a
# named block and refused. usage: python3 -I apply_methodaddress.py TREE (over kernel 223)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
old='''                        state\\bind_callee := kept_callee_of
                        state\\want_name := kept_name
                        return: node_written
                if: Walk\\state_slot_to_int\\lexical(state slot) != 0
'''
assert s.count(old)==1,s.count(old)
new='''                        state\\bind_callee := kept_callee_of
                        state\\want_name := kept_name
                        return: node_written
                    one_name :@@ (cast: (@@) holder\\storage)
                    if: Printer\\arena_place\\field(arena one_name) = Printer\\field\\atom
                        state\\wanted := Names\\arena_slot\\lookup(arena one_name)
                        state\\found := 0
                        if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 0
                            method_named :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state state\\wanted)
                            if: method_named != 0 && Walk\\state_group_to_int\\declares_result(state method_named) != 0
                                kept_reference :@KernelLmx state\\callee
                                state\\callee := method_named
                                if: LowerOut\\text_word_to_int\\add(text "(@") != 0 || Walk\\state_text_to_int\\method_address(state text) != 0 || LowerOut\\text_char_to_int\\put(text ')') != 0
                                    return: 2
                                state\\callee := kept_reference
                                return: 0
                if: Walk\\state_slot_to_int\\lexical(state slot) != 0
'''
s=s.replace(old,new)
# the TYPE of `@X` of a method: a void pointer, as `@` holds it
old='''                        out\\type := Types\\arena_item\\pointer(arena Walk\\state_owner_to_ref_lmx\\described(state model))
                        out\\open := 0
                        return: 0
'''
assert s.count(old)==1,s.count(old)
new=old+'''                    typed_name :@@ (cast: (@@) holder\\storage)
                    if: Printer\\arena_place\\field(arena typed_name) = Printer\\field\\atom
                        state\\wanted := Names\\arena_slot\\lookup(arena typed_name)
                        state\\found := 0
                        if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 0
                            method_typed :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state state\\wanted)
                            if: method_typed != 0 && Walk\\state_group_to_int\\declares_result(state method_typed) != 0
                                out\\sort := Operations\\sorts\\value
                                out\\type := Types\\arena_to_ref_lmx\\pointer(arena)
                                out\\open := 0
                                return: 0
'''
p.write_bytes(s.replace(old,new).replace('\n',nl).encode('utf-8'))
print('applied methodaddress')
