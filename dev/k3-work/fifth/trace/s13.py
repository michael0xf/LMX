# READER-FORMS section 13, the turn of `char@: x`, the last 99 branches
import io
def rd(p): return io.open(p,encoding='utf-8',newline='').read()
def wr(p,s): io.open(p,'w',encoding='utf-8',newline='').write(s)
p='dev/k3-work/fifth/kernel-3/kernel/writer.lm2'
s=rd(p)
a="""            if: shape = 1 && (row\\uses & Operand\\uses\\infix) = 0
                return: 0
"""
assert s.count(a)==1
s=s.replace(a,"""            # (a sign that heads a Frame of another count, `*: 1 : 0`, is written as the head it is)
            if: shape = 1 && ((row\\uses & Operand\\uses\\infix) = 0 || length(node) != 2U)
                return: 0
""")
wr(p,s)
p='dev/k3-work/fifth/kernel-3/kernel/reader.lm2'
s=rd(p)
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# a sign with a colon right after it heads a Frame in a square too
rep("!= '=')) && state\\open\\square = 0 && Reader\\state_at_to_int\\field_start(state at) != 0", "!= '=')) && Reader\\state_at_to_int\\field_start(state at) != 0")
# the result of a suffix is no head: `char@: x` is var@ of char, the atom `:`, x
rep("""                # what stands before a colon is the head, complete (LMX_grammar :345, :1446 «The parser takes as a head whatever its syntax does not forbid»): `char@: x`
                if: past < stop && text[past] = ':' && (past + 1U >= stop || (text[past + 1U] != ':' && text[past + 1U] != '=')) && state\\open\\square != 1
                    return: Reader\\state_at_past_to_int\\headed(state at past)
""", """                # (the result of a suffix is no head, so a colon behind it is an atom, LMX_grammar :1006: `char@: x`)
""")
# a group with a group glued is the head of that Frame: at a field start
rep("""                if: shut_at + 1U < stop && state\\text[shut_at + 1U] = ':' && (shut_at + 2U >= stop || (state\\text[shut_at + 2U] != ':' && state\\text[shut_at + 2U] != '='))
                    return: Reader\\state_at_past_to_int\\headed(state at shut_at + 1U)
""", """                if: shut_at + 1U < stop && state\\text[shut_at + 1U] = ':' && (shut_at + 2U >= stop || (state\\text[shut_at + 2U] != ':' && state\\text[shut_at + 2U] != '='))
                    return: Reader\\state_at_past_to_int\\headed(state at shut_at + 1U)
                # «A nonempty bounded group can also be a complete head» (:497): with a group glued behind it, it is that Frame's head, `(a + b)(1)`
                if: shut_at + 1U < stop && shut_at > at + 1U && state\\text[shut_at + 1U] = '('
                    return: Reader\\state_at_past_to_int\\grouped_head(state at shut_at + 1U)
""")
rep("""                    if: groups > 0U && chain_end < stop && text[chain_end] = '('
                        return: Reader\\state_code_at_message\\refuse(state 99 chain_end "form not written yet: a group after a counted group of a TYPE head")
""", """                    # a group behind a head that has its group is the body of the Frame that the whole head heads, `[](2)(3)(4)`
                    if: groups > 0U && chain_end < stop && text[chain_end] = '('
                        return: Reader\\state_at_past_to_int\\grouped_head(state at chain_end)
""")
# a word with its indexes and a group glued is the head
rep("""                if: indexed < stop && text[indexed] = ':' && (indexed + 1U >= stop || (text[indexed + 1U] != ':' && text[indexed + 1U] != '='))
                    return: Reader\\state_at_past_to_int\\headed(state at indexed)
            if: next = '(' || next = '['""", """                if: indexed < stop && text[indexed] = ':' && (indexed + 1U >= stop || (text[indexed + 1U] != ':' && text[indexed + 1U] != '='))
                    return: Reader\\state_at_past_to_int\\headed(state at indexed)
                if: indexed < stop && text[indexed] = '('
                    return: Reader\\state_at_past_to_int\\grouped_head(state at indexed)
            if: next = '(' || next = '['""")
rep("""        # a counted step of a path with its call or its colon at `past`: the composite""", """        # the head from `at` with a group glued at `past`: a Frame of the complete head, the group its body (LMX_grammar :345, :497)
        grouped_head:
            made :@KernelLmx Reader\\state_at_past_colon_to_ref_lmx\\parts(state at past 0)
            if: made = 0
                return: 1
            list :@ReadList Reader\\state_kind_head_level_to_ref_list\\push(state Reader\\kind\\bracket made state\\column_count)
            if: list = 0
                return: 1
            list\\closer := ')'
            list\\opened := past
            state\\at := past + 1U
            return: 0
        # a counted step of a path with its call or its colon at `past`: the composite""")
# the disabled composite head `#[](3)x`
rep("""            if: text[past] = '['
                return: Reader\\state_at_past_to_int\\bracketed(state at past)
            if: text[past] != '(' && text[past] != ':'""", """            if: text[past] = '['
                # a disabled composite head, `#[](3)x: 1`
                size_t: squares := 0U, marks := 0U, groups := 0U, base := 0U
                chained :size_t Reader\\state_at_stop_squares_marks_groups_base_to_size_t\\chain(state past stop @squares @marks @groups @base)
                if: chained > past && groups > 0U && chained < stop && text[chained] = ':' && (chained + 1U >= stop || (text[chained + 1U] != ':' && text[chained + 1U] != '='))
                    return: Reader\\state_at_past_to_int\\headed(state at chained)
                return: Reader\\state_at_past_to_int\\bracketed(state at past)
            if: text[past] != '(' && text[past] != ':'""")
rep("""            if: text[at] = '#'
                if: at + 1U < past && text[at + 1U] = '('
                    return: at + 1U""", """            if: text[at] = '#'
                if: at + 1U < past && (text[at + 1U] = '(' || text[at + 1U] = '[')
                    return: at + 1U""")
# a call and its result are no heads: a group glued behind them has no field boundary
rep('return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a bracket glued to what is no word")',
    'return: Reader\\state_code_at_message\\refuse(state 18 at "missing separator")')
rep('return: Reader\\state_code_at_message\\refuse(state 99 item_at "form not written yet: a mark with level dots and no item after them")',
    'return: Reader\\state_code_at_message\\refuse(state 6 item_at "unexpected character in field list")')
# a quoted text is a base: the computed TYPE takes it, and a square is a step of a path
rep("""            if: at + 1U < stop && text[at + 1U] = '('
                return: computed()
""", """            if: at + 1U < stop && (text[at + 1U] = '(' || text[at + 1U] = '"' || text[at + 1U] = '\\'' || text[at + 1U] = '`' || (text[at + 1U] = 'L' && Scan\\text_end_index_start_to_int\\starts_c_prefixed_quote(text stop at + 1U) != 0))
                return: computed()
""")
rep("""            end :size_t Reader\\state_at_stop_to_size_t\\name_end(state from stop)
            if: end = from && !(from < stop && text[from] = '(')
                return: at
""", """            end :size_t Reader\\state_at_stop_to_size_t\\name_end(state from stop)
            if: from < stop && (text[from] = '"' || text[from] = '\\'' || text[from] = '`' || (text[from] = 'L' && Scan\\text_end_index_start_to_int\\starts_c_prefixed_quote(text stop from) != 0))
                open :size_t from
                if: text[from] = 'L'
                    open := from + 1U
                end := Reader\\state_at_stop_to_size_t\\quoted_end(state open stop)
                if: end <= open
                    return: at
            if: end = from && !(from < stop && text[from] = '(')
                return: at
""")
rep("""                if: text[end] != '\\\\'
                    break
                step :size_t""", """                if: text[end] != '\\\\'
                    break
                if: end + 1U < stop && text[end + 1U] = '['
                    end := end + 1U
                    continue
                step :size_t""")
rep("""            while: limit < stop && text[limit] = '\\\\' && limit + 1U < stop && Scan\\character\\is_word_start_byte(text[limit + 1U]) != 0
""", """            while: limit < stop && text[limit] = '\\\\' && limit + 1U < stop && (Scan\\character\\is_word_start_byte(text[limit + 1U]) != 0 || text[limit + 1U] = '[')
                if: text[limit + 1U] = '['
                    stepped :size_t Reader\\state_at_stop_to_size_t\\closer(state limit + 1U stop)
                    if: stepped >= stop
                        break
                    limit := stepped + 1U
                    continue
""")
rep("""# What it does not write yet it REFUSES AS SUCH (code 99, "form not written yet") and never reads wrongly: the gate is `wrong = 0`.""",
    """# What the rules refuse it refuses with its code and place, and it never reads wrongly: the gate is `wrong = 0`.""") if s.count("""# What it does not write yet it REFUSES AS SUCH (code 99, "form not written yet") and never reads wrongly: the gate is `wrong = 0`.""")==1 else None
wr(p,s)
