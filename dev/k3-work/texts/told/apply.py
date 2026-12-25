# apply.py KERNELFOLDER: the TYPE of an expression told without evaluating it: a cast, a call by its method's result, a field by a path, comparisons, signs; `choose(type(EXPRESSION))` by it; two written fractions in a conditional.
# interpreter.lm2; over the files of 203 (509167264) after ../lent and ../forms
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:130]); t=t.replace(o,n); k+=1
lay('''            # the TYPE an expression has, where it is told without doing anything: a name, a number, `+ - * /` of two such, a conditional of two such; 0 for any other
''','''            # the TYPE of the result that the group of the method called at slot describes; 0 where the callee is not one method found by its names, or describes none
            resulting:
                arena :@KernelArena state\\arena
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                called_as :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                callee :@KernelLmx 0
                if: called_as = 0
                    return: 0
                if: Printer\\arena_name_word\\equals(arena called_as "\\\\") = 0
                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state called_as)
                else:
                    steps :@@ (cast: (@@) over\\storage)
                    if: length(over) < 2U || Printer\\arena_place\\field(arena steps) != Printer\\field\\atom
                        return: 0
                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state Names\\arena_slot\\lookup(arena steps))
                    i :size_t 1U
                    while: base != 0 && i + 1U < length(over)
                        if: Printer\\arena_place\\field(arena steps + i) != Printer\\field\\atom
                            return: 0
                        base := Interpreter\\state_base_step_to_ref_lmx\\reached(state base steps + i)
                        i := i + 1U
                    if: base = 0
                        return: 0
                    callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(over) - 1U))
                if: callee = 0
                    return: 0
                if: callee\\parent = 0
                    return: 0
                described :@KernelLmx callee\\parent
                lines :@@ (cast: (@@) described\\storage)
                at :size_t 0U
                while: at < length(described)
                    if: Builder\\list_place_to_int\\cell(state\\list lines + at) = Builder\\cells\\word_return
                        answers :@KernelLmx (cast: (@KernelLmx) (lines + at)@)
                        if: length(answers) != 1U
                            return: 0
                        return: Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) answers\\storage))
                    at := at + 1U
                return: 0
            # the TYPE an expression has, where it is told without doing anything: a name, a number, a field by a path of names, a cast, a call by the result its method describes, a sign over such, a
            # conditional of two such; 0 for any other
''')
lay('''                if: what != Printer\\field\\frame || slot@ = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
                cells :@@ (cast: (@@) holder\\storage)
''','''                if: what = Printer\\field\\group && slot@ != 0
                    grouped :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(grouped) != 1U
                        return: 0
                    return: Interpreter\\state_slot_to_ref_lmx\\told(state (cast: (@@) grouped\\storage))
                if: what != Printer\\field\\frame || slot@ = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
                cells :@@ (cast: (@@) holder\\storage)
                if: word = 0
                    return: 0
                whole :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "int" 3U))
                # `(cast: (T) x)`
                if: length(holder) = 2U && Printer\\arena_name_word\\equals(arena word "cast") != 0 && Printer\\arena_place\\field(arena cells) = Printer\\field\\group
                    into :@KernelLmx (cast: (@KernelLmx) cells[0])
                    if: length(into) != 1U
                        return: 0
                    return: Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) into\\storage))
                # a comparison and a logical sign give int (C99 6.5.8, 6.5.9, 6.5.13, 6.5.14, 6.5.3.3)
                if: Walk\\lmx_text_to_int\\among(word "< > <= >= = != && || !") != 0 && (length(holder) = 2U || length(holder) = 1U)
                    return: whole
                if: length(holder) = 1U && Walk\\lmx_text_to_int\\among(word "- + ~") != 0
                    of_one :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state cells)
                    if: of_one = 0
                        return: 0
                    if: Types\\item_to_ref_lmx\\numeric(of_one) = 0
                        return: 0
                    return: Static\\arena_type_to_ref_lmx\\promoted(arena of_one)
                if: Interpreter\\state_slot_to_int\\calling(state slot) != 0
                    return: resulting()
                # a field by a path of names is read, which does nothing else
                if: Printer\\arena_name_word\\equals(arena word "\\\\") != 0
                    step :size_t 0U
                    while: step < length(holder)
                        if: Printer\\arena_place\\field(arena cells + step) != Printer\\field\\atom
                            return: 0
                        step := step + 1U
                    if: Interpreter\\state_slot_to_int\\computed(state slot) != Interpreter\\flows\\next
                        return: 0
                    return: state\\answer\\type
''')
lay('''                unchosen :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state other)
                if: unchosen = 0
''','''                # two written numbers, of which one at least has a fraction: the value stays a written one, as open as it was, and the place that takes it gives it its TYPE
                if: Printer\\arena_place\\field(arena chosen) = Printer\\field\\literal && Printer\\arena_place\\field(arena other) = Printer\\field\\literal
                    of_other :int Interpreter\\state_slot_to_int\\computed(state other)
                    if: of_other != Interpreter\\flows\\next
                        return: of_other
                    open_other :int (cast: (int) (state\\answer\\type = 0 && state\\answer\\floating != 0))
                    of_chosen :int Interpreter\\state_slot_to_int\\computed(state chosen)
                    if: of_chosen != Interpreter\\flows\\next || (open_other != 0 && state\\answer\\type = 0 && state\\answer\\floating != 0)
                        return: of_chosen
                unchosen :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state other)
                if: unchosen = 0
''')
lay('''                asked :@@ Interpreter\\state_slot_word_to_ref_ref\\operand(state query "type")
                if: asked = 0 || Printer\\arena_place\\field(arena asked) != Printer\\field\\atom
                    return: 0
''','''                asked :@@ Interpreter\\state_slot_word_to_ref_ref\\operand(state query "type")
                if: asked = 0
                    return: 0
                if: Printer\\arena_place\\field(arena asked) != Printer\\field\\atom
                    # the TYPE of an expression, which is not evaluated: asked as that of a place of the TYPE is
                    of_expression :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\told(state asked)
                    if: of_expression = 0
                        return: 0
                    if: Types\\item_to_ref_lmx\\numeric(of_expression) = 0
                        return: 0
                    sample :@StaticValue state\\answer
                    Memory\\destination_value_count\\fill(sample 0 sizeof(StaticValue))
                    sample\\state := Static\\states\\known
                    stood_for :@byte Interpreter\\state_type_value_to_ref_byte\\record(state of_expression sample)
                    if: stood_for = 0
                        return: 0
                    its_type :@ (cast: (@) Printer\\arena_value\\head(arena stood_for))
                    its_branch :@KernelLmx 0
                    if: Modifiers\\arena_owner_types_count_found_to_int\\branch(arena base @its_type 1U @its_branch) != Modifiers\\branches\\chosen
                        return: 0
                    return: its_branch
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
