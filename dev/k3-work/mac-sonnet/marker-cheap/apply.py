# apply.py KERNELFOLDER, interpreter.lm2, over 216 (db1799ad2a). is_type, the question «is this name a TYPE that comes with the call», is asked for every cell of a group, and
# its search classifies every cell of the group: in a group of hundreds of methods that is all the time of a program (family_types: 97 % of the samples). It first asks cheaply
# whether a declaration of the group bears the name at all.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('interpreter.lm2', '''            is_type:
                if: label = 0
                    return: 0
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
''', '''            is_type:
                if: label = 0
                    return: 0
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                borne :int 0
                over :size_t 0U
                while: borne = 0 && over < length(group)
                    if: Names\\arena_slot\\lookup(arena cells + over) = label && Printer\\arena_place\\field(arena cells + over) != Printer\\field\\frame
                        borne := 1
                    over := over + 1U
                if: borne = 0
                    return: 0
''')
print('marker-cheap laid')
