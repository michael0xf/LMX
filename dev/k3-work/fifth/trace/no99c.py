# the branches that say 99 beyond section 12: each gets a refusal or a reading the Reader already has
import io,re
p='dev/k3-work/fifth/kernel-3/kernel/reader.lm2'
s=io.open(p,encoding='utf-8',newline='').read()
def old(text): return 'return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: %s")' % text
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
B='return: Reader\\state_code_at_message\\refuse(state '
# a quoted text glued behind a closer or a dot has no field boundary, as `a[1]b` has none
rep(old('a quoted text glued to what is before it'), B+'18 at "missing separator")')
rep(old('a quoted text glued after a dot'), B+'18 at "missing separator")')
# a dot that opens a bracket is the atom; a dot glued behind anything else joins no name and member
rep("                    "+old('a dot that no word holds')+"\n", """                    # a dot that opens a bracket is the atom as a spaced one is; glued behind anything else it joins no name and no member
                    if: at > 0U && (text[at - 1U] = '(' || text[at - 1U] = '[' || text[at - 1U] = '{')
                        state\\at := at + 1U
                        return: Reader\\state_at_past_to_int\\word(state at at + 1U)
                    """+B+"""207 at "a dot joins a name and its first member only")
""")
rep("""                if: text[at] = '%'
                    """+old('a percent sign')+"""
                if: text[at] = '#'
                    """+old('a hash glued to what follows')+"""
""", "")
# a @ or a Mix mark inside a word, with more behind it: what follows a dereference has no field boundary
rep(old('a word with an @ or a Mix mark inside it'), B+'18 i + 1U "missing separator")', 2)
rep("""            if: number != 0 && Literal\\text_count\\literal(buffer have) = 0
                """+old('a number with a Mix mark inside it that is no number whole')+"""
""", "")
rep("""            number :int Scan\\text_end_index_start_to_int\\number_at(buffer have 0U)
""", "")
rep(old('a sign of no width'), B+'6 at "unexpected character in field list")', 2)
rep(old('a question mark or a colon glued to what is next to it'), 'return: Reader\\state_at_past_to_int\\separating(state at at + 1U)')
a=s.index('refuse(state 99 at "form not written yet: a TYPE path that is no single expression")') if 'refuse(state 99 at "form not written yet: a TYPE path that is no single expression")' in s else s.index('refuse(state 99 at "form not written yet: a TYPE path that is no single expression"')
s=s.replace('refuse(state 99 at "form not written yet: a TYPE path that is no single expression")','refuse(state 207 at "an expression that the rules of the operations refuse")')
io.open(p,'w',encoding='utf-8',newline='').write(s)
