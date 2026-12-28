# apply_f5.py KERNEL_FOLDER (mac-haiku's f5_t508 and f5_c115a, over 228): a slot of an `import` line stored into is asked what stands there before the walk goes into it;
# a number put into a typed pointer is checked against the TYPE of the record at that address (LMX_semantics_guide: satisfies checks the address and the type of the value)
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:100], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
edit("builder.lm2", [
(r"""                    given :@KernelLmx (cast: (@KernelLmx) (cast: (@@) row\import_slots[i])@)
                    operands :@@ (cast: (@@) given\storage)
                    o :size_t 0U
                    while: o < length(given)
                        Builder\arena_operand_name_to_int\taken(arena row\level operands + o levels name found matches reason)
                        o := o + 1U
                    i := i + 1U
""", r"""                    slot_of :@@ (cast: (@@) row\import_slots[i])
                    i := i + 1U
                    given :@KernelLmx (cast: (@KernelLmx) slot_of@)
                    # the slot may have been stored into since the row was made (a store through `[]@`): it is asked what stands there, and passed by where that is no import
                    if: given = 0 || Arena\arena_address\held_record(arena (cast: (@byte) given)) = 0 || Records\value\type_of((cast: (@byte) given)) != Types\arena_to_ref_lmx\structure(arena)
                        continue
                    label :@KernelLmx Names\arena_slot\lookup(arena slot_of)
                    if: label = 0 || length(label) != 6U || Printer\arena_name_word\equals(arena label "import") = 0
                        continue
                    operands :@@ (cast: (@@) given\storage)
                    o :size_t 0U
                    while: o < length(given)
                        Builder\arena_operand_name_to_int\taken(arena row\level operands + o levels name found matches reason)
                        o := o + 1U
"""),
])
edit("interpreter.lm2", [
(r"""                    address :uintptr_t (cast: (uintptr_t) value\magnitude)
                    # a field declared with the address of a method takes another one""", r"""                    address :uintptr_t (cast: (uintptr_t) value\magnitude)
                    # a number as the address of a typed pointer is checked against what stands there, and nothing is written where it is of another TYPE
                    if: address != 0U && Interpreter\state_type_to_int\pointered(state value\type) = 0 && Interpreter\state_type_to_int\mismatched(state type (cast: (@byte) address)) != 0
                        return: Interpreter\state_failure_to_int\raised(state "a pointer place takes a pointer of its TYPE or 0")
                    # a field declared with the address of a method takes another one"""),
(r"""        state_address_type_to_int:
            state :@InterpreterState
            address :@byte
            type :@KernelLmx
            return: int
""", r"""        state_type_address_to_int_mismatched:
            state :@InterpreterState
            type :@KernelLmx
            address :@byte
            return: int
            # 1 where type is a pointer to a number and the arena holds at address a record of another TYPE
            mismatched:
                arena :@KernelArena state\arena
                pointer_of :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                wanted :@KernelLmx (cast: (@KernelLmx) (pointer_of\target)@)
                if: wanted = 0 || Static\arena_type_to_int\scalar(arena wanted) = 0 || Arena\arena_address\held_record(arena address) = 0
                    return: 0
                return: (cast: (int) (Records\value\type_of(address) != wanted))
        ---
        state_address_type_to_int:
            state :@InterpreterState
            address :@byte
            type :@KernelLmx
            return: int
"""),
(r"""Interpreter\state_type_to_int\mismatched(state type (cast: (@byte) address)) != 0""", r"""Interpreter\state_type_address_to_int_mismatched\mismatched(state type (cast: (@byte) address)) != 0"""),
])
print("ok an import slot is asked what stands there; a number into a typed pointer is checked")
