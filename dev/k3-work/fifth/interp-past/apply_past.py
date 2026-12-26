# apply_past.py KERNEL_FOLDER: the interpreter refuses the step of a path that passes over a modifier, as the translator does (s0296/01b: `S\x` where x stands in
# `S: int: x := 10, y := 20`, whose path is `S\int\x`, LMX_semantics :418). Its walk found the name beneath the group and answered; now the step reaches nothing.
import io, sys
K = sys.argv[1]
p = K + "/interpreter.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = """                    directly :@KernelLmx Interpreter\\state_base_name_to_ref_lmx\\stepped(state base step_name)
                    if: directly != 0
                        return: directly
"""
new = """                    directly :@KernelLmx Interpreter\\state_base_name_to_ref_lmx\\stepped(state base step_name)
                    if: directly != 0
                        # a step of a path takes a physical field: the walk finds a name beneath a modifier too, and the path has to name the modifier, as the translator says
                        passing :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                        if: passing != 0 && Walk\\state_step_modified_to_int\\passed_over(passing base step) != 0
                            return: 0
                        return: directly
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok interpreter: a step past a modifier reaches nothing")
