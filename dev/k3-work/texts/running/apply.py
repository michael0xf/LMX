#!/usr/bin/env python3
"""The check of `running` in the loops of the program, slice 2 (texts, 23 December 2026), laid over a kernel folder that holds slice 1.
    apply.py <kernel folder to read where the other has no such file> <kernel folder to write>"""
import os, sys
src, out = sys.argv[1:3]
def lay(name, prs):
    p = os.path.join(out, name)
    t = open(p if os.path.exists(p) else os.path.join(src, name), encoding='utf-8', newline='').read()
    for o, n in prs:
        assert t.count(o) == 1, (name, t.count(o), o[:90])
        t = t.replace(o, n)
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print(name, len(prs))

lay('layout.lm2', [(
"            pages :@KernelPages\n",
"            pages :@KernelPages\n"
"            # how many cells of the root of the program compiled in this arena, from the first, are the system's: what `components` of its recipe gave (kernel/tool.lm2). 0: nobody told it, and no\n"
"            # loop carries the check of `running`\n"
"            system_end :size_t\n")])

lay('thread.lm2', [
("        item_landing_to_int:\n",
"""        # the numbers of the check of `running` in a loop of the program (kernel/walk.lm2): how much work a method does between two reads of the flag, and what a loop inside a loop weighs
        # beside its own operations. An operation weighs 1. To be measured
        poll:
            work :int 10000
            nested :int 8
        item_landing_to_int:
"""),
("        item_value_to_int:\n            item :@KernelLmx\n            value :int\n",
"""        work_to_int:
            return: int
            # the budget of a method is spent: the flag of the current Thread is read once. While it runs, the budget is full again; a Thread asked to stop leaves its turn here, by the way of
            # sys.endturn. Between the operations of the program every record of the system is whole: so the check stands in the loops of the program and never in the system's own
            again:
                fields :@ThreadFields item_to_ref_ThreadFields\\fields(Thread\\ref_lmx\\current())
                if: fields = 0 || (fields\\landing)@ = 0 || Memory\\flag\\load(fields\\running) != 0
                    return: poll\\work
                Thread\\turn_to_int\\end()
                return: 0
        item_value_to_int:
            item :@KernelLmx
            value :int
"""),
])

lay('walk.lm2', [
("                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0\n                        return: 2\n                    at :size_t 1U\n                    while: at < length(body)\n                        state\\list := body\n",
"""                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                    if: said = Builder\\cells\\word_while
                        polled :int Walk\\state_slot_indent_text_to_int\\polled(state slot indent + 4U text)
                        if: polled != 0
                            return: polled
                    at :size_t 1U
                    while: at < length(body)
                        state\\list := body
"""),
("            statement:\n                # A `test:` AMONG THE STATEMENTS",
"""            # the head of the body of a loop: the turn is taken from the budget of the method, and where the budget is spent the flag of the Thread is read
            # (Thread\\work_to_int\\again). Only in a loop of the program: a loop of the system goes over things that are counted, and a stop in it would leave a record half written
            polled:
                arena :@KernelArena state\\arena
                if: Walk\\state_to_int\\system_method(state) != 0
                    return: 0
                again :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "work_to_int" "again")
                if: again = 0
                    return: Walk\\state_form_to_int\\note(state "the check of running: the tree has no Thread\\\\work_to_int\\\\again")
                if: state\\heads = 0
                    state\\heads := LowerOut\\to_ref_text\\new()
                if: state\\heads = 0
                    return: 2
                # one budget for the loops of the method, declared at its head
                line :@char "    lm_work :int "
                size :size_t Memory\\text\\measure(line)
                seen :int 0
                at :size_t 0U
                while: seen = 0 && at + size <= state\\heads\\used
                    if: Memory\\left_right_count\\compare(state\\heads\\bytes + at line size) = 0
                        seen := 1
                    at := at + 1U
                if: seen = 0
                    if: LowerOut\\text_word_to_int\\add(state\\heads line) != 0 || LowerOut\\text_number_to_int\\write(state\\heads (cast: (size_t) Thread\\poll\\work)) != 0 || LowerOut\\text_char_to_int\\put(state\\heads '\\n') != 0
                        return: 2
                weight :size_t Walk\\arena_slot_to_size_t\\weight(arena slot)
                if: weight > (cast: (size_t) Thread\\poll\\work)
                    weight := (cast: (size_t) Thread\\poll\\work)
                LowerOut\\text_count_to_int\\spaces(text indent)
                LowerOut\\text_word_to_int\\add(text "lm_work := lm_work - ")
                LowerOut\\text_number_to_int\\write(text weight)
                LowerOut\\text_char_to_int\\put(text '\\n')
                LowerOut\\text_count_to_int\\spaces(text indent)
                LowerOut\\text_word_to_int\\add(text "if: lm_work < 0\\n")
                LowerOut\\text_count_to_int\\spaces(text indent + 4U)
                LowerOut\\text_word_to_int\\add(text "lm_work := ")
                callee :@KernelLmx state\\callee
                state\\callee := again
                written :int Walk\\state_slot_text_to_int\\named_path(state 0 text)
                state\\callee := callee
                if: written != 0 || LowerOut\\text_word_to_int\\add(text "()\\n") != 0
                    return: 2
                return: 0
            statement:
                # A `test:` AMONG THE STATEMENTS"""),
("            # the row of the methods looked into has room for one more:",
"""            # 1 where the method whose text is written is the system's: its cell of the root is one of those that `components` gave (KernelArena system_end), or
            # nobody told where that is. The code of the root is the program's
            system_method:
                if: state\\arena\\system_end = 0U
                    return: 1
                top :@KernelLmx state\\method
                if: top = 0 || top\\parent = 0
                    return: 0
                while: top\\parent\\parent != 0
                    top := top\\parent
                root :@KernelLmx top\\parent
                cells :@@ (cast: (@@) root\\storage)
                at :size_t 0U
                while: at < state\\arena\\system_end && at < length(root)
                    if: (cast: (@byte) cells[at]) = (cast: (@byte) top)
                        return: 1
                    at := at + 1U
                return: 0
            # the row of the methods looked into has room for one more:"""),
("        # an array that grows with its count: a new one of wanted bytes",
"""        arena_slot_to_size_t:
            arena :@KernelArena
            slot :@@
            return: size_t
            # what a turn of the loop at slot weighs: every operation, call or group under it counts 1, a loop inside it more (Thread poll nested)
            weight:
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square && field != Printer\\field\\declaration && field != Printer\\field\\depth
                    return: 0U
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0
                    return: 0U
                cells :@@ (cast: (@@) holder\\storage)
                total :size_t 1U
                at :size_t 0U
                while: at < length(holder)
                    total := total + Walk\\arena_slot_to_size_t\\weight(arena cells + at)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) "while") != 0
                        total := total + (cast: (size_t) Thread\\poll\\nested)
                    at := at + 1U
                return: total
        ---
        # an array that grows with its count: a new one of wanted bytes"""),
])

lay('tool.lm2', [
("            components :@KernelLmx\n            @char: sources_folder program_path\n",
"            components :@KernelLmx\n            folders :@KernelLmx\n            @char: sources_folder program_path\n"),
("                count :size_t 0U\n                at :size_t 0U\n                # a request without components may name no folder at all: its program file alone\n                while: components != 0 && at < length(components)\n"
"                    gathered :int Tool\\folder_name_text_index\\sources(sources_folder, Names\\arena_slot\\lookup(listed, (cast: (@@) components\\storage) + at), whole, index)\n"
"                    if: gathered != 0\n                        return: gathered\n                    at := at + 1U\n"
"                refusal :@P0Document 0\n                root :@KernelLmx onto\n                if: onto = 0\n                    root := L1Graph\\arena_bytes_count_refusal\\read(arena whole\\bytes whole\\used @refusal)\n                else:\n"
"                    # the graph is there already: the text continues it, cell for cell as one text read whole (Builder\\arena_root_bytes_count_refusal\\continued)\n"
"                    if: whole\\used != 0U && Builder\\arena_root_bytes_count_refusal\\continued(arena onto whole\\bytes whole\\used @refusal settled_out) = 1\n                        return: 3\n"
"                if: root = 0 && refusal = 0\n                    return: 3\n                if: refusal != 0\n",
"""                count :size_t 0U
                refusal :@P0Document 0
                root :@KernelLmx onto
                # `components` is what the system of the product is made of, however many folders the kernel is laid out in, and it is read first, as one text; where the graph is there already,
                # its cells are the system: they are this tool's own. `program` names the folders of the program, and they continue the root, cell for cell as one text read whole
                # (Builder\\arena_root_bytes_count_refusal\\continued). Where the system ends is kept with the arena (KernelArena system_end): the loops of what comes after it carry the check
                # of `running` (kernel/walk.lm2)
                part :int 0
                while: part < 2
                    named :@KernelLmx components
                    if: part = 1
                        arena\\system_end := 0U
                        if: root != 0
                            arena\\system_end := length(root)
                        named := folders
                    part := part + 1
                    started :size_t whole\\used
                    at :size_t 0U
                    # a request without folders names its program file alone
                    while: named != 0 && at < length(named)
                        gathered :int Tool\\folder_name_text_index\\sources(sources_folder, Names\\arena_slot\\lookup(listed, (cast: (@@) named\\storage) + at), whole, index)
                        if: gathered != 0
                            return: gathered
                        at := at + 1U
                    if: root = 0
                        root := L1Graph\\arena_bytes_count_refusal\\read(arena whole\\bytes + started whole\\used - started @refusal)
                    else:
                        settled_part :size_t 0U
                        if: whole\\used != started && Builder\\arena_root_bytes_count_refusal\\continued(arena root whole\\bytes + started whole\\used - started @refusal @settled_part) = 1
                            return: 3
                        settled_out@ := settled_out@ + settled_part
                    if: root = 0 && refusal = 0
                        return: 3
                    if: refusal = 0
                        continue
                    # the line of the refusal is told in the one text, as the index of the files counts
                    counted :size_t 0U
                    while: counted < started
                        if: whole\\bytes[counted] = '\\n'
                            refusal\\line := refusal\\line + 1U
                        counted := counted + 1U
"""),
("read(home arena components sources_folder program_path whole index 0 @settled","read(home arena components folders sources_folder program_path whole index 0 @settled"),
("read(home arena folders sources_folder program_path whole index onto @settled","read(home arena 0 folders sources_folder program_path whole index onto @settled"),
])
