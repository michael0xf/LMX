# apply.py KERNELFOLDER, walk.lm2, over 214 (94b9d978d): a method whose body returns on every way and ends in a `catch:` whose handlers all return is written without the jumps past
# the handlers and without the label after them, where nothing would arrive: TinyCC takes such a label for the end of a function that may return no value and stops the build.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''        state_slot_to_int_piece_actual:''', '''        state_cells_size_to_int_ends:
            state :@WalkState
            cells :@@
            count :size_t
            return: int
            # 1 where every way through the statements leaves the method: the last one is `return` or `throw:`, or a block that does, or an `if:` chain closed by `else:` each of
            # whose branches does. 0 where it cannot be told
            ends:
                arena :@KernelArena state\\arena
                at :size_t count
                while: at > 0U
                    last :@@ cells + (at - 1U)
                    field :int Printer\\arena_place\\field(arena last)
                    if: field != Printer\\field\\comment && field != Printer\\field\\skip && field != Printer\\field\\mark && field != Printer\\field\\string_mark
                        break
                    at := at - 1U
                if: at = 0U
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena cells + (at - 1U))
                kind :int Printer\\arena_place\\field(arena cells + (at - 1U))
                if: word != 0 && (kind = Printer\\field\\atom || kind = Printer\\field\\frame) && Printer\\arena_name_word\\equals(arena word "return") != 0
                    return: 1
                if: word != 0 && kind = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "throw") != 0
                    return: 1
                if: kind != Printer\\field\\group && kind != Printer\\field\\frame
                    return: 0
                block :@KernelLmx (cast: (@KernelLmx) (cells + (at - 1U))@)
                inner :@@ (cast: (@@) block\\storage)
                if: kind = Printer\\field\\group
                    return: Walk\\state_cells_size_to_int_ends\\ends(state inner length(block))
                if: word = 0 || Printer\\arena_name_word\\equals(arena word "else") = 0 || Walk\\state_cells_size_to_int_ends\\ends(state inner length(block)) = 0
                    return: 0
                # the branches before the `else:`, back to the `if:` that opens the chain
                back :size_t at - 1U
                while: back > 0U
                    one :@@ cells + (back - 1U)
                    one_field :int Printer\\arena_place\\field(arena one)
                    if: one_field = Printer\\field\\comment || one_field = Printer\\field\\skip || one_field = Printer\\field\\mark || one_field = Printer\\field\\string_mark
                        back := back - 1U
                        continue
                    one_word :@KernelLmx Names\\arena_slot\\lookup(arena one)
                    if: one_field != Printer\\field\\frame || one_word = 0
                        return: 0
                    opening :int Printer\\arena_name_word\\equals(arena one_word "if")
                    if: opening = 0 && Printer\\arena_name_word\\equals(arena one_word "else") = 0
                        return: 0
                    branch :@KernelLmx (cast: (@KernelLmx) one@)
                    # the condition of `if:` stands first, the branch after it
                    from :size_t 0U
                    if: opening != 0
                        from := 1U
                    if: length(branch) <= from || Walk\\state_cells_size_to_int_ends\\ends(state (cast: (@@) branch\\storage) + from length(branch) - from) = 0
                        return: 0
                    if: opening != 0
                        return: 1
                    back := back - 1U
                return: 0
        ---
        state_slot_to_int_piece_actual:''')
lay('walk.lm2', '''                last :size_t 0U
                written :size_t 0U
                i :size_t 0U
                while: i < length(container)
                    field :int Printer\\arena_place\\field(arena bodies + i)''', '''                last :size_t 0U
                written :size_t 0U
                # nothing arrives after the container where the method's statements before it always leave and each handler leaves: then neither jump nor label is written
                unreached :int 0
                if: around = state\\method
                    statements :@@ (cast: (@@) around\\storage)
                    if: slot >= statements && slot < statements + length(around)
                        place_of :size_t (cast: (size_t) (slot - statements))
                        after :size_t place_of + 1U
                        closing :int 1
                        while: after < length(around)
                            after_field :int Printer\\arena_place\\field(arena statements + after)
                            if: after_field != Printer\\field\\comment && after_field != Printer\\field\\skip && after_field != Printer\\field\\mark && after_field != Printer\\field\\string_mark
                                closing := 0
                            after := after + 1U
                        if: closing != 0 && Walk\\state_cells_size_to_int_ends\\ends(state statements place_of) != 0
                            unreached := 1
                            each_handler :size_t 0U
                            while: each_handler < length(container)
                                of_field :int Printer\\arena_place\\field(arena bodies + each_handler)
                                if: of_field = Printer\\field\\frame
                                    handled :@KernelLmx (cast: (@KernelLmx) (bodies + each_handler)@)
                                    if: Walk\\state_cells_size_to_int_ends\\ends(state (cast: (@@) handled\\storage) length(handled)) = 0
                                        unreached := 0
                                    ---
                                each_handler := each_handler + 1U
                            ---
                        ---
                i :size_t 0U
                while: i < length(container)
                    field :int Printer\\arena_place\\field(arena bodies + i)''')
# the three writes of the jumps and of the label stand only where something arrives
path = os.path.join(sys.argv[1], 'walk.lm2')
lines = open(path, encoding='utf-8', newline='').read().split('\n')
changed = 0
for i, line in enumerate(lines):
    stripped = line.strip()
    if stripped.startswith('if: LowerOut\\text_count_to_int\\spaces') and ('l1_jump(lm_after_' in line or 'l1_label(lm_after_' in line):
        indent = line[:len(line) - len(line.lstrip())]
        lines[i] = indent + 'if: unreached = 0 && (' + stripped[len('if: '):] + ')'
        changed += 1
assert changed == 3, changed
open(path, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('catch-label laid')
