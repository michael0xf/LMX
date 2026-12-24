# apply.py KERNELFOLDER: a block of declarations under a pointer TYPE of more than one level, `@@: a := x`, `@@int: p := y`, in the interpreter. interpreter.lm2; over ../index
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''        state_block_to_ref_lmx:
            state :@InterpreterState
''','''        # how many levels a head of signs alone raises: 1 for `@`, 2 for `@@`; 0 for any other word
        word_to_size_t:
            word :@KernelLmx
            return: size_t
            raised:
                if: word = 0
                    return: 0U
                at :size_t 0U
                while: at < length(word)
                    if: ((cast: (@char) word\\storage))[at] != '@'
                        return: 0U
                    at := at + 1U
                return: length(word)
        ---
        state_block_to_ref_lmx:
            state :@InterpreterState
''')
i=t.index('            body:\n                arena :@KernelArena state\\arena\n                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame\n'); j=t.index('        # THE DATA OF THE GROUP OF THE METHOD',i); s=t[i:j]
o='if: Printer\\arena_name_word\\equals(arena word "@") != 0'; assert s.count(o)==2,s.count(o)
s=s.replace(o,'if: Interpreter\\word_to_size_t\\raised(word) != 0U')
o='''                        return: Types\\arena_to_ref_lmx\\pointer(arena)
'''; assert s.count(o)==1
s=s.replace(o,'''                        if: Interpreter\\word_to_size_t\\raised(word) = 1U
                            return: Types\\arena_to_ref_lmx\\pointer(arena)
                        return: Interpreter\\state_word_to_ref_lmx\\typed(state word)
''')
o='return: Builder\\arena_type_count\\pointers(arena pointee 1U 0)'; assert s.count(o)==1
s=s.replace(o,'return: Builder\\arena_type_count\\pointers(arena pointee Interpreter\\word_to_size_t\\raised(word) 0)')
t=t[:i]+s+t[j:]; k+=1
i=t.index('            # a block headed by a TYPE, `int: a := 0, b`'); j=t.index('                cells :@@',i); s=t[i:j]
o='if: Printer\\arena_name_word\\equals(arena word "@") != 0'; assert s.count(o)==1
t=t[:i]+s.replace(o,'if: Interpreter\\word_to_size_t\\raised(word) != 0U')+t[j:]; k+=1
lay('''                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                if: what = Builder\\cells\\declaration
''','''                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                # a head of two signs and more over a block, `@@:` and `@@int:`
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Interpreter\\word_to_size_t\\raised(Names\\arena_slot\\lookup(arena slot)) > 1U
                    return: blocked()
                if: what = Builder\\cells\\declaration
''')
# `@@int:` is `@` over `@` over the Frame of the TYPE
i=t.index('            body:\n                arena :@KernelArena state\\arena\n                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame\n'); j=t.index('        # THE DATA OF THE GROUP OF THE METHOD',i); s=t[i:j]
o="""                    if: untyped() != 0
                        return: holder
"""; assert s.count(o)==1
s=s.replace(o,o+"""                    deeper :@@ (cast: (@@) holder\\storage)
                    if: length(holder) = 1U && Interpreter\\word_to_size_t\\raised(Names\\arena_slot\\lookup(arena deeper)) != 0U
                        return: Interpreter\\state_block_to_ref_lmx\\body(state deeper)
""")
o="""                    if: under != 0
                        pointee := Interpreter\\state_word_to_ref_lmx\\typed(state under)
"""; assert s.count(o)==1
s=s.replace(o,"""                    if: under != 0 && Interpreter\\word_to_size_t\\raised(under) != 0U
                        pointee := Interpreter\\state_block_to_ref_lmx\\kind(state (cast: (@@) holder\\storage))
                    else:
                        if: under != 0
                            pointee := Interpreter\\state_word_to_ref_lmx\\typed(state under)
""")
t=t[:i]+s+t[j:]; k+=1
# the marks that stand beside a text with braces are no part of a declaration
lay("""                    if: head = 0 || (length(holder) != 3U && length(holder) != 2U)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a declaration of this form is not interpreted yet")
""","""                    # where a text has braces, the reader's marks of them stand behind it (Printer field): they are no part of the declaration
                    parts :size_t length(holder)
                    while: parts > 2U
                        last_as :int Printer\\arena_place\\field(arena (cast: (@@) holder\\storage) + parts - 1U)
                        if: last_as != Printer\\field\\comment && last_as != Printer\\field\\skip && last_as != Printer\\field\\mark && last_as != Printer\\field\\string_mark
                            break
                        parts := parts - 1U
                    if: head = 0 || (parts != 3U && parts != 2U)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a declaration of this form is not interpreted yet")
""")
lay("""                    # two cells are the colon and the TYPE: a place with no value
                    if: length(holder) = 2U
""","""                    # two cells are the colon and the TYPE: a place with no value
                    if: parts = 2U
""")
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
