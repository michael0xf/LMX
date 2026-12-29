# apply.py KERNELFOLDER: step 4 of the tables of the modifiers, word 1, `immutable` (mac-sonnet, 29 December; mac-opus). A DRAFT, not built. Lies over step 1
# (dev/k3-work/texts/modifier-tables/apply.py): the one question of the readers, Modifiers\arena_node_to_int\frozen, asks the table of marks up the parents
# instead of reading the word of every name. The six callers are in READERS-immutable.tsv; none of them changes.
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / 'modifiers.lm2'
s = p.read_bytes().decode('utf-8')
old = '''            frozen:
                above :@KernelLmx node
                while: above != 0
                    label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) above))
                    if: label != 0 && Printer\\arena_name_word\\equals(arena label "immutable") != 0
                        return: 1
                    above := above\\parent
                return: 0
'''
new = '''            frozen:
                return: ModifierMarks\\arena_word_node_to_int\\under(arena ModifierMarks\\words\\immutable_word node)
'''
if s.count(old) != 1:
    sys.exit('modifiers.lm2: frozen is not as it was: %d places' % s.count(old))
p.write_bytes(s.replace(old, new).encode('utf-8'))
print('immutable: the readers ask the table of marks')
