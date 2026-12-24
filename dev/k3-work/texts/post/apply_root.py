# apply_root.py WALKFILE: THE STATEMENTS OF A ROOT (24 December). Three faults of one kind, a look by a name where there is no name: (1) the first `if:`, `:=`, `while:` … of a root was taken for the declaration of a Structure so named and left out
# without a word; (2) two assignments in a root were «the name is declared more than once» for every method that assigns; (4) a bare `return` gave an exit by chance; (3) an Array declared in a root was passed over with the comments of the file, which are Arrays of characters
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:90]); t=t.replace(o,n)
# (1) the statement
a=t.index("                    declared_cell :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state state\\method name)\n                    # a path (`Probe\\run()`) is a call")
e="                    if: state\\named = 1 && declared_cell = body && Printer\\arena_name_word\\equals(arena name \"\\\\\") = 0 && dotted_line = 0\n                        return: 0\n"; assert t.count(e)==1
b=t.index(e)+len(e); assert a<b
t=t[:a]+r"""                    if: Walk\state_holder_name_body_to_int\declares(state state\method name body) != 0
                        return: 0
"""+t[b:]
r("        state_holder_name_to_ref_lmx:\n",r"""        arena_name_to_int:
            arena :@KernelArena
            name :@KernelLmx
            return: int
            # whether the name that a block bears heads a statement and is no name of a Structure: a word of the language (`if:`, `post:`), or a sign (`:=`, `+=`, and the one of a path, `Probe\run()`), alone or beside the word that stands for its operand (`var++`, `var@`)
            heads_statement:
                if: name = 0 || Printer\arena_name\composite(arena name) != 0
                    return: 0
                if: length(name) = 0U
                    return: 0
                letters :@char (cast: (@char) name\storage)
                if: Scan\character\is_word_start_byte(letters[0]) = 0
                    return: 1
                at :size_t 1U
                while: at < length(name)
                    if: letters[at] != '.' && Text\value\is_word_byte(letters[at]) = 0
                        return: 1
                    at := at + 1U
                return: Walk\lmx_text_to_int\among(name "if else while break continue until for each return throws throw catch post cast sizeof")
        ---
        state_holder_name_body_to_int:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            body :@KernelLmx
            return: int
            # whether the block `Name:` among the statements of a root declares a Structure, and so is no statement: the only one of its name at this level. A name with a dot between two words (`K.member`) is a path: that nothing names is
            # refused where it is called
            declares:
                arena :@KernelArena state\arena
                if: name = 0 || body = 0 || Printer\arena_name\composite(arena name) != 0 || Walk\arena_name_to_int\heads_statement(arena name) != 0
                    return: 0
                letters :@char (cast: (@char) name\storage)
                at :size_t 1U
                while: at + 1U < length(name)
                    if: letters[at] = '.' && Text\value\is_word_byte(letters[at - 1U]) != 0 && Scan\character\is_word_start_byte(letters[at + 1U]) != 0
                        return: 0
                    at := at + 1U
                found :@KernelLmx Walk\state_holder_name_to_ref_lmx\level(state holder name)
                return: (cast: (int) (state\named = 1 && found = body))
        ---
        state_holder_name_to_ref_lmx:
""")
# (2) the look at the level of the root
i=t.index("        state_holder_name_to_ref_lmx:\n"); o="                state\\named := 0\n                state\\twice := 0\n"; j=t.index(o,i); assert j-i<1500,(j-i)
t=t[:j]+o+r"""                # a statement of the root is not found by the word or the sign that heads it
                if: state\r0 != 0 && holder = state\code_root && Walk\arena_name_to_int\heads_statement(arena name) != 0
                    return: 0
"""+t[j+len(o):]
# (4) a bare `return` in the root ends the program; R0 answers an int to its entry
r("""                    if: name != 0 && Walk\\lmx_text_to_int\\among(name "break continue return") != 0
                        LowerOut\\text_count_to_int\\spaces(text indent)
                        LowerOut\\text_lmx_to_int\\add(text name)
""".replace("\\\\","\\"),"""                    if: name != 0 && Walk\\lmx_text_to_int\\among(name "break continue return") != 0
                        LowerOut\\text_count_to_int\\spaces(text indent)
                        LowerOut\\text_lmx_to_int\\add(text name)
                        if: state\\r0 != 0 && state\\method = state\\code_root && Walk\\lmx_text_to_int\\among(name "return") != 0
                            LowerOut\\text_word_to_int\\add(text ": 0")
""".replace("\\\\","\\"))
# (3) an Array of the root, and the look for a local that is read before it has a value
r(r"state\method = state\code_root && WalkText\arena_slot_array_to_int\array(arena slot) != 0",r"state\method = state\code_root && name = 0 && WalkText\arena_slot_array_to_int\array(arena slot) != 0")
r(r"""                            declared_here :@KernelLmx Walk\state_holder_name_to_ref_lmx\level(state state\method label)
                            if: declares_fields != 0 && state\named = 1 && declared_here = holder
                                return: 0
""",r"""                            if: state\r0 != 0 && state\method = state\code_root
                                if: Walk\state_holder_name_body_to_int\declares(state state\method label holder) != 0
                                    return: 0
                            else:
                                declared_here :@KernelLmx Walk\state_holder_name_to_ref_lmx\level(state state\method label)
                                if: declares_fields != 0 && state\named = 1 && declared_here = holder
                                    return: 0
""")
open(p,'w',encoding='utf-8').write(t); print('laid')
