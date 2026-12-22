# READER-FORMS section 12 and the glued @: the edits of reader.lm2
import io
p='dev/k3-work/fifth/kernel-3/kernel/reader.lm2'
s=io.open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
def W(text): return 'return: Reader\\state_code_at_message\\refuse(state 99 %s "form not written yet: ' % text
# 1 a closer left of the opener's level
rep('Reader\\state_code_at_message\\refuse(state 99 first "form not written yet: a closer left of the line its bracket opened on")',
    'Reader\\state_code_at_message\\refuse(state 13 first "bounded form continuation must stay inside the form")')
# 2 an indented or dotted run of = or * is read as signs
rep("""                if: dotted = 0U && indent = 0U
                    return: Reader\\state_run_first_to_int\\fenced_line(state run first)
                """+W('first')+"""a run of = or * that begins an indented or dotted line")
""", """                if: dotted = 0U && indent = 0U
                    return: Reader\\state_run_first_to_int\\fenced_line(state run first)
""")
rep("# a run of three or more = or * that begins a line: at column zero a block text (LMX_grammar 1.4.3: «Both fences start at column zero») or a raw comment that does",
    "# a run of three or more = or * that begins a line: at column zero (elsewhere it is read by the signs) a block text (LMX_grammar 1.4.3: «Both fences start at column zero») or a raw comment that does")
# a mark on a dash fence line closes on that line
rep(W('first')+'a Mix mark that goes on over several lines")', 'return: Reader\\state_code_at_message\\refuse(state 26 first "dash delimiter line must contain only the dash fence, whitespace, or a line comment")', 2)
rep("closes as a fence, and item reads the marks after it as their own fields. A mark that goes on over several lines is not written yet (-2)",
    "closes as a fence, and item reads the marks after it as their own fields. A mark that does not close on the line is refused (-2)")
# 3 the disabled Mix mark `#{a}`
rep("""            if: text[past] = '{'
                """+W('at')+"""a hash glued to what follows")
""", """            # a disabled Mix mark keeps the hash in its name, `#{`: the mark is opened where its { stands
            if: text[past] = '{'
                state\\at := past
                return: 0
""")
rep("""                head := Names\\arena_bytes_count\\intern(state\\arena "{" 1U)
                closing := '}'
""", """                head := Names\\arena_bytes_count\\intern(state\\arena "{" 1U)
                # (the # before it was read by `disabled`, which keeps it in the name)
                if: at > 0U && text[at - 1U] = '#'
                    head := Names\\arena_bytes_count\\intern(state\\arena "#{" 2U)
                closing := '}'
""")
rep("before != ',' && before != ';' && before != '(' && before != '", "before != '#' && before != ',' && before != ';' && before != '(' && before != '") if s.count("before != ',' && before != ';' && before != '(' && before != '")==1 else None
# the comment in a mark that does not close on its line runs to the end of the line; the mark goes on
rep("""                    if: comment_close >= stop
                        """+W('at')+"""a Mix mark that goes on over several lines")
""", "")
# 4 and 5: a colon with no single name before it is an atom; 6 to 9: the computed TYPE
rep('return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a declaration that no single name stands before")', 'return: bare()')
rep('return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a declaration after a value that is no name")', 'return: bare()')
rep("""                    if: runner < stop && (text[runner] = '(' || text[runner] = '[' || text[runner] = ':' || text[runner] = '{' || text[runner] = '\\\\' || text[runner] = '.' || text[runner] = '@')
                        """+W('at')+"""a declaration whose TYPE goes on after its squares in another form")
""", """                    if: runner < stop && text[runner] = '\\\\'
                        return: Reader\\state_code_at_message\\refuse(state 207 runner "an expression that the rules of the operations refuse")
                    if: runner < stop && text[runner] = ':'
                        return: bare()
""")
rep("""            if: at + 1U < stop && text[at + 1U] = '['
                """+W('at')+"""a declaration whose TYPE goes on after its squares in another form")
            if: Scan\\character\\is_word_start_byte(text[at + 1U]) = 0
                """+W('at')+"""a declaration whose TYPE does not begin with a word")
""", """            # a group is a computed TYPE (LMX_grammar :853); what begins no TYPE leaves the colon an atom
            if: at + 1U < stop && text[at + 1U] = '('
                return: computed()
            if: at + 1U >= stop || Scan\\character\\is_word_start_byte(text[at + 1U]) = 0
                return: bare()
""")
rep("""            if: i = past && past < stop && (text[past] = '(' || text[past] = '[')
                return: computed()
            if: i < past || (past < stop && (text[past] = '(' || text[past] = '[' || text[past] = ':' || text[past] = '{'))
                """+W('at')+"""a declaration whose TYPE is not a plain word")
""", """            # an @ behind the word is its dereference, an expression; a Mix mark ends the word and is read after it
            if: i < past && text[i] = '@'
                return: computed()
            past := i
            if: past < stop && (text[past] = '(' || text[past] = '[')
                return: computed()
            if: past < stop && text[past] = ':'
                return: bare()
""")
rep("""                if: j < step
                    """+W('at')+"""a declaration whose TYPE is a path with an @ or a Mix mark in a step")
""", """                if: j < step
                    if: text[j] = '@'
                        return: computed()
                    limit := j
                    break
""")
rep("""            if: limit < stop && (text[limit] = ':' || text[limit] = '{' || text[limit] = '\\\\' || text[limit] = '.' || text[limit] = '@')
                """+W('at')+"""a declaration whose TYPE is a path that goes on in another form")
""", """            if: limit < stop && text[limit] = '\\\\'
                return: Reader\\state_code_at_message\\refuse(state 207 limit "an expression that the rules of the operations refuse")
            if: limit < stop && text[limit] = ':'
                return: bare()
            if: limit < stop && (text[limit] = '.' || text[limit] = '@')
                return: computed()
""")
rep("""            if: past <= base || (past < stop && (text[past] = '(' || text[past] = '[' || text[past] = ':' || text[past] = '{' || text[past] = '\\\\' || text[past] = '.' || text[past] = '@'))
                """+W('at')+"""a declaration whose TYPE is not a plain word")
""", """            if: past <= base
                return: bare()
            if: past < stop && text[past] = '\\\\'
                return: Reader\\state_code_at_message\\refuse(state 207 past "an expression that the rules of the operations refuse")
            if: past < stop && text[past] = ':'
                return: bare()
""")
rep("""        # A colon glued to a word and spaced from the word before it: the single declaration""", """        # the colon that heads no TYPE here is an atom (LMX_grammar :1006); what follows it is read on
        bare:
            state\\at := at + 1U
            return: Reader\\state_at_past_to_int\\word(state at at + 1U)
        # A colon glued to a word and spaced from the word before it: the single declaration""")
# the computed TYPE takes a group at its start and the dereference behind a word or a step
rep("""            end :size_t Reader\\state_at_stop_to_size_t\\name_end(state from stop)
            if: end = from
                return: at
            while: end < stop
                if: text[end] = '(' || text[end] = '['""", """            end :size_t Reader\\state_at_stop_to_size_t\\name_end(state from stop)
            if: end = from && !(from < stop && text[from] = '(')
                return: at
            while: end < stop
                if: text[end] = '@'
                    end := end + 1U
                    continue
                if: text[end] = '(' || text[end] = '['""")
# 6: in a composite head the base word takes what is glued to it
rep("""            named :size_t Reader\\state_at_stop_to_size_t\\path_end(state i stop)
            if: named > i
                base@ := 1U
                if: text[i] = '`'
                    base@ := 2U
                i := named
            return: i
""", """            named :size_t Reader\\state_at_stop_to_size_t\\path_end(state i stop)
            if: named > i
                base@ := 1U
                if: text[i] = '`'
                    base@ := 2U
                # a call, an index or a dereference glued to the base word is one expression with it, `[]int(1)`
                if: named < stop && (text[named] = '(' || text[named] = '[' || text[named] = '@')
                    named := Reader\\state_at_stop_to_size_t\\computed_end(state i stop)
                i := named
            return: i
""")
rep("""            named :size_t Reader\\state_at_stop_to_size_t\\path_end(state at + lead past)
            if: named = at + lead
                return: 0U
            return: named
""", """            named :size_t Reader\\state_at_stop_to_size_t\\computed_end(state at + lead past)
            if: named = at + lead
                return: 0U
            return: named
""")
rep("""                        if: step_at > i && step_at < part_past && text[step_at] = '\\\\'
""", """                        if: step_at > i && step_at < part_past
""")
io.open(p,'w',encoding='utf-8',newline='').write(s)
