"""A colon that heads nothing and closes no question mark is an atom (LMX_grammar :1006; a number is never a head, V12); a surplus colon inside a conditional stays refused. A second dot after indentation is an atom too (:433)."""
import io
K = 'dev/k3-work/fifth/kernel-3/kernel/'


def patch(name, pairs):
    p = K + name + '.lm2'
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b, n in pairs:
        if s.count(a) != n:
            raise SystemExit('%s: %d of %r' % (name, s.count(a), a[:100]))
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


patch('operations', [("""        # the step of a path goes on the path the last operand is""", """        # 1 where the place the reading stands at is inside a conditional
        conditional:
            above :@KernelLmx list\\waiting
            if: above = 0
                above := list\\holder
            while: above != 0
                if: Operations\\list_node_to_int\\usage(list above) = 4
                    return: 1
                above := above\\parent
            return: 0
        # the step of a path goes on the path the last operand is""", 1)])

patch('reader', [
    ("""                    # in a free square a colon that closes no question mark is the separator, an atom (LMX_grammar 5.2)
                    if: outcome = 5 && state\\open\\kind = Reader\\kind\\bracket && state\\open\\closer = ']'
""", """                    # a colon that closes no question mark heads nothing and is the separator, an atom (LMX_grammar :1006, 5.2); after a conditional it is one too many
                    # (TERNARY_AND_SLICES :43)
                    if: outcome = 5 && Operations\\list_to_int\\conditional(ops) = 0
""", 1),
    ("""                if: number != 0
                    if: state\\open\\square = 0
                        return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a number that heads a Frame")
""", """                if: number != 0
                    if: state\\open\\square = 0
                        return: Reader\\state_at_past_to_int\\unheaded(state at past)
""", 1),
    ("""                if: number != 0
                    return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a number that heads a Frame")
""", """                if: number != 0
                    state\\text := buffer
                    number_made :int Reader\\state_at_past_to_int\\word(state 0U have)
                    state\\text := text
                    if: number_made != 0
                        return: number_made
                    return: Reader\\state_at_past_to_int\\separating(state past past + 1U)
""", 1),
    ("""    state_at_to_int:
        state :@ReadState
        at :size_t""", """    state_at_to_int:
        state :@ReadState
        at :size_t""", 1),
    ("""                    if: before < at && (before = 0U || text[before - 1U] != '.') && (""", """                    if: before < at && (""", 1),
])

p = K + 'reader.lm2'
s = io.open(p, encoding='utf-8', newline='').read()
a = s.index("        # One written word, as a field of the list on top")
s = s[:a] + """        # a number is never a head (LMX_grammar :1006): the number is a field and the colon after it is the next one
        unheaded:
            made :int Reader\\state_at_past_to_int\\word(state at past)
            if: made != 0
                return: made
            return: Reader\\state_at_past_to_int\\separating(state past past + 1U)
        # the colon from at to past, an atom; where a question mark waits it is the conditional's and may not be glued
        separating:
            if: state\\open\\ops\\ask_count != 0U
                return: Reader\\state_code_at_message\\refuse(state 207 at "a question mark needs its own colon, both spaced")
            made :int Reader\\state_at_past_to_int\\word(state at past)
            if: made = 0
                state\\at := past
            return: made
""" + s[a:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)

patch('reader', [('                    if: Reader\\text_index_stop_to_int\\left_operand(text at stop) != 0 && ops\\last != 0 && ops\\waiting = 0\n', '                    # (a colon that heads nothing is an operand itself: it is the last one read, where the text alone would take it for an opener)\n                    if: (Reader\\text_index_stop_to_int\\left_operand(text at stop) != 0 || Reader\\state_at_to_int\\after_colon(state at) != 0) && ops\\last != 0 && ops\\waiting = 0\n', 1), ('        followed:\n            # 1 where a field', "        after_colon:\n            # 1 where the nearest byte before `at`, spaces apart, is a colon\n            k :size_t at\n            while: k > 0U && Text\\value\\is_horizontal_space(state\\text[k - 1U]) != 0\n                k := k - 1U\n            return: (cast: (int) (k > 0U && state\\text[k - 1U] = ':'))\n        followed:\n            # 1 where a field", 1)])
