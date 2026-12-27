# speed, 27 December: Builder arena_level_index_to_int typed asked `is any level above a method that holds none` of every block headed by a TYPE, before
# looking at its lines; the question is now asked at the first line that would take a record, once a block. The climb only reads. apply.py KERNEL_FOLDER
import sys
p = sys.argv[1] + "/builder.lm2"; s = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
def edit(a, b):
    global s
    assert s.count(a) == 1, (a[:90], s.count(a))
    s = s.replace(a, b)
climb = """                above :@KernelLmx level
                while: above != 0 && above\\parent != 0
                    held_above :@ (cast: (@) above)
                    if: UnitDeclarations\\arena_slot_to_int\\is_method(arena @held_above) != 0 && Builder\\arena_level_to_int\\holds_method(arena above) = 0
                        return: 0
                    above := above\\parent
                lines :@@ (cast: (@@) block\\storage)
                line :size_t 0U
"""
edit(climb, """                lines :@@ (cast: (@@) block\\storage)
                line :size_t 0U
                # whether a level above is the code of a method is asked at the first line that would take a record, once: the climb is the dearest step here
                climbed :int 0
""")
edit("""                    # a number by the one maker of a declared value: one kept as its spelling and a minus among them; a pointer takes 0 or a string
                    record :@byte 0
""", """                    if: climbed = 0
                        climbed := 1
                        above :@KernelLmx level
                        while: above != 0 && above\\parent != 0
                            held_above :@ (cast: (@) above)
                            if: UnitDeclarations\\arena_slot_to_int\\is_method(arena @held_above) != 0 && Builder\\arena_level_to_int\\holds_method(arena above) = 0
                                return: 0
                            above := above\\parent
                    # a number by the one maker of a declared value: one kept as its spelling and a minus among them; a pointer takes 0 or a string
                    record :@byte 0
""")
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
