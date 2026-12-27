"""The need of an owner's place: over apply_ownwords.py (both in walk.lm2, state_table_to_int\\scan).

1. The head of a directive or a modifier (`include:`, `import:`, `os:`, `context:`, `const:` ...) names nothing: `os:`
   of a library and `include:` of a program met a child of the root of the same spelling, which holds no method, so
   every place of the root was marked and a method of a library took the root's places as formals.
2. `every` place only for a method that stands in the owner: a child that is data or a block takes what it reads, by
   its own words (the node is added to the table as before).
3. Where the scanned node is the owner itself, the declarations of its first level are the places, not names of a body.
4. The body's own names are asked only where the word is a place or a child of the owner: the question reads every cell
   before the word.

Usage: python3 -I apply_rootneed.py TREE   (over the join that holds apply_ownwords.py)
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:120])
    s = s.replace(old, new)


# 4. the question of the body's own names moves behind the resolution
start = s.index("                                # a word that reads nothing: in a comment or a literal, a label or a failure name")
end = s.index("                                # the Structure that the word names, as the walk finds the steps of a path")
assert start < end
s = s[:start] + "                                own_word :int 0\n" + s[end:]
sub('''                                if: own_word = 0 && start > 0U && chars[start - 1U] = '\\\\' && path_node != 0
                                    found := Walk\\state_holder_name_to_ref_lmx\\level(state path_node word)
                                else: if: own_word = 0
''', '''                                if: start > 0U && chars[start - 1U] = '\\\\' && path_node != 0
                                    found := Walk\\state_holder_name_to_ref_lmx\\level(state path_node word)
                                else:
''')
sub('''                                if: stepped = 1 && path_node = 0 && found != 0 && found\\parent != 0 && (cast: (@byte) found\\parent) = (cast: (@byte) owner)
                                    found := 0
''', '''                                # only a word that is a place, or names a child of the owner, can cost the node a place: is it a word of the body itself, or one that reads nothing?
                                placed :int 0
                                seeking :size_t 0U
                                while: placed = 0 && seeking < table\\place_count
                                    if: (cast: (@byte) table\\places[seeking]) = (cast: (@byte) word)
                                        placed := 1
                                    seeking := seeking + 1U
                                if: placed != 0 || (found != 0 && found\\parent != 0 && (cast: (@byte) found\\parent) = (cast: (@byte) owner))
                                    own_word := Walk\\state_word_to_int_silent\\said(state stack positions depth node word)
                                    if: stepped = 0 && own_word = 0
                                        owner_level :size_t 0U
                                        if: (cast: (@byte) node) = (cast: (@byte) owner)
                                            owner_level := 1U
                                        own_word := Walk\\state_word_to_int_own\\held(state stack positions depth owner_level word)
                                        over :@KernelLmx node\\parent
                                        while: own_word = 0 && over != 0 && (cast: (@byte) over) != (cast: (@byte) owner) && owner_level = 0U
                                            if: Walk\\state_holder_name_to_ref_lmx\\level(state over word) != 0
                                                own_word := 1
                                            over := over\\parent
                                    if: own_word != 0
                                        found := 0
                                if: stepped = 1 && path_node = 0 && found != 0 && found\\parent != 0 && (cast: (@byte) found\\parent) = (cast: (@byte) owner)
                                    found := 0
''')

# 1. the head of a directive or a modifier
sub('''                if: kind = Printer\\field\\comment || kind = Printer\\field\\literal
                    return: 1
''', '''                if: kind = Printer\\field\\comment || kind = Printer\\field\\literal
                    return: 1
                # the head of a directive or of a modifier is a word of the language
                if: kind = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = word && Walk\\lmx_text_to_int\\among(word "include import os end packages context const required dynamic immutable independent uninit") != 0
                    return: 1
''')

# 3. the owner's own first level
sub('''        state_word_to_int_own:
            state :@WalkState
            stack :@@
            positions :@size_t
            depth :size_t
            name :@KernelLmx
''', '''        state_word_to_int_own:
            state :@WalkState
            stack :@@
            positions :@size_t
            depth :size_t
            first :size_t
            name :@KernelLmx
''')
sub('''                level :size_t 0U
                while: level < depth
                    list :@KernelLmx (cast: (@KernelLmx) stack[level])
''', '''                level :size_t first
                while: level < depth
                    list :@KernelLmx (cast: (@KernelLmx) stack[level])
''')
sub('''                    level := level + 1U
                here_list :@KernelLmx (cast: (@KernelLmx) stack[depth - 1U])
''', '''                    level := level + 1U
                if: depth <= first
                    return: 0
                here_list :@KernelLmx (cast: (@KernelLmx) stack[depth - 1U])
''')
sub('''                if: depth < 2U
                    return: 0
                over_list :@KernelLmx (cast: (@KernelLmx) stack[depth - 2U])
''', '''                if: depth < 2U + first
                    return: 0
                over_list :@KernelLmx (cast: (@KernelLmx) stack[depth - 2U])
''')
sub('''                if: here_at != 0U || depth < 3U || over_kind != Printer\\field\\frame''', '''                if: here_at != 0U || depth < 3U + first || over_kind != Printer\\field\\frame''')

# 2. `every` only for a method that stands in the owner
sub('''                                            if: ready = length(found)
                                                is_group := 1
                                            ---
''', '''                                            if: ready = length(found)
                                                is_group := 1
                                            ---
                                        # a child that is no method takes what its own words read; the places of the owner are all due only to a method that stands in it
                                        if: is_group = 0
                                            is_group := 1
                                            kin :@@ (cast: (@@) owner\\storage)
                                            kin_at :size_t 0U
                                            while: is_group = 1 && kin_at < length(owner)
                                                if: (cast: (@byte) kin[kin_at]) = (cast: (@byte) found) && UnitDeclarations\\arena_slot_to_int\\is_method(arena kin + kin_at) != 0
                                                    is_group := 0
                                                kin_at := kin_at + 1U
''')

p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied rootneed')
# the programs and the rows
HERE = pathlib.Path(__file__).resolve().parent
table = HERE / 'rootneed-rows.tsv'
rows = [r for r in table.read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f = r.split('\t')[1]
    (tree / 'lmx-dev/kernel-3/tests' / f).write_bytes((HERE / 'kernel-3' / f[3:]).read_bytes().replace(b'\r\n', b'\n'))
q = tree / 'tools/lmx_dev/acceptance_cases.tsv'
b = q.read_bytes()
nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {line.split('\t')[0] for line in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
q.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('rootneed rows written')
