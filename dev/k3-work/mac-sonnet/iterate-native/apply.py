# apply.py KERNELFOLDER, interpreter.lm2, over 215 (fd4d6a9c3). NOT PROVEN yet.
# A native method is not called by its row where one of its inputs holds code handed by the interpreter: that is the interpreter's own entry, not machine code, and the native
# method would call it as a function (iterate_book: cycles\iterate with its `iteration`, SIGBUS; mac-haiku's ../../mac-haiku/iterate-segfault). The method is interpreted.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('interpreter.lm2', '''                    record :@byte (cast: (@byte) formals[at])
                    actuals[at] := (cast: (@) record)
''', '''                    record :@byte (cast: (@byte) formals[at])
                    actuals[at] := (cast: (@) record)
                    if: state\\codes_count != 0U && Interpreter\\state_record_to_ref_ref\\coded(state record) != 0
                        Memory\\address\\free(actuals)
                        Memory\\address\\free(codes)
                        Memory\\address\\free(answered)
                        Memory\\address\\free(failed)
                        return: Interpreter\\flows\\next
''')
print('iterate-native laid')
