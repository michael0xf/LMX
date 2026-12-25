# apply.py KERNELFOLDER: a sign behind a sign that awaits its operand is a prefix, whatever the two are. reader.lm2; over 72a6c2f31 (reader.lm2 is the same in the files of 203). FIRST STEP of README.md, not for a kernel yet: the records that pin the refusals are not changed
import sys,os
p=os.path.join(sys.argv[1],'reader.lm2'); t=open(p,encoding='utf-8').read()
# the two branches that named a pair of signs, `\\\\` and `\\@`
i=t.index("                        # a backslash directly after a backslash is an empty step"); j=t.index("                        use := 0\n                        if: behind != 0 && ahead != 0\n",i)
t=t[:i]+t[j:]
o='''                    # infix needs a left operand (grammar 3.2): after an opening bracket'''
assert t.count(o)==1
t=t.replace(o,'''                    # behind a sign that awaits its operand the operand begins: a sign that adjoins what follows it is a prefix there
                    if: ops\\waiting != 0 && ahead != 0
                        use := 1
'''+o)
def lay(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:90]); t=t.replace(o,n)
# a `\` that touches nothing behind it: a value wherever an operand is awaited, behind any sign, and not behind `@` alone
i=t.index("                        # address is taken (`@\\`); after a waiting backslash it stays E7 (`\\\\`).\n"); i=t.rindex("                        # `parent(\\)`.",0,i); j=t.index("                            state\\at := past\n                            return: Reader\\state_at_past_to_int\\word(state at past)\n",i)
t=t[:i]+r'''                        # `parent(\)`. So it is behind any sign that awaits its operand (`@\`, `-\`); behind a complete operand it is a step that no name follows
                        if: ahead = 0
                            if: behind != 0 && ops\waiting = 0
                                return: Reader\state_code_at_message\refuse(state 207 at "an expression that the rules of the operations refuse")
'''+t[j:]
# an exact name behind a dot is the first member, as a word is (READER-FORMS R8): the scanner reads the word on to the closing backquote; what is left to the dot is its one rule
lay(r'''                        if: at + 1U < stop && text[at + 1U] = '`'
                            return: Reader\state_code_at_message\refuse(state 207 at "an exact name stands glued after a dot")
''','')
# the bytes of an exact member are no marks and no signs of the word
lay(r'''                i :size_t at
                while: i < core && text[i] != '@' && text[i] != '{'
                    i := i + 1U
                # Mix marks''',r'''                i :size_t at
                while: i < core && text[i] != '@' && text[i] != '{'
                    exact :size_t Scan\text_end_index_start_to_size_t\exact_end(text core i)
                    if: exact != 0U
                        i := exact
                    else:
                        i := i + 1U
                # Mix marks''')
# behind a complete operand a sign glued on both sides is a postfix one where the table has that use and another sign follows it: `f++@`, `p++\f`; a word behind it has no boundary, `x++y`
lay(r'''                    # infix needs a left operand (grammar 3.2): after an opening bracket''',r'''                    # behind a complete operand it is a postfix one, whatever sign follows, where the table has that use: a sign of two operands is spaced from both
                    if: behind != 0 && ahead != 0 && ops\waiting = 0 && (text[past] = '@' || Text\value\is_sign(text[past]) != 0)
                        glued :@KernelLmx Names\arena_bytes_count\intern(state\arena text + at size)
                        if: glued != 0 && Operand\arena_name_to_int\suffix(state\arena glued) != 0
                            use := 2
                    # infix needs a left operand (grammar 3.2): after an opening bracket''')
# whether a run of `@` stands behind an operand or behind a sign is told by the operand awaited, not by the byte before it
lay(r'''                    if: Text\value\is_sign(text[at - 1U]) != 0
                        behind := 0
''',r'''                    if: state\open\ops\waiting != 0
                        behind := 0
''')
open(p,'w',encoding='utf-8').write(t); print('reader.lm2 8')
p=os.path.join(sys.argv[1],'scan.lm2'); t=open(p,encoding='utf-8').read()
lay(r'''                    while: i < end_index
                        if: Text\value\is_word_byte(text[i]) != 0 || Scan\text_end_index_start_to_int\inner_dot(text end_index i) != 0
''',r'''                    while: i < end_index
                        # the first member may be an exact name, which ends the word (LMX_grammar, Exact names: a name, whole token)
                        if: text[i] = '.'
                            member :size_t Scan\text_end_index_start_to_size_t\exact_end(text end_index i + 1U)
                            if: member != 0U
                                i := member
                                break
                        if: Text\value\is_word_byte(text[i]) != 0 || Scan\text_end_index_start_to_int\inner_dot(text end_index i) != 0
''')
lay(r'''            # one compact token: a run such as @Model or p\field is split into such pieces
''',r'''            # past the closing backquote of the exact name that opens at start; 0 where none opens there or it does not close before end_index. A doubled backquote belongs to the name
            exact_end:
                if: start >= end_index || text[start] != '`'
                    return: 0U
                i :size_t start + 1U
                while: i < end_index
                    if: text[i] != '`'
                        i := i + 1U
                        continue
                    if: i + 1U < end_index && text[i + 1U] = '`'
                        i := i + 2U
                        continue
                    return: i + 1U
                return: 0U
            # one compact token: a run such as @Model or p\field is split into such pieces
''')
open(p,'w',encoding='utf-8').write(t); print('scan.lm2 2')
