# speed, 28 December, over 229 (96304a03b): `bare step kind` wrote the TYPE cell of a declaration to a text only to see whether it is `@` (312 000 writes of the
# unit, 1.9 M allocations, 1 GB). The text is `@` only where the cell is that word or asks a type (`type(name)`): it is written only there. A Frame `@`[X] is not that word: it is written `@X`.
# apply.py KERNEL_FOLDER [check]  (check: written always as before too, and a line where the two answers differ)
import sys
d = sys.argv[1] + "/"
check = len(sys.argv) > 2
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
new = """                    word :@KernelLmx Names\\arena_slot\\lookup(arena kids + 1U)
                    typed :@KernelLmx 0
                    if: (word != 0 && Printer\\arena_name_word\\equals(arena word "@") != 0 && Printer\\arena_place\\field(arena kids + 1U) != Printer\\field\\frame) || Walk\\state_slot_to_int\\asks_type(state kids + 1U) != 0
                        typed := Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
"""
if check:
    new += """                    whole :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
                    whole_chars :@char Builder\\arena_word_to_ref_char\\text(arena whole)
                    if: whole_chars != 0 && length(whole) = 1U && whole_chars[0] = '@' && typed = 0
                        Platform\\text\\line("kept answer differs: bare step")
"""
edit("walk.lm2", "                    typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)\n", new)
print("ok")
