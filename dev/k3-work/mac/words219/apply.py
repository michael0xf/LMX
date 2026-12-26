# One apply.py for three things of mac over 219 (25 December 2026): the words of a refused call of a name chosen where the refusal is printed (in place of
# ../words218, whose choice at the question made throws_chain run for minutes), ../shape219 and ../marks220. apply.py KERNELFOLDER
import os, runpy, sys
folder = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
def edit(f, old, new, count=1):
    p = folder + '/' + f
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == count, (f, old[:90], s.count(old))
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))

edit('layout.lm2', '''            form_name :@KernelLmx
''', '''            form_name :@KernelLmx
            # of a refused call of a name, the level the name was asked at: the words are chosen where the refusal is printed (Walk state_group_name_to_ref_char)
            form_group :@KernelLmx
''')
# at the question: the name and the level only, which cost nothing
edit('walk.lm2', '''                    else:
                        return: Walk\\state_form_to_int\\note(state "call_method" "A call of a method reached through a path is not written yet.")
''', '''                    else:
                        state\\wanted := name
                        if: state\\form = 0
                            state\\form_group := group
                        return: Walk\\state_form_to_int\\note(state "call_method" "A call of a method reached through a path is not written yet.")
''')
edit('walk.lm2', '''        state_copy_source_to_int:
            state :@WalkState
''', '''        # the words of a refused call of a name, asked once, where the refusal is printed
        state_group_name_to_ref_char:
            state :@WalkState
            group :@KernelLmx
            name :@KernelLmx
            return: @char
            sentence:
                arena :@KernelArena state\\arena
                # a word of the language that is not written yet, told by its name
                if: Walk\\lmx_text_to_int\\among(name "satisfies partial copy merge retryable retry splice replaceRange call dispatch foldl graph.names hasPrefix hasSuffix optional types names yield apply curry") != 0
                    return: "This word of the language is not written yet."
                # `import:` in CODE and the index of what a call gives are forms that are not written
                if: Walk\\lmx_text_to_int\\among(name "import") != 0 || (length(name) > 0U && ((cast: (@char) name\\storage))[length(name) - 1U] = ']')
                    return: "A call of a method reached through a path is not written yet."
                # a name the program declares somewhere, which the translator does not reach from here, is not a method it lacks
                top_level :@KernelLmx group
                while: top_level\\parent != 0
                    top_level := top_level\\parent
                if: Walk\\arena_level_name_to_int\\declared_below(arena top_level name) != 0
                    return: "A call of a method reached through a path is not written yet."
                return: "The program has no method of this name."
        ---
        # 1 where the name stands at this level or at one below it that it owns
        arena_level_name_to_int:
            arena :@KernelArena
            level :@KernelLmx
            name :@KernelLmx
            return: int
            declared_below:
                cells :@@ (cast: (@@) level\\storage)
                at :size_t 0U
                while: at < length(level)
                    if: Names\\arena_slot\\lookup(arena cells + at) = name
                        return: 1
                    held :@@ cells + at
                    if: held@ != 0 && Records\\value\\type_of((cast: (@byte) held@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        inner :@KernelLmx (cast: (@KernelLmx) held@)
                        if: inner\\parent = level && Walk\\arena_level_name_to_int\\declared_below(arena inner name) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_copy_source_to_int:
            state :@WalkState
''')
# where it is printed
edit('unit.lm2', '''                if: state\\form_sentence = 0
                    LowerOut\\text_word_to_int\\add(rule state\\form)
                if: state\\form_sentence != 0
                    LowerOut\\text_word_to_int\\add(rule state\\form_sentence)
''', '''                if: state\\form_sentence = 0
                    LowerOut\\text_word_to_int\\add(rule state\\form)
                if: state\\form_sentence != 0
                    said :@char state\\form_sentence
                    if: state\\form != 0 && state\\form_group != 0 && state\\form_name != 0 && Memory\\text\\measure(state\\form) = 11U && Memory\\left_right_count\\compare(state\\form "call_method" 11U) = 0
                        said := Walk\\state_group_name_to_ref_char\\sentence(state state\\form_group state\\form_name)
                    LowerOut\\text_word_to_int\\add(rule said)
''')

# the refusal of a call of C names the function and the shape it was asked in (shape219)
edit('native_rows.lm2', '                if: flow = Interpreter\\flows\\next && found = 0\n                    flow := Interpreter\\state_rule_to_int\\refuse(state "a call of a function of C that the program\'s own text does not call this way")\n', '                if: flow = Interpreter\\flows\\next && found = 0\n                    # the sentence names the function and the shape it was asked in (`c.strcmp: int @char @char`): by it a runner\'s list of doors gets its line. The text\n                    # stays with the process, as the refusal that holds it\n                    said :@LowerText LowerOut\\to_ref_text\\new()\n                    told :@char "a call of a function of C that the program\'s own text does not call this way"\n                    if: said != 0 && LowerOut\\text_word_to_int\\add(said "a call of a function of C that the program\'s own text does not call this way: ") = 0 && LowerOut\\text_bytes_count_to_int\\add(said (cast: (@char) name\\storage) length(name)) = 0 && LowerOut\\text_word_to_int\\add(said ": ") = 0 && LowerOut\\text_bytes_count_to_int\\add(said key\\bytes key\\used - 1U) = 0 && LowerOut\\text_char_to_int\\put(said \'\\0\') = 0\n                        told := said\\bytes\n                    flow := Interpreter\\state_rule_to_int\\refuse(state told)\n')
# the casts (shape219) and the returns (marks220) of a string with braces
for other in ('shape219', 'marks220'):
    sys.argv = ['apply.py', folder]
    runpy.run_path(os.path.join(here, '..', other, 'apply.py'), run_name='__main__')
