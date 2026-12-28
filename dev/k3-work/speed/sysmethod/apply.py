# speed, 28 December, over 230 (be5e0b91d): `is the method the system's` walked the root's first system_end cells at every ask (2 G of the Commander's 38.5). The
# answer for the top Structure of the method is kept while the arena's collections and system_end stand. apply.py KERNEL_FOLDER [check]
import sys
d = sys.argv[1] + "/"
check = len(sys.argv) > 2
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "            sought_words :@@, sought_answers :@char, sought_count :size_t, sought_room :size_t\n", """            sought_words :@@, sought_answers :@char, sought_count :size_t, sought_room :size_t
            # the last answer of state_to_int system_method, for the top Structure of a method, while system_end and the collections stand
            # it may be kept because the first system_end cells of the root are laid before a walk and never replaced: a change of a kernel cell during a walk would break it
            system_top :@KernelLmx, system_end_at :size_t, system_at :size_t, system_is :int
""")
hit = "                if: state\\system_top = top && state\\system_end_at = state\\arena\\system_end && state\\system_at = state\\arena\\collections\n                    return: state\\system_is\n"
if check:
    hit = ""
edit("walk.lm2", """                while: top\\parent\\parent != 0
                    top := top\\parent
                root :@KernelLmx top\\parent
                cells :@@ (cast: (@@) root\\storage)
                at :size_t 0U
                while: at < state\\arena\\system_end && at < length(root)
                    if: (cast: (@byte) cells[at]) = (cast: (@byte) top)
                        return: 1
                    at := at + 1U
                return: 0
            # 1 where the method whose text is written is the KERNEL's""", """                while: top\\parent\\parent != 0
                    top := top\\parent
""" + hit + """                root :@KernelLmx top\\parent
                cells :@@ (cast: (@@) root\\storage)
                answer :int 0
                at :size_t 0U
                while: at < state\\arena\\system_end && at < length(root) && answer = 0
                    if: (cast: (@byte) cells[at]) = (cast: (@byte) top)
                        answer := 1
                    at := at + 1U
""" + ("""                if: state\\system_top = top && state\\system_end_at = state\\arena\\system_end && state\\system_at = state\\arena\\collections && state\\system_is != answer
                    Platform\\text\\line("kept answer differs: system method")
""" if check else "") + """                state\\system_top := top
                state\\system_end_at := state\\arena\\system_end
                state\\system_at := state\\arena\\collections
                state\\system_is := answer
                return: answer
            # 1 where the method whose text is written is the KERNEL's""")
print("ok")
