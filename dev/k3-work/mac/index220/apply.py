# An index of what a call gives, of an Array TYPE (`(Store\make())[1]`) (mac, 26 December 2026): refused by words, where it wrote C that does not build.
# apply.py KERNELFOLDER (walk)
import sys
p = sys.argv[1] + '/walk.lm2'
s = open(p, encoding='utf-8', newline='').read()
def edit(old, new):
    global s
    assert s.count(old) == 1, (old[:90], s.count(old))
    s = s.replace(old, new)
edit('''                    outcome := Walk\\state_slot_out_to_int\\type(state cells at)
                    held := at\\type
                state\\top := state\\top - 1U
                if: outcome != 0
                    return: outcome
''', '''                    outcome := Walk\\state_slot_out_to_int\\type(state cells at)
                    held := at\\type
                state\\top := state\\top - 1U
                if: outcome != 0
                    return: outcome
                # what a call gives as an Array is a Structure, not an array of C: its index is not written yet
                if: held != 0 && Walk\\arena_type_to_int\\array(arena held) != 0 && Walk\\arena_type_to_int\\pointer(arena held) = 0 && Walk\\state_slot_to_int_given\\called(state cells) != 0
                    return: Walk\\state_form_to_int\\note(state "square" "An index of what a call gives is not written yet.")
''')
edit('''        state_copy_source_to_int:
            state :@WalkState
''', '''        # 1 where the item is given by a call: a Frame of a method, or a path whose last step is a call, within brackets or not
        state_slot_to_int_given:
            state :@WalkState
            slot :@@
            return: int
            called:
                arena :@KernelArena state\\arena
                cell :@@ slot
                while: Printer\\arena_place\\field(arena cell) = Printer\\field\\group && length((cast: (@KernelLmx) cell@)) = 1U
                    cell := (cast: (@@) (cast: (@KernelLmx) cell@)\\storage)
                label :@KernelLmx Names\\arena_slot\\lookup(arena cell)
                if: Printer\\arena_place\\field(arena cell) != Printer\\field\\frame || label = 0
                    return: 0
                if: Printer\\arena_name_word\\equals(arena label "\\\\") != 0
                    holder :@KernelLmx (cast: (@KernelLmx) cell@)
                    if: length(holder) < 2U
                        return: 0
                    return: (cast: (int) (Printer\\arena_place\\field(arena (cast: (@@) holder\\storage) + (length(holder) - 1U)) = Printer\\field\\frame))
                if: Walk\\lmx_text_to_int\\among(label "var[] cast") != 0 || (length(label) > 0U && ((cast: (@char) label\\storage))[length(label) - 1U] = '[')
                    return: 0
                return: 1
        ---
        state_copy_source_to_int:
            state :@WalkState
''')
open(p, 'w', encoding='utf-8', newline='').write(s)
