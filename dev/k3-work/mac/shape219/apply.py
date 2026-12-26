# A cast of a string with braces (`(cast: (@char) "{}")`) (mac, 25 December 2026). apply.py KERNELFOLDER. The Reader lays a Mix mark of a string literal as a
# third cell of the cast; a mark is a superstructure and no operand
import sys
def edit(p, old, new):
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == 1, (p, old[:70], s.count(old))
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
folder = sys.argv[1]
edit(folder + '/walk.lm2', '''                operands :@@ (cast: (@@) holder\\storage)
                if: length(holder) != 2U
                    return: Walk\\state_form_to_int\\note(state "cast" "A cast of this form is not written yet.")
''', '''                operands :@@ (cast: (@@) holder\\storage)
                if: length(holder) < 2U
                    return: Walk\\state_form_to_int\\note(state "cast" "A cast of this form is not written yet.")
                # a Mix mark of a string (`"{}"`) stands behind the value: it is no operand
                behind_at :size_t 2U
                while: behind_at < length(holder)
                    behind :int Printer\\arena_place\\field(arena operands + behind_at)
                    if: behind != Printer\\field\\string_mark && behind != Printer\\field\\comment
                        return: Walk\\state_form_to_int\\note(state "cast" "A cast of this form is not written yet.")
                    behind_at := behind_at + 1U
''')
edit(folder + '/interpreter.lm2', '''                cells :@@ (cast: (@@) holder\\storage)
                if: length(holder) != 2U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a cast of this form is not interpreted yet")
''', '''                cells :@@ (cast: (@@) holder\\storage)
                if: length(holder) < 2U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a cast of this form is not interpreted yet")
                # a Mix mark of a string (`"{}"`) stands behind the value: it is no operand
                behind_at :size_t 2U
                while: behind_at < length(holder)
                    behind :int Printer\\arena_place\\field(arena cells + behind_at)
                    if: behind != Printer\\field\\string_mark && behind != Printer\\field\\comment
                        return: Interpreter\\state_rule_to_int\\refuse(state "a cast of this form is not interpreted yet")
                    behind_at := behind_at + 1U
''')
