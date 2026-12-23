# instrument_pointer.py (haiku, 23 December 2026, for fifth): in a scratch copy of kernel/interpreter.lm2 only, the refusal "a pointer to what the
# interpreter holds no record of" (state_holder_to_int\based, the dereference of the first name's place) prints the first name of the path first.
import io
import sys
src = sys.argv[1]
t = io.open(src, encoding="utf-8").read()
old = ('                    if: Arena\\arena_address\\held_value(arena pointee) = 0\n'
       '                        return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")\n')
assert t.count(old) == 1, t.count(old)
new = ('                    if: Arena\\arena_address\\held_value(arena pointee) = 0\n'
       '                        line :@LowerText LowerOut\\to_ref_text\\new()\n'
       '                        if: line != 0\n'
       '                            LowerOut\\text_word_to_int\\add(line "NAME-REFUSED-POINTER ")\n'
       '                            LowerOut\\text_lmx_to_int\\add(line start)\n'
       '                            Platform\\text_count\\line(line\\bytes line\\used)\n'
       '                            LowerOut\\text_to_int\\release(line)\n'
       '                        return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")\n')
io.open(src, "w", encoding="utf-8", newline="\n").write(t.replace(old, new))
print("instrumented pointer refusal", src)
