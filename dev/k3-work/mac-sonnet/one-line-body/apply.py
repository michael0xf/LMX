# apply.py KERNELFOLDER, over 222's base (700447ced0 + opus/join221/kernel.patch + const-body, books-throws, books-walk). NOT PROVEN yet. interpreter.lm2 only.
# The body of `if:`, `while:` and `for:` written on the same line is a statement, not a block: it was walked as a block, so `if: (c) throw: Stop()`
# called `Stop` («a call of what is not one method»; books/s1268/01a, 01b, 02a).
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('interpreter.lm2', '''flow := Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[1]))''', '''flow := Interpreter\\state_slot_to_int\\bodied(state cells + 1U)''', 2)
lay('interpreter.lm2', '''flow := Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[3]))''', '''flow := Interpreter\\state_slot_to_int\\bodied(state cells + 3U)''')
lay('interpreter.lm2', '''            # whether the cell at slot is a call, `f(x)` or a path whose last step is one, `a\\f(x)`
            calling:
''', '''            # the body of `if:`, `while:`, `for:`: a block is walked with a level of its own; one statement written on the line is performed as a statement
            bodied:
                if: Builder\\list_place_to_int\\cell(state\\list slot) = Builder\\cells\\block
                    return: Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) slot@))
                return: Interpreter\\state_slot_to_int\\statement(state slot)
            # whether the cell at slot is a call, `f(x)` or a path whose last step is one, `a\\f(x)`
            calling:
''')
print('one-line-body laid')
