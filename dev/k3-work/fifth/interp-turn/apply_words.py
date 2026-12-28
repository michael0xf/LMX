# apply_words.py KERNELFOLDER: a word is told from a name at its first letter (opus's choice of 28 December, the second mend of one turn of the interpreted loop). By
# the address of the name it is not done: a name's spelling is not proven to be one node on every road that binds it, and the first letter refuses most of them anyway
import io, sys
def edit(name, old, new):
    p = sys.argv[1] + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    assert s.count(old) == 1, (name, old[:100], s.count(old))
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace(old, new).replace("\n", nl))
edit("printer.lm2", '''            equals:
                if: name = 0 || Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                # one pass over the letters of the name: equal where the word ends where the name does and no letter differs
                letters :@char (cast: (@char) name\\storage)
''', '''            equals:
                if: name = 0
                    return: 0
                # most names differ from the word at the first letter, asked before the TYPE, which only a match needs
                letters :@char (cast: (@char) name\\storage)
                if: length(name) != 0U && letters[0] != word[0]
                    return: 0
                if: Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                # one pass over the letters of the name: equal where the word ends where the name does and no letter differs
''')
edit("builder.lm2", '''            statement:
                if: name = 0
                    return: 0
''', '''            statement:
                if: name = 0 || length(name) = 0U
                    return: 0
                # the statements' words begin with one of these; any other name is none of them without a comparison
                first :char ((cast: (@char) name\\storage))@
                if: first != 'r' && first != 'i' && first != 'e' && first != 'w' && first != 'u' && first != 'b' && first != 'c' && first != 'o' && first != 'd' && first != 'L'
                    return: 0
''')
print("ok a word is told at its first letter")
