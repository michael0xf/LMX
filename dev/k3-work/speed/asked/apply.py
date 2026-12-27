# speed, 27 December (Opus, finder's find): the interpreter's table of asked calls (`a failure untaken?`) is keyed by two addresses of nodes; a graph made at
# run can be collected and its cells taken by another, and the old answer is then given for the new pair. The arena counts its collections; the table is
# cleared when the count has moved. Over 227. apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "            aimed_addresses :@\n", """            aimed_addresses :@
            # the collections of this arena so far: a memo keyed by addresses of its nodes is good only while this stands
            collections :size_t
""")
edit("layout.lm2", "            asked_calls :@@\n", """            asked_calls :@@
            # the collections of the arena when the table was last cleared
            asked_at :size_t
""")
edit("arena.lm2", "                arena\\aimed_addresses := 0\n", "                arena\\aimed_addresses := 0\n                arena\\collections := 0U\n")
edit("collection.lm2", "                    (roots\\type_index)@ := 0\n", """                    (roots\\type_index)@ := 0
                    arena\\collections := arena\\collections + 1U
""")
edit("interpreter.lm2", """                    Memory\\destination_value_count\\fill(state\\asked_calls 0 768U * sizeof(@))
""", """                    Memory\\destination_value_count\\fill(state\\asked_calls 0 768U * sizeof(@))
                    state\\asked_at := state\\arena\\collections
                # a collection may have given the address of a node of a pair to another node
                if: state\\asked_at != state\\arena\\collections
                    Memory\\destination_value_count\\fill(state\\asked_calls 0 768U * sizeof(@))
                    state\\asked_at := state\\arena\\collections
""")
print("ok")
