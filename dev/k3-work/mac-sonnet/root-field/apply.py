# apply.py KERNELFOLDER: `h\f[i]` in the interpreter, an index on an Array field at the end of a path (root_field_index, root_field_copy).
# layout.lm2 and interpreter.lm2, over 206 (c9e72137e)
import sys, os


def lay(name, old, new):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8').read()
    assert text.count(old) == 1, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='\n').write(text.replace(old, new))


lay('layout.lm2', '''            aimed_at :@@
''', '''            aimed_at :@@
            # the Structure a path went through to a last step with an index, `h\\f[i]`: element() takes the Array among its fields, then forgets it
            path_base :@KernelLmx
''')
lay('interpreter.lm2', '''                state\\structured := 0
''', '''                state\\structured := 0
                state\\path_base := 0
''')
lay('interpreter.lm2', '''                single :int Interpreter\\state_name_to_int\\selected(state named)
                if: single != Interpreter\\flows\\next
                    return: single
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                # a declaration of a level above, no frame of which is open here (a method run in a copy): its record stands in the graph
                if: found = 0
                    found := Interpreter\\state_name_to_ref_ref\\declared_in_graph(state named)
                if: found = 0
                    found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
''', '''                found :@@ 0
                through :@KernelLmx state\\path_base
                state\\path_base := 0
                if: through != 0
                    # the Array is the one field of that name of the Structure the path went through
                    fields :@@ (cast: (@@) through\\storage)
                    count :size_t 0U
                    next :size_t 0U
                    while: next < length(through)
                        if: Printer\\arena_place\\field(arena fields + next) = Printer\\field\\record && Names\\arena_slot\\lookup(arena fields + next) = named
                            found := fields + next
                            count := count + 1U
                        next := next + 1U
                    if: count != 1U
                        return: Interpreter\\state_rule_to_int\\refuse(state "a path that names no one value is not interpreted yet")
                else:
                    single :int Interpreter\\state_name_to_int\\selected(state named)
                    if: single != Interpreter\\flows\\next
                        return: single
                    found := Interpreter\\state_name_to_ref_ref\\visible(state named)
                    # a declaration of a level above, no frame of which is open here (a method run in a copy): its record stands in the graph
                    if: found = 0
                        found := Interpreter\\state_name_to_ref_ref\\declared_in_graph(state named)
                    if: found = 0
                        found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
''')
lay('interpreter.lm2', '''                base :@KernelLmx (cast: (@KernelLmx) state\\target)
                found :@@ 0
''', '''                base :@KernelLmx (cast: (@KernelLmx) state\\target)
                # `h\\f[i]`: the index is of the field the last step names
                closing :@@ steps + length(holder) - 1U
                if: Interpreter\\state_slot_to_int\\subscript(state closing) != 0 && Interpreter\\state_slot_to_int\\behind_group(state closing) = 0
                    state\\path_base := base
                    return: Interpreter\\state_slot_to_int\\element(state closing)
                found :@@ 0
''')
print('root-field laid')
