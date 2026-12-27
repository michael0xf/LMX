# A local of TYPE `@Model` declared with a target, in the interpreter (mac, 26 December 2026; FORMS F1i; fable_pc, STRUCTURE-AND-MODEL: the book takes fields by
# name in the actual candidate, :1505): the place holds the candidate's address whatever its layout; a field is read by name, extra ones are not looked at, and a
# field the candidate lacks is refused where it is read. apply.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'interpreter.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '''                record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state type state\\answer)
                if: record = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
'''
new = '''                record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state type state\\answer)
                if: record = 0 && Interpreter\\state_type_value_to_int_route\\modeled(state type state\\answer) != 0
                    target :uintptr_t (cast: (uintptr_t) state\\answer\\magnitude)
                    record := Records\\arena_description_source\\write(state\\arena type @target)
                if: record = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
'''
assert s.count(old) >= 1, s.count(old)
s = s.replace(old, new)
old = '''        state_type_value_to_int_route:
            state :@InterpreterState
            type :@KernelLmx
            value :@StaticValue
            return: int
'''
new = old + '''            # 1 where TYPE is a pointer to a Structure and value is the address of a Structure: a declared `@Model` place takes it
            modeled:
                arena :@KernelArena state\\arena
                if: type = 0 || value\\type = 0 || Interpreter\\state_type_to_int\\pointered(state type) = 0 || Interpreter\\state_type_to_int\\pointered(state value\\type) = 0
                    return: 0
                wanted :@KernelLmx (cast: (@KernelLmx) (((cast: (@KernelTypeFields) type\\storage))\\target)@)
                given :@KernelLmx (cast: (@KernelLmx) (((cast: (@KernelTypeFields) value\\type\\storage))\\target)@)
                if: wanted = 0 || given = 0
                    return: 0
                wanted_fields :@KernelTypeFields (cast: (@KernelTypeFields) wanted\\storage)
                given_fields :@KernelTypeFields (cast: (@KernelTypeFields) given\\storage)
                if: wanted_fields\\family != Types\\arena_to_ref_lmx\\structure(arena) || given_fields\\family != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                # a Structure with `return:` is the signature of a method, whose places are judged by their inputs; a Model has none
                model :@KernelLmx (cast: (@KernelLmx) (wanted_fields\\target)@)
                if: model = 0
                    return: 0
                members :@@ (cast: (@@) model\\storage)
                k :size_t 0U
                while: k < length(model)
                    named :@KernelLmx Names\\arena_slot\\lookup(arena members + k)
                    if: named != 0 && Printer\\arena_name_word\\equals(arena named "return") != 0
                        return: 0
                    k := k + 1U
                return: 1
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
# A field that the Model of the pointer does not name is not read or written through it, as the compiled program refuses it (slice 1a; needs model-candidate,
# whose `member` it asks): only a record of another layout than the Model's can have such a field
old = '''                    base := (cast: (@KernelLmx) pointee)
                i :size_t 1U
'''
new = '''                    base := (cast: (@KernelLmx) pointee)
                    viewing :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: viewing = 0
                        return: Interpreter\\flows\\memory
                    viewed_model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(viewing pointing\\type 0)
                    if: viewed_model != 0 && Printer\\arena_place\\field(arena steps + 1) = Printer\\field\\atom && Walk\\state_layout_to_int\\differs(viewing viewed_model base) != 0
                        asked_name :@KernelLmx Names\\arena_slot\\lookup(arena steps + 1)
                        if: Walk\\state_candidate_name_to_int\\member(viewing viewed_model asked_name) = 0 && Walk\\state_candidate_name_to_int\\member(viewing base asked_name) != 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "the Model of this pointer has no field of this name")
                i :size_t 1U
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('the route group takes modeled')
