# apply.py KERNELFOLDER, over 222 (80b4601155). walk.lm2, interpreter.lm2.
# `(a b c) := (1 2 3)` gives every place of the left group its value (books g0710/01a; LMX_grammar :1161): the check of names read before a value took
# only the first of the group as given, and the interpreter left the mark of «no value» on every place it stored through a group.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    cells :@@ (cast: (@@) holder\\storage)
                    if: length(holder) != 0U
                        Walk\\state_unset_to_int\\given(state cells count 0)
                if: label = 0 || Printer\\arena_name\\composite(arena label) != 0
''', '''                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    cells :@@ (cast: (@@) holder\\storage)
                    # a group of places takes a value each; of a path or an element the base alone is named here
                    if: field = Printer\\field\\group
                        each :size_t 0U
                        while: each < length(holder)
                            Walk\\state_unset_to_int\\given(state cells + each count 0)
                            each := each + 1U
                        return: 0
                    if: length(holder) != 0U
                        Walk\\state_unset_to_int\\given(state cells count 0)
                if: label = 0 || Printer\\arena_name\\composite(arena label) != 0
''')
lay('interpreter.lm2', '''                        of_record :@KernelLmx state\\aimed_type
                        if: of_record = 0
                            of_record := Records\\value\\type_of(record)
                        if: copies[at] != 0
''', '''                        of_record :@KernelLmx state\\aimed_type
                        if: of_record = 0
                            of_record := Records\\value\\type_of(record)
                        # the place is written: it holds a value from here on
                        placed :@@ state\\aimed_at
                        if: placed != 0
                            Interpreter\\state_from_found_to_int\\written(state state\\frame placed)
                        if: copies[at] != 0
''')
print('group-assign laid')
