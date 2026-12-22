# the index of a dereferenced item, the glued @, the Mix mark inside a word
import io
def rd(p): return io.open(p,encoding='utf-8',newline='').read()
def wr(p,s): io.open(p,'w',encoding='utf-8',newline='').write(s)
p='dev/k3-work/fifth/kernel-3/kernel/operations.lm2'
s=rd(p)
a="""        # a question mark: the condition is the last operand"""
assert s.count(a)==1
s=s.replace(a,"""        # the last operand is taken back and its place waits again, for the index of it that begins (`p@[1]`); 0 where there is none
        take:
            if: list\\last = 0 || list\\waiting != 0
                return: 0
            value :@ list\\last
            if: list\\holder = 0
                list\\root_count := list\\root_count - 1U
            else:
                list\\waiting := list\\holder
                list\\slot := list\\index
            list\\last := 0
            return: value
"""+a)
wr(p,s)
p='dev/k3-work/fifth/kernel-3/kernel/reader.lm2'
s=rd(p)
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
rep("before != '{' && before != '}' && before != ':' && before != '@' && Text\\value\\is_si", "before != '{' && before != '}' && before != ':' && before != '@' && before != '#' && Text\\value\\is_si")
# the glued @: behind a sign it is a prefix; behind an operand a suffix, and a word behind it has no boundary
a=s.index("            if: behind != 0 && ahead != 0\n                # a word glued behind the postfix has no boundary there")
b=s.index("            if: behind = 0 && ahead = 0\n                state\\at := after\n",a)
s=s[:a]+"""            # behind a sign the run is a prefix, `\\@x`; behind an operand it is its dereference, which no word follows without a boundary, and a [ indexes it
            if: behind != 0 && ahead != 0
                if: Text\\value\\is_sign(text[at - 1U]) != 0
                    behind := 0
                else:
                    if: after < stop && Text\\value\\is_word_byte(text[after]) != 0 && text[after] != '@'
                        return: Reader\\state_code_at_message\\refuse(state 18 after "missing separator")
                    return: Reader\\state_at_past_to_int\\dereferenced(state at after)
"""+s[b:]
# behind a word
rep("""                if: past < stop && (text[past] = '(' || text[past] = '[' || text[past] = ':')
                    return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a dereference glued before a bracket or a colon")
                if: Reader\\state_at_past_to_int\\word(state at core) != 0
                    return: 1
                return: Reader\\state_at_past_to_int\\suffixes(state core past)
""", """                if: Reader\\state_at_past_to_int\\word(state at core) != 0
                    return: 1
                return: Reader\\state_at_past_to_int\\dereferenced(state core past)
""")
rep("""            if: behind < stop && (text[behind] = '(' || text[behind] = '[' || text[behind] = ':')
                return: Reader\\state_code_at_message\\refuse(state 99 past "form not written yet: a dereference glued before a bracket or a colon")
            state\\at := behind
            return: Reader\\state_at_past_to_int\\suffixes(state past behind)
""", """            state\\at := behind
            return: Reader\\state_at_past_to_int\\dereferenced(state past behind)
""")
rep("""                if: past < stop && (text[past] = '(' || text[past] = '[' || text[past] = ':')
                    return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a dereference glued before a bracket or a colon")
                state\\text := buffer
""", """                state\\text := buffer
""")
# the one road of a dereference: the suffixes, and where a bracket is glued behind them, the index of what they made
i=s.index("        suffixes:\n")
rep_at="        suffixes:\n"
s=s[:i]+"""        # the dereference @ of the operand read last; a [ glued behind it begins its index (`p@[1]`, `(p)@[1]`: the head `var[]`, as of any closed item), and a (
        # glued there stands at no field boundary
        dereferenced:
            state\\at := past
            if: past < state\\end && state\\text[past] = '('
                return: Reader\\state_code_at_message\\refuse(state 18 past "missing separator")
            if: Reader\\state_at_past_to_int\\suffixes(state at past) != 0
                return: 1
            if: past >= state\\end || state\\text[past] != '['
                return: 0
            value :@ Operations\\list_to_int\\take(state\\open\\ops)
            head :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena "var[]" 5U)
            if: value = 0 || head = 0
                return: Reader\\state_code_at_message\\refuse(state 207 past "an expression that the rules of the operations refuse")
            list :@ReadList Reader\\state_kind_head_level_to_ref_list\\push(state Reader\\kind\\bracket head state\\column_count)
            if: list = 0
                return: 1
            if: Operations\\list_item_to_int\\value(list\\ops value) != 0
                return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
            list\\closer := ']'
            list\\square := 2
            list\\opened := past
            list\\mark := 1
            state\\at := past + 1U
            return: 0
"""+s[i:]
# the Mix mark inside a word
rep('return: Reader\\state_code_at_message\\refuse(state 99 i "form not written yet: a Mix mark inside a word that does not close")',
    'return: Reader\\state_code_at_message\\refuse(state 31 i "unclosed Mix mark")')
rep("""                code :int document\\code
                Document\\document\\close(document)""", """                code :int document\\code
                column :size_t (cast: (size_t) document\\column)
                Document\\document\\close(document)""")
rep('return: Reader\\state_code_at_message\\refuse(state 99 i "form not written yet: a Mix mark inside a word that the reader cannot read")',
    '# (what the mark holds is refused as it would be alone, at its place in the line)\n                    return: Reader\\state_code_at_message\\refuse(state code from + column - 1U "unmatched closing parenthesis or an unreadable Mix mark")')
wr(p,s)
