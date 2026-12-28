# speed, 28 December, over join231: a written value asks `is this TYPE a system TYPE` by a walk of all the system TYPEs (two asks a turn of an interpreted loop,
# 2.2 thousand of 42.5 thousand instructions). The last system TYPE found is kept in the interpreter's state (a description of the canonical arena is never freed).
# apply.py KERNELFOLDER [check]
import sys
d = sys.argv[1] + "/"
check = len(sys.argv) > 2
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "        InterpreterState:\n            # 1 where the first method of the run is that of a letter\n", """        InterpreterState:
            # the last TYPE that the search of the system TYPEs found (kernel/interpreter.lm2, a written value): its description is never freed
            system_seen :@KernelLmx
            # 1 where the first method of the run is that of a letter
""")
old = "                        if: literal\\family = Types\\arena_to_ref_lmx\\characters(arena) || Types\\arena_type_to_ref_lmx\\system_name(arena of_held) != 0 || (literal\\family"
new = """                        system_type :int 0
                        if: state\\system_seen != 0 && state\\system_seen = of_held
                            system_type := 1
                        else: if: Types\\arena_type_to_ref_lmx\\system_name(arena of_held) != 0
                            system_type := 1
                            state\\system_seen := of_held
"""
if check:
    new += """                        if: system_type != (cast: (int) (Types\\arena_type_to_ref_lmx\\system_name(arena of_held) != 0))
                            Platform\\text\\line("kept answer differs: system TYPE")
"""
new += "                        if: literal\\family = Types\\arena_to_ref_lmx\\characters(arena) || system_type != 0 || (literal\\family"
edit("interpreter.lm2", old, new)
print("ok")
