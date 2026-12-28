# speed, 28 December, over 230: the table of declared names costs one whole walk; a walk that FINDS its word stops early and is cheaper (astra_mcp asks three such
# words). A walk that finds nothing has gone the whole graph anyway: from the first such answer on, the table is gathered. The same answers. apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "            declared_at_binds :size_t, level_at_binds :size_t\n", "            declared_at_binds :size_t, level_at_binds :size_t\n            # 1 after a walk for a declared name went the whole graph and found nothing: the table is worth its walk from then on\n            declared_wanted :int\n")
p = d + "walk.lm2"; s = open(p, encoding="utf-8", newline="").read()
a = "                if: state\\declared_top != top || "
edit("walk.lm2", a, """                # words that are found stop their walk early: the table is gathered only after a walk that found nothing
                if: state\\declared_wanted = 0 && state\\declared_top != top
                    found_it :int Walk\\state_word_to_int\\looked_for(state word)
                    if: found_it = 0
                        state\\declared_wanted := 1
                    return: found_it
""" + a)
print("ok")
