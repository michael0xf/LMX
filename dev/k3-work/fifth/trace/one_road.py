"""One road for what stands glued behind an operand, a word or a quoted text (LMX_grammar :1442-1446, :501, :240, :1398-1404)."""
import io

p = 'dev/k3-work/fifth/kernel-3/kernel/reader.lm2'
s = io.open(p, encoding='utf-8', newline='').read()


def rep(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit('%d of %r' % (s.count(a), a[:110]))
    s = s.replace(a, b)


def cut(first, last, new):
    """replace from the line that holds `first` up to (not including) the line that holds `last`"""
    global s
    if s.count(first) != 1:
        raise SystemExit('%d of %r' % (s.count(first), first[:110]))
    a = s.rindex('\n', 0, s.index(first)) + 1
    b = s.index(last, a)
    b = s.rindex('\n', 0, b) + 1
    s = s[:a] + new + s[b:]


def atom_then_suffix(indent, at_past, past, stop):
    return indent + 'return: Reader\\state_at_stop_past_spelled_to_int\\suffixed(state at %s %s 0)\n' % (stop, past)


# the triple-quoted text
cut('                # the marks of the text are those of its value, whatever lines it stands on (LMX_grammar 2.8.3); a quoted text glued to what follows it',
    '            past :size_t open + 1U\n',
    """                # the marks of the text are those of its value, whatever lines it stands on (LMX_grammar 2.8.3); what stands glued behind it is read as behind a word
                went :int Reader\\state_at_stop_past_spelled_to_int\\operand(state at closing_stop after Names\\arena_bytes_count\\intern(state\\arena text + at after - at))
                if: went != 2
                    return: went
                if: Reader\\state_quoted_value_to_int\\triple(state at after run quote) != 0
                    return: 1
                state\\at := after
                return: Reader\\state_at_stop_past_spelled_to_int\\suffixed(state at closing_stop after 0)
""")

# the text of one line and the exact name
cut('            # a quoted text heads a Frame by its colon, or a call by its bracket, as a word does (its spelling, quotes included, is the name); the printer',
    '        # One piece of the line: a word or a number is an atom;',
    """            # a quoted text is an operand as a word is, its spelling with the quotes being its name
            went :int Reader\\state_at_stop_past_spelled_to_int\\operand(state at stop past Names\\arena_bytes_count\\intern(state\\arena text + at past - at))
            if: went != 2
                return: went
            state\\at := past
            if: Reader\\state_at_past_to_int\\word(state at past) != 0
                return: 1
            # the marks of a string follow its atom (grammar 2.8.3)
            if: quote = '"' && Reader\\state_at_past_to_int\\marks(state at past) != 0
                return: 1
            return: Reader\\state_at_stop_past_spelled_to_int\\suffixed(state at stop past 0)
""")

# the spliced text
cut('            # before its colon a spliced text heads a Frame as any quoted text does',
    '            end :size_t state\\end\n            state\\text := whole\n',
    """            # what stands glued behind it is read as behind a word; its name is the text without its splices
            went :int Reader\\state_at_stop_past_spelled_to_int\\operand(state at closing_stop after Names\\arena_bytes_count\\intern(state\\arena whole token))
            if: went != 2
                return: went
""")
rep("""            state\\end := end
            state\\at := after
            return: made
""", """            state\\end := end
            state\\at := after
            if: made != 0
                return: made
            return: Reader\\state_at_stop_past_spelled_to_int\\suffixed(state at closing_stop after 0)
""")

# the exact name over lines
cut('            if: after < closing_stop && text[after] = \'(\'\n                return: Reader\\state_at_past_to_int\\bracketed(state at after)\n            if: after < closing_stop && text[after] = \':\' && (after + 1U >= closing_stop || (text[after + 1U] != \':\' && text[after + 1U] != \'=\')) && state\\open\\square != 1\n                head :@KernelLmx',
    '        # A quoted text on the line: a string or a character of the C form',
    """            went :int Reader\\state_at_stop_past_spelled_to_int\\operand(state at closing_stop after Names\\arena_bytes_count\\intern(state\\arena text + at after - at))
            if: went != 2
                return: went
            state\\at := after
            if: Reader\\state_at_past_to_int\\word(state at after) != 0
                return: 1
            return: Reader\\state_at_stop_past_spelled_to_int\\suffixed(state at closing_stop after 0)
""")

# the word takes the same road
cut("            # a word and its indexes with a colon glued behind them are the complete head of a Frame (LMX_grammar :343-345",
    "            if: past < stop && text[past] = ':' && (past + 1U >= stop || (text[past + 1U] != ':' && text[past + 1U] != '='))\n                if: number != 0",
    """            if: number = 0
                went :int Reader\\state_at_stop_past_spelled_to_int\\operand(state at stop past Names\\arena_bytes_count\\intern(state\\arena text + at past - at))
                if: went != 2
                    return: went
""")
cut("                if: state\\open\\square != 1\n                    parent :int state\\open\\square",
    "                # in an operation square no word heads a Frame: the word and the colon after it are atoms",
    "")

# the one road
rep("""    state_quoted_value_to_int:
""", """    state_at_stop_past_spelled_to_int:
        state :@ReadState
        size_t: at stop past
        spelled :@KernelLmx
        return: int
        # what stands glued behind the operand [at, past), a word or a quoted text alike, named `spelled` (LMX_grammar :1442-1446, a quoted text is a head_base): a ( a
        # call, a [ an index (:501) or, with a colon behind the brackets, the complete head (:343-345), a colon a head; a word or a quote has no boundary there (:240,
        # :1398-1404). 2 where nothing heads and the caller puts the atom
        operand:
            text :@char state\\text
            if: spelled = 0
                return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
            if: past >= stop
                return: 2
            next :char text[past]
            if: next = '"' || next = '\\'' || next = '`' || (next != '@' && Text\\value\\is_word_byte(next) != 0)
                return: Reader\\state_code_at_message\\refuse(state 18 past "missing separator")
            if: next = '[' && state\\open\\ops\\ask_count = 0U && !(state\\open\\kind = Reader\\kind\\bracket && state\\open\\closer = ']')
                indexed :size_t Reader\\state_at_stop_to_size_t\\indexes(state past stop)
                if: indexed < stop && text[indexed] = ':' && (indexed + 1U >= stop || (text[indexed + 1U] != ':' && text[indexed + 1U] != '='))
                    return: Reader\\state_at_past_to_int\\headed(state at indexed)
            if: next = '(' || next = '['
                head :@KernelLmx spelled
                if: next = '['
                    size :size_t length(spelled)
                    named :@char (cast: (@char) Arena\\arena_count_alignment\\allocate(state\\scratch size + 1U 1U))
                    if: named = 0
                        return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                    Memory\\destination_source_count\\copy(named (cast: (@char) spelled\\storage) size)
                    named[size] := '['
                    head := Names\\arena_bytes_count\\intern(state\\arena named size + 1U)
                    if: head = 0
                        return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                list :@ReadList Reader\\state_kind_head_level_to_ref_list\\push(state Reader\\kind\\bracket head state\\column_count)
                if: list = 0
                    return: 1
                if: next = '('
                    list\\closer := ')'
                else:
                    list\\closer := ']'
                    list\\square := 2
                list\\opened := past
                state\\at := past + 1U
                return: 0
            # in an operation square nothing heads a Frame: the operand and the colon are atoms
            if: next = ':' && (past + 1U >= stop || (text[past + 1U] != ':' && text[past + 1U] != '=')) && state\\open\\square != 1
                parent :int state\\open\\square
                if: Reader\\state_kind_head_level_to_ref_list\\push(state Reader\\kind\\body spelled state\\open\\level + 1U) = 0
                    return: 1
                state\\open\\square := parent
                state\\at := past + 1U
                return: 0
            return: 2
        # the atom stands: a @ glued behind it is its suffix operation
        suffixed:
            text :@char state\\text
            behind :size_t past
            while: behind < stop && text[behind] = '@'
                behind := behind + 1U
            if: behind = past
                return: 0
            if: behind < stop && (text[behind] = '(' || text[behind] = '[' || text[behind] = ':')
                return: Reader\\state_code_at_message\\refuse(state 99 past "form not written yet: a dereference glued before a bracket or a colon")
            state\\at := behind
            return: Reader\\state_at_past_to_int\\suffixes(state past behind)
    ---
    state_quoted_value_to_int:
""")

# the head of parts may begin with a quoted text
rep("""            named :size_t Reader\\state_at_stop_to_size_t\\path_end(state at + lead past)""", """            if: text[at] = '"' || text[at] = '\\'' || text[at] = '`'
                quoted_past :size_t Reader\\state_at_stop_to_size_t\\quoted_end(state at past)
                if: quoted_past > at
                    return: quoted_past
                return: 0U
            named :size_t Reader\\state_at_stop_to_size_t\\path_end(state at + lead past)""")

# the four with no boundary are one refusal
rep('return: Reader\\state_code_at_message\\refuse(state 6 at + 1U "unexpected character in field list")', 'return: Reader\\state_code_at_message\\refuse(state 18 at + 1U "missing separator")')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
