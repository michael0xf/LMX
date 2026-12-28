# apply_marks.py KERNELFOLDER (over 230): a Mix mark after the value of a declaration goes beside the declaration, as a trailing comment and a surplus value do (WALK-NOTES
# section 84: a declaration takes one value, what follows is the next value of the same list; LMX_grammar: an ordinary consumer may skip Mix nodes). Inside the
# declaration it made `name :T v {mark}` no record at all, so that no consumer read its value (s3215/01a). Before a sign of an operation a mark stays where it was
import io, sys
p = sys.argv[1] + "/reader.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)
sub('''                if: list\\kind != Reader\\kind\\body || list\\declared = 0 || list\\line != state\\line || at = 0U || list\\ops\\last = 0 || list\\ops\\waiting != 0
                    return: 0
                if: Text\\value\\is_horizontal_space(state\\text[at - 1U]) = 0
                    return: 0
                c :char state\\text[at]
''', '''                if: list\\kind != Reader\\kind\\body || list\\declared = 0 || list\\line != state\\line || at = 0U || list\\ops\\last = 0 || list\\ops\\waiting != 0
                    return: 0
                # a Mix mark is no value: what stands behind the marks says whether the declaration has ended. With nothing after them on the line, or with another value,
                # it has: they go beside it; before a sign of an operation they stay where they are
                next :size_t at
                if: state\\text[at] = '{'
                    while: next < stop && (Text\\value\\is_horizontal_space(state\\text[next]) != 0 || state\\text[next] = '{')
                        if: state\\text[next] = '{'
                            closed :size_t Scan\\text_end_index_start_to_size_t\\mark_end(state\\text stop next)
                            if: closed = 0U
                                return: 1
                            next := closed
                        else:
                            next := next + 1U
                    if: next >= stop || Text\\value\\is_line_break(state\\text[next]) != 0 || Scan\\text_end_index_start_to_int\\comment_at(state\\text stop next) != 0
                        return: 1
                else:
                    if: Text\\value\\is_horizontal_space(state\\text[at - 1U]) = 0
                        return: 0
                c :char state\\text[next]
''')
sub('''                if: c = '-' && at + 1U < stop && Text\\value\\is_decimal_digit(state\\text[at + 1U]) != 0
                    return: 1
                if: Scan\\character\\is_word_start_byte(c) = 0
                    return: 0
                past :size_t Scan\\text_end_index_start_to_size_t\\scan_compact_atom_piece(state\\text stop at)
                if: past <= at
                    return: 0
                key :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena state\\text + at past - at)
''', '''                if: c = '-' && next + 1U < stop && Text\\value\\is_decimal_digit(state\\text[next + 1U]) != 0
                    return: 1
                if: Scan\\character\\is_word_start_byte(c) = 0
                    return: 0
                past :size_t Scan\\text_end_index_start_to_size_t\\scan_compact_atom_piece(state\\text stop next)
                if: past <= next
                    return: 0
                key :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena state\\text + next past - next)
''')
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
# A mark that stays inside a declaration (between the TYPE and the value, or before a sign) leaves no record of a value yet: the refusal says so (fable_pc, 28 December;
# taking the first cell that is no mark as the value is the next slice)
def mend(name, pairs):
    path = sys.argv[1] + "/" + name
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
told = "the field is a declaration with a Mix mark inside it: write the mark before the declaration or behind its whole value"
walk = [("""        # the same asked of the declaration's Structure: its cells are the colon, the TYPE and what was written after it
        state_node_to_ref_char_unfit:
""", """        # 1 where the declaration holds a Mix mark among its parts: no record is made of it, and no value of it is taken yet
        state_node_to_int_marked:
            state :@WalkState
            declared :@KernelLmx
            return: int
            within:
                arena :@KernelArena state\\arena
                if: declared = 0 || Records\\value\\type_of((cast: (@byte) declared)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) declared\\storage)
                at :size_t 0U
                while: at < length(declared)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    if: field = Printer\\field\\mark || field = Printer\\field\\string_mark
                        return: 1
                    at := at + 1U
                return: 0
        ---
        # the same asked of the declaration's Structure: its cells are the colon, the TYPE and what was written after it
        state_node_to_ref_char_unfit:
""")]
for held, pad in (("met\\cell", "                    "), ("leaf", "                    ")):
    name = "refused_field" if held == "met\\cell" else "refused_leaf"
    before = pad + "if: %s != 0\n" % name + pad + "    return: Walk\\state_rule_to_int\\refuse(state %s)\n" % name + pad + "return: Walk\\state_form_to_int\\note(state \"the field is a declaration that is not one record\" 0)\n"
    place = held if held == "leaf" else "marked_at"
    first = "" if held == "leaf" else pad + "marked_at :@@ met\\cell\n"
    after = pad + "if: %s != 0\n" % name + pad + "    return: Walk\\state_rule_to_int\\refuse(state %s)\n" % name + first + pad + "if: Walk\\state_node_to_int_marked\\within(state (cast: (@KernelLmx) %s@)) != 0\n" % place + pad + "    return: Walk\\state_form_to_int\\note(state \"%s\" 0)\n" % told + pad + "return: Walk\\state_form_to_int\\note(state \"the field is a declaration that is not one record\" 0)\n"
    walk.append((before, after))
mend("walk.lm2", walk)
mend("interpreter.lm2", [("""                        Interpreter\\state_rule_to_int\\refuse(state "a named block of several expressions in an operation is not interpreted yet")
""", """                        if: unfit_walking != 0 && Walk\\state_node_to_int_marked\\within(unfit_walking within) != 0
                            Interpreter\\state_rule_to_int\\refuse(state "a declaration with a Mix mark inside it is not interpreted yet: write the mark before the declaration or behind its whole value")
                            return: 0
                        Interpreter\\state_rule_to_int\\refuse(state "a named block of several expressions in an operation is not interpreted yet")
""")])
print("ok a mark after the value of a declaration goes beside it; one that stays inside is told")
