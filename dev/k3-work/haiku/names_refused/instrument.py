# instrument.py (haiku, 23 December 2026, for fifth): in a scratch copy of kernel/interpreter.lm2 only, the refusal of a name that no place of
# the method has prints the name first (the tool's own way of printing a text: LowerOut, then Platform\text_count\line). Never committed.
import io
import sys
src = sys.argv[1]
t = io.open(src, encoding="utf-8").read()
old = '                            return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")\n'
assert t.count(old) == 1, t.count(old)
new = ('                            line :@LowerText LowerOut\\to_ref_text\\new()\n'
       '                            if: line != 0\n'
       '                                LowerOut\\text_word_to_int\\add(line "NAME-REFUSED ")\n'
       '                                LowerOut\\text_lmx_to_int\\add(line named)\n'
       '                                Platform\\text_count\\line(line\\bytes line\\used)\n'
       '                                LowerOut\\text_to_int\\release(line)\n' + old)
io.open(src, "w", encoding="utf-8", newline="\n").write(t.replace(old, new))
print("instrumented", src)
