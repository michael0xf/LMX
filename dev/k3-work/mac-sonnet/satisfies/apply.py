# apply.py KERNELFOLDER (26 December 2026, mac-sonnet; over kernel 224, a705e6c4e). walk.lm2, interpreter.lm2.
# `satisfies(@a, @b, @Consumer)` where the Consumer holds `test:` forms (LMX_semantics :521-575): the checks run at the call, in their written order, the
# first 0 stops (`&&`). Both roads take one expression, `(1 = 1 && M\first(@a) && M\second(@a))`, read into the graph and computed by the ordinary call.
# A check that reads through its input a field the candidate has not answers 0 without running. A check's read `item\\n` through `item :@` is mac-opus's
# field-read and the five after it (dev/k3-work/texts/), not this folder's.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''        state_node_out_to_int:
            state :@WalkState
''', r'''        # the expression of the checks of a `satisfies` whose Consumer holds `test:` forms, as a graph whose first cell is it; 0 where the form is no such one
        state_holder_to_ref_lmx_checks:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
            built:
                arena :@KernelArena state\arena
                if: Walk\arena_list_to_size_t\operands(arena holder) != 3U
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                candidate_word :@KernelLmx Walk\state_slot_to_ref_lmx_checks\named(state cells)
                model_word :@KernelLmx Walk\state_slot_to_ref_lmx_checks\named(state cells + 1U)
                consumer_word :@KernelLmx Walk\state_slot_to_ref_lmx_checks\named(state cells + 2U)
                if: candidate_word = 0 || model_word = 0 || consumer_word = 0
                    return: 0
                if: Walk\state_slot_to_ref_lmx_addressed\structure(state cells) = 0 || Walk\state_slot_to_ref_lmx_addressed\structure(state cells + 1U) = 0
                    return: 0
                state\named := 0
                consumer :@KernelLmx Walk\state_name_to_ref_lmx\structure(state consumer_word)
                if: consumer = 0
                    return: 0
                text :@LowerText LowerOut\to_ref_text\new()
                if: text = 0
                    return: 0
                found :int 0
                unfit :int 0
                inner :@@ (cast: (@@) consumer\storage)
                # one check is its call alone, so that a check that throws is an ordinary call; more are joined by `&&` behind a `1 = 1`, which keeps a
                # `satisfies` that stands as a statement from being an unused comparison for the C compiler
                checks_count :size_t 0U
                at :size_t 0U
                while: at < length(consumer)
                    one :@KernelLmx Names\arena_slot\lookup(arena inner + at)
                    if: Printer\arena_place\field(arena inner + at) = Printer\field\frame && one != 0 && Printer\arena_name_word\equals(arena one "test") != 0
                        checks_count := checks_count + 1U
                    at := at + 1U
                alone :int (cast: (int) (checks_count = 1U))
                if: alone = 0 && LowerOut\text_word_to_int\add(text "(1 = 1") != 0
                    LowerOut\text_to_int\release(text)
                    return: 0
                at := 0U
                while: at < length(consumer)
                    head :@KernelLmx Names\arena_slot\lookup(arena inner + at)
                    kind :int Printer\arena_place\field(arena inner + at)
                    at := at + 1U
                    if: kind = Printer\field\frame && head != 0 && Printer\arena_name_word\equals(arena head "test") != 0
                        form :@KernelLmx (cast: (@KernelLmx) inner[at - 1U])
                        if: Walk\state_form_to_int_check\written(state form candidate_word Walk\state_slot_to_ref_lmx_addressed\structure(state cells) alone text) != 0
                            unfit := 1
                        found := 1
                    else:
                        if: kind = Printer\field\frame && (head = 0 || Printer\arena_name_word\equals(arena head ":@") = 0)
                            unfit := 1
                root :@KernelLmx 0
                closed :int 0
                if: alone = 0
                    closed := LowerOut\text_word_to_int\add(text ")")
                if: found != 0 && unfit = 0 && closed = 0
                    document :@P0Document Reader\arena_source_count\read(arena (cast: (@char) text\bytes) text\used)
                    if: document != 0
                        if: document\code = 0
                            root := document\root
                        Document\document\close(document)
                    if: root != 0 && (Builder\arena_root\graph(arena root) != 0 || length(root) != 1U)
                        root := 0
                    if: root != 0
                        root\parent := holder
                LowerOut\text_to_int\release(text)
                return: root
        ---
        # the word of an operand written `@name`, 0 for any other
        state_slot_to_ref_lmx_checks:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            named:
                arena :@KernelArena state\arena
                sign :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: Printer\arena_place\field(arena slot) != Printer\field\frame || sign = 0 || Printer\arena_name_word\equals(arena sign "@") = 0
                    return: 0
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(over) != 1U || Printer\arena_place\field(arena (cast: (@@) over\storage)) != Printer\field\atom
                    return: 0
                return: Names\arena_slot\lookup(arena (cast: (@@) over\storage))
        ---
        # one `test: place @check` as a part of the expression: ` && M\check(@candidate)`; 1 where its form is another
        state_form_to_int_check:
            state :@WalkState
            form :@KernelLmx
            candidate :@KernelLmx
            owned :@KernelLmx
            alone :int
            text :@LowerText
            return: int
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) form\storage)
                at :size_t 0U
                while: at < length(form)
                    sign :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\frame && sign != 0 && Printer\arena_name_word\equals(arena sign "@") != 0
                        break
                    at := at + 1U
                if: at >= length(form)
                    return: 1
                over :@KernelLmx (cast: (@KernelLmx) cells[at])
                while: length(over) = 1U && Printer\arena_place\field(arena (cast: (@@) over\storage)) = Printer\field\group
                    over := (cast: (@KernelLmx) ((cast: (@@) over\storage))[0])
                if: length(over) != 1U
                    return: 1
                path :@@ (cast: (@@) over\storage)
                label :@KernelLmx Names\arena_slot\lookup(arena path)
                if: alone = 0 && LowerOut\text_word_to_int\add(text " && ") != 0
                    return: 1
                if: Printer\arena_place\field(arena path) = Printer\field\atom && label != 0
                    if: LowerOut\text_lmx_to_int\add(text label) != 0
                        return: 1
                else:
                    if: Printer\arena_place\field(arena path) != Printer\field\frame || label = 0 || Printer\arena_name_word\equals(arena label "\\") = 0
                        return: 1
                    steps :@KernelLmx (cast: (@KernelLmx) path@)
                    if: length(steps) != 2U
                        return: 1
                    step_cells :@@ (cast: (@@) steps\storage)
                    # «Пригодность структуры для его собственных обращений проверяется до исполнения»: a check that reads through its input a field the
                    # candidate has not answers 0 in its place, without running
                    if: Walk\state_name_to_int_lacks\method(state Names\arena_slot\lookup(arena step_cells) Names\arena_slot\lookup(arena step_cells + 1U) owned) != 0
                        if: LowerOut\text_word_to_int\add(text "1 = 0 && ") != 0
                            return: 1
                    if: LowerOut\text_lmx_to_int\add(text Names\arena_slot\lookup(arena step_cells)) != 0 || LowerOut\text_word_to_int\add(text "\\") != 0 || LowerOut\text_lmx_to_int\add(text Names\arena_slot\lookup(arena step_cells + 1U)) != 0
                        return: 1
                if: LowerOut\text_word_to_int\add(text "(@") != 0 || LowerOut\text_lmx_to_int\add(text candidate) != 0 || LowerOut\text_word_to_int\add(text ")") != 0
                    return: 1
                return: 0
        ---
        # 1 where the method of the module reads through the module's input, its first `:@` member, a field the Structure has not
        state_name_to_int_lacks:
            state :@WalkState
            module_word :@KernelLmx
            method_word :@KernelLmx
            owned :@KernelLmx
            return: int
            method:
                arena :@KernelArena state\arena
                state\named := 0
                module :@KernelLmx Walk\state_name_to_ref_lmx\structure(state module_word)
                if: module = 0 || owned = 0 || method_word = 0
                    return: 0
                inner :@@ (cast: (@@) module\storage)
                first :@KernelLmx 0
                body :@KernelLmx 0
                at :size_t 0U
                while: at < length(module)
                    kind :int Printer\arena_place\field(arena inner + at)
                    label :@KernelLmx Names\arena_slot\lookup(arena inner + at)
                    if: first = 0 && label != 0 && (kind = Printer\field\declaration || kind = Printer\field\record)
                        of_first :@KernelLmx Walk\state_formal_to_ref_lmx\declared(state inner + at)
                        if: of_first = Types\arena_to_ref_lmx\pointer(arena) || of_first = Types\arena_to_ref_lmx\lmx_pointer(arena)
                            first := label
                    if: label = method_word && Records\value\type_of((cast: (@byte) (inner[at]))) = Types\arena_to_ref_lmx\structure(arena)
                        body := (cast: (@KernelLmx) inner[at])
                    at := at + 1U
                if: first = 0 || body = 0
                    return: 0
                return: Walk\state_level_to_int_lacks\lacked(state body first owned)
        ---
        state_level_to_int_lacks:
            state :@WalkState
            level :@KernelLmx
            first :@KernelLmx
            owned :@KernelLmx
            return: int
            lacked:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) level\storage)
                at :size_t 0U
                while: at < length(level)
                    slot :@@ cells + at
                    kind :int Printer\arena_place\field(arena slot)
                    label :@KernelLmx Names\arena_slot\lookup(arena slot)
                    at := at + 1U
                    if: kind = Printer\field\frame && label != 0 && Printer\arena_name_word\equals(arena label "\\") != 0
                        steps :@KernelLmx (cast: (@KernelLmx) slot@)
                        step_cells :@@ (cast: (@@) steps\storage)
                        if: length(steps) > 1U && Names\arena_slot\lookup(arena step_cells) = first
                            wanted :@KernelLmx Names\arena_slot\lookup(arena step_cells + 1U)
                            members :@@ (cast: (@@) owned\storage)
                            seen :int 0
                            each :size_t 0U
                            while: each < length(owned)
                                if: Names\arena_slot\lookup(arena members + each) = wanted
                                    seen := 1
                                each := each + 1U
                            if: seen = 0
                                return: 1
                    if: slot@ != 0 && (kind = Printer\field\frame || kind = Printer\field\group || kind = Printer\field\square)
                        if: Walk\state_level_to_int_lacks\lacked(state (cast: (@KernelLmx) slot@) first owned) != 0
                            return: 1
                return: 0
        ---
        state_node_out_to_int:
            state :@WalkState
''')
lay('walk.lm2', '''                if: Printer\\arena_name_word\\equals(arena name "satisfies") != 0 && Walk\\state_name_to_ref_lmx\\structure(state name) = 0
                    answered :int Walk\\state_holder_to_int_satisfies\\asked(state holder)
''', '''                if: Printer\\arena_name_word\\equals(arena name "satisfies") != 0 && Walk\\state_name_to_ref_lmx\\structure(state name) = 0
                    checks :@KernelLmx Walk\\state_holder_to_ref_lmx_checks\\built(state holder)
                    if: checks != 0
                        # where the `satisfies` is the whole of the value, its one check is the whole of it too: a check that can fail is then tested after
                        # the statement, as any call that is a whole value is
                        if: state\\fault_value = slot
                            state\\fault_value := (cast: (@@) checks\\storage)
                        return: Walk\\state_slot_text_to_int\\node(state (cast: (@@) checks\\storage) text)
                    answered :int Walk\\state_holder_to_int_satisfies\\asked(state holder)
''')
lay('interpreter.lm2', '''                        return: Interpreter\\flows\\memory
                    answered :int Walk\\state_holder_to_int_satisfies\\asked(asking holder)
''', '''                        return: Interpreter\\flows\\memory
                    checks :@KernelLmx Walk\\state_holder_to_ref_lmx_checks\\built(asking holder)
                    if: checks != 0
                        return: Interpreter\\state_slot_to_int\\computed(state (cast: (@@) checks\\storage))
                    answered :int Walk\\state_holder_to_int_satisfies\\asked(asking holder)
''')
print('satisfies checks laid')
