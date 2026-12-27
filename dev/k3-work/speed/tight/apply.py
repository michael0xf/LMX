# speed, 27 December: a `while:` of the program that no piece takes, over a quiet body (no call, no loop, no jump out but `return`), is written as two
# loops, so that the call of Thread\work_to_int\again stands outside the loop that works:
#     while: 1 != 0
#         while: lm_work >= 0 && (CONDITION)
#             lm_work := lm_work - W
#             body
#         if: lm_work >= 0
#             break
#         lm_work := again()
# The flag is read at most one such body later than before. apply.py KERNEL_FOLDER (over 226 with lequal)
import sys
p = sys.argv[1] + "/walk.lm2"; s = open(p, encoding="utf-8", newline="").read()
def edit(a, b):
    global s
    assert s.count(a) == 1, (a[:90], s.count(a))
    s = s.replace(a, b)

# the question
edit("""            # 1 where the loop `slot` may run in pieces; state\\wanted and state\\found are the names of its counter and of its bound then
""", """            # 1 where the statement runs on inside its loop: what rests, a `return` of what rests, an if/elif/else of such; no bare atom (break, redo, a call),
            # no call and no loop
            quiet:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\atom
                    return: 0
                if: field = Printer\\field\\group || field = Printer\\field\\frame
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    said :int 0
                    if: field = Printer\\field\\frame && name != 0
                        if: Printer\\arena_name_word\\equals(arena name "while") != 0
                            return: 0
                        if: Printer\\arena_name_word\\equals(arena name "if") != 0 || Printer\\arena_name_word\\equals(arena name "elif") != 0
                            said := 1
                        if: Printer\\arena_name_word\\equals(arena name "else") != 0
                            said := 2
                        if: Printer\\arena_name_word\\equals(arena name "return") != 0
                            said := 3
                    if: field = Printer\\field\\group || said != 0
                        if: holder = 0
                            return: 0
                        cells :@@ (cast: (@@) holder\\storage)
                        at :size_t 0U
                        if: said = 1
                            if: length(holder) = 0U || Walk\\state_slot_indent_text_to_int_still\\rests(state cells 0U 0) = 0
                                return: 0
                            at := 1U
                        while: at < length(holder)
                            if: said = 3
                                if: Walk\\state_slot_indent_text_to_int_still\\rests(state cells + at 0U 0) = 0
                                    return: 0
                            else:
                                if: Walk\\state_slot_indent_text_to_int_pieces\\quiet(state cells + at 0U 0) = 0
                                    return: 0
                            at := at + 1U
                        return: 1
                return: Walk\\state_slot_indent_text_to_int_still\\rests(state slot 0U 0)
            # 1 where the loop `slot` is written as two, the call of `again` in the outer one: the program's, the condition and the body quiet
            tight:
                arena :@KernelArena state\\arena
                if: Walk\\state_to_int\\system_method(state) != 0 && (state\\protos = 0 || Unit\\state_node_to_int\\selected(state state\\method) = 0)
                    return: 0
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(body) < 2U
                    return: 0
                cells :@@ (cast: (@@) body\\storage)
                if: Walk\\state_slot_indent_text_to_int_still\\rests(state cells 0U 0) = 0
                    return: 0
                at :size_t 1U
                while: at < length(body)
                    if: Walk\\state_slot_indent_text_to_int_pieces\\quiet(state cells + at 0U 0) = 0
                        return: 0
                    at := at + 1U
                return: 1
            # 1 where the loop `slot` may run in pieces; state\\wanted and state\\found are the names of its counter and of its bound then
""")

# `polled` in three: declared, charged, asked
start = s.index("            polled:\n                arena :@KernelArena state\\arena\n                # sys.translate is told of no system")
end = s.index("            statement:\n", start)
old = s[start:end]
cut_weight = old.index("                weight :size_t Walk\\arena_slot_to_size_t\\weight(arena slot)\n")
cut_if = old.index('                LowerOut\\text_count_to_int\\spaces(text indent)\n                LowerOut\\text_word_to_int\\add(text "if: lm_work < 0\\n")\n')
cut_again = old.index("                again :@KernelLmx"); cut_heads = old.index("                if: state\\heads = 0\n")
head = old[:cut_again] + old[cut_heads:cut_weight]
declared = head.replace("            polled:\n", "            declared:\n") + "                return: 0\n"
charged = "            charged:\n                arena :@KernelArena state\\arena\n" + old[cut_weight:cut_if] + "                return: 0\n"
tail = old[cut_if:]
asked = ("""            asked:
                arena :@KernelArena state\\arena
""" + old[cut_again:cut_heads] + """                LowerOut\\text_count_to_int\\spaces(text indent)
""" + tail[tail.index('                LowerOut\\text_word_to_int\\add(text "lm_work := ")\n'):])
assert asked.rstrip().endswith("return: 0")
polled = old[:cut_again] + """                if: Walk\\state_slot_indent_text_to_int\\declared(state slot indent text) != 0
                    return: 2
                Walk\\state_slot_indent_text_to_int\\charged(state slot indent text)
                LowerOut\\text_count_to_int\\spaces(text indent)
                LowerOut\\text_word_to_int\\add(text "if: lm_work < 0\\n")
                return: Walk\\state_slot_indent_text_to_int\\asked(state slot indent + 4U text)
"""
s = s[:start] + declared + charged + asked + polled + s[end:]

# the loop
edit("""                    LowerOut\\text_count_to_int\\spaces(text indent)
                    LowerOut\\text_lmx_to_int\\add(text name)
                    LowerOut\\text_word_to_int\\add(text ": ")
                    state\\list := body
                    state\\index := 0U
                    condition :int Walk\\state_slot_indent_text_to_int\\expression(state inner indent text)
                    if: condition != 0
                        return: condition
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
""", """                    tight :int 0
                    if: said = Builder\\cells\\word_while
                        asked_counter :@KernelLmx state\\wanted
                        asked_bound :@KernelLmx state\\found
                        if: Walk\\state_slot_indent_text_to_int_pieces\\counted(state slot 0U 0) = 0
                            tight := Walk\\state_slot_indent_text_to_int_pieces\\tight(state slot 0U 0)
                        state\\wanted := asked_counter
                        state\\found := asked_bound
                    LowerOut\\text_count_to_int\\spaces(text indent)
                    if: tight != 0
                        LowerOut\\text_word_to_int\\add(text "while: 1 != 0\\n")
                        LowerOut\\text_count_to_int\\spaces(text indent + 4U)
                        LowerOut\\text_word_to_int\\add(text "while: lm_work >= 0 && (")
                    else:
                        LowerOut\\text_lmx_to_int\\add(text name)
                        LowerOut\\text_word_to_int\\add(text ": ")
                    state\\list := body
                    state\\index := 0U
                    condition :int Walk\\state_slot_indent_text_to_int\\expression(state inner indent text)
                    if: condition != 0
                        return: condition
                    if: tight != 0
                        LowerOut\\text_char_to_int\\put(text ')')
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
""")
edit("""                        else:
                            polled :int Walk\\state_slot_indent_text_to_int\\polled(state slot indent + 4U text)
                            if: polled != 0
                                return: polled
""", """                        else:
                            if: tight != 0
                                if: Walk\\state_slot_indent_text_to_int\\declared(state slot indent text) != 0
                                    return: 2
                                Walk\\state_slot_indent_text_to_int\\charged(state slot indent + 8U text)
                            else:
                                polled :int Walk\\state_slot_indent_text_to_int\\polled(state slot indent + 4U text)
                                if: polled != 0
                                    return: polled
""")
edit("""                    if: said = Builder\\cells\\word_while && in_pieces != 0
                        deeper := 8U
""", """                    if: said = Builder\\cells\\word_while && (in_pieces != 0 || tight != 0)
                        deeper := 8U
""")
edit("""                    if: said = Builder\\cells\\word_while
                        Walk\\state_slot_indent_text_to_int_still\\closed(state slot 0U 0)
""", """                    if: tight != 0
                        LowerOut\\text_count_to_int\\spaces(text indent + 4U)
                        LowerOut\\text_word_to_int\\add(text "if: lm_work >= 0\\n")
                        LowerOut\\text_count_to_int\\spaces(text indent + 8U)
                        LowerOut\\text_word_to_int\\add(text "break\\n")
                        if: Walk\\state_slot_indent_text_to_int\\asked(state slot indent + 4U text) != 0
                            return: 2
                    if: said = Builder\\cells\\word_while
                        Walk\\state_slot_indent_text_to_int_still\\closed(state slot 0U 0)
""")
open(p, "w", encoding="utf-8", newline="").write(s)
print("ok")
