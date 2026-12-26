#!/usr/bin/env python3
# A declaration whose initial value holds its own name reads the place that was visible before it (LMX_semantics :904-918; finding 9 of cloud-fable-1). In C the new
# declarator already hides that place (`int v = v + 1;` in a block reads the new one), so the value goes into a place of its own first. usage: python3 -I apply_selfinit.py TREE
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)

rep('''                LowerOut\\text_count_to_int\\spaces(text indent)
                Walk\\state_name_text_to_int\\declared(state declared_name text)
                LowerOut\\text_word_to_int\\add(text " :")
''', '''                LowerOut\\text_count_to_int\\spaces(text indent)
                # a value that holds the declared name reads the place that was visible before (LMX_semantics :904), which in C the new declarator hides
                first_kept :size_t 0U
                if: body_cells = 3U && Walk\\state_slot_name_to_int\\asked_otherwise(state inner + 2U declared_name) != 0
                    state\\array_serial := state\\array_serial + 1U
                    first_kept := state\\array_serial
                    if: LowerOut\\text_word_to_int\\add(text "lm_first") != 0 || LowerOut\\text_number_to_int\\write(text first_kept) != 0
                        return: 2
                else:
                    Walk\\state_name_text_to_int\\declared(state declared_name text)
                LowerOut\\text_word_to_int\\add(text " :")
                type_from :size_t text\\used
                type_to :size_t text\\used
''')
rep('''                if: body_cells = 3U
                    LowerOut\\text_char_to_int\\put(text ' ')
                    closes :int Walk\\state_into_value_text_to_int\\opening(state receiving_declared inner + 2U text declared_name 0)
''', '''                type_to := text\\used
                if: body_cells = 3U
                    LowerOut\\text_char_to_int\\put(text ' ')
                    closes :int Walk\\state_into_value_text_to_int\\opening(state receiving_declared inner + 2U text declared_name 0)
''')
rep('''                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                    return: 2
                return: 0
        ---
        state_head_text_to_int:
''', '''                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                    return: 2
                if: first_kept != 0U
                    # the name is declared now, of the same TYPE as written above, with the value kept
                    kind_said :@LowerText LowerOut\\to_ref_text\\new()
                    if: kind_said = 0 || LowerOut\\text_bytes_count_to_int\\add(kind_said text\\bytes + type_from type_to - type_from) != 0
                        return: 2
                    LowerOut\\text_count_to_int\\spaces(text indent)
                    if: Walk\\state_name_text_to_int\\declared(state declared_name text) != 0 || LowerOut\\text_word_to_int\\add(text " :") != 0 || LowerOut\\text_bytes_count_to_int\\add(text kind_said\\bytes kind_said\\used) != 0
                        return: 2
                    LowerOut\\text_to_int\\release(kind_said)
                    if: LowerOut\\text_word_to_int\\add(text " lm_first") != 0 || LowerOut\\text_number_to_int\\write(text first_kept) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                return: 0
        ---
        state_head_text_to_int:
''')
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied selfinit")
