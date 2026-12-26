# fix2.py KERNELFOLDER, over 222 (80b4601155). The flag of a statement became the node of the statement.
# In 222 the flag is taken by the first walk of a node, so a call through a path, walked again, is refused; the translator goes round the refusal by another
# way (1461 times over the kernel itself), and the order of the methods in the C differs. The node is kept instead, at all four places that write a
# statement (the listing of the root in unit.lm2 among them), and taken back after each: the kernel is written byte for byte as without the share.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('layout.lm2', '''            # 1 while the statement of a call is written: only there a call without a result has its place
            statement_call :int
''', '''            # the node of the statement now written: a call without a result has its place as this node alone, however often it is walked
            statement_node :@@
''')
lay('walk.lm2', '''                    state\\statement_call := 1
                    called :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
                    state\\statement_call := 0
''', '''                    state\\statement_node := slot
                    called :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
                    state\\statement_node := 0
''')
lay('walk.lm2', '''                as_statement :int state\\statement_call
                state\\statement_call := 0
''', '''                as_statement :int (cast: (int) (slot = state\\statement_node))
''')
# the other two places of walk.lm2 that write a statement: a call of a door of C, and a statement taken out to its own lines
lay('walk.lm2', '''                    LowerOut\\text_count_to_int\\spaces(text indent)
                    called :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
''', '''                    LowerOut\\text_count_to_int\\spaces(text indent)
                    state\\statement_node := slot
                    called :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
                    state\\statement_node := 0
''')
lay('walk.lm2', '''                state\\fault_value := slot
                written_call :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
''', '''                state\\fault_value := slot
                state\\statement_node := slot
                written_call :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
                state\\statement_node := 0
''')
lay('unit.lm2', '''                    state\\top := 1U
                    written :int Walk\\state_slot_text_to_int\\written(state slot text)
''', '''                    state\\top := 1U
                    state\\statement_node := slot
                    written :int Walk\\state_slot_text_to_int\\written(state slot text)
                    state\\statement_node := 0
''')
print('void-value fix2 laid')
