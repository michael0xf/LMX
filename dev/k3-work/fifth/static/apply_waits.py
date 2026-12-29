# apply_waits.py TREE (over refs/opus/233M): a cell waits only for a name that a look did not find (PAGE-72-3.md, way A). A look that misses says so
# (arena missed_word; missed_deep where the word alone cannot tell: a later step of a path, a name with a dot, two different names). The pass after a text asks only
# the cells whose word was brought; the root's own cells are listed like the others, and the separate walk over them goes. A cell whose looks all found is not
# listed: what it is, it stays.
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(name, text, nl):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, where):
    assert text.count(old) == 1, (where, text.count(old), old)
    return text.replace(old, new)


# 1. the two marks, at the end of the arena's record: nothing before them moves
layout, nl = load("layout.lm2")
layout = one(layout, """            # the values that the walk of a Thread's graph has put on its lists (kernel/reparent.lm2), in the walk's own""",
             """            # the values that the walk of a Thread's graph has put on its lists (kernel/reparent.lm2), in the walk's own""", "layout anchor")
rows = layout.split("\n")
a = next(i for i, r in enumerate(rows) if r.strip() == "KernelArena:")
b = next(i for i in range(a, len(rows)) if rows[i].strip() == "KernelSeen:")
j = b - 1
while rows[j].strip().startswith("#") or not rows[j].strip():
    j -= 1
assert rows[j].strip() == "listed :@", rows[j]
pad = rows[j][: len(rows[j]) - len(rows[j].lstrip())]
rows[j + 1 : j + 1] = [pad + "# what the looks of one declaration did not find (kernel/builder.lm2): the name, and 1 where the name alone cannot tell when to look again",
                       pad + "missed_word :@KernelLmx", pad + "missed_deep :int"]
store("layout.lm2", "\n".join(rows), nl)

arena, nl = load("arena.lm2")
arena = one(arena, "                arena\\waiting_lost := 0\n", "                arena\\waiting_lost := 0\n                arena\\missed_word := 0\n                arena\\missed_deep := 0\n", "arena init")
store("arena.lm2", arena, nl)

# 2. the builder
builder, nl = load("builder.lm2")

# the look up the levels says what it did not find: an import not yet brought, or no declaration at all
builder = one(builder, """                                if: seen % 2 != 0 && Builder\\arena_level_name_to_int\\imported(arena here name) != 0
                                    told@ := 4
                                    return: 0
""", """                                if: seen % 2 != 0 && Builder\\arena_level_name_to_int\\imported(arena here name) != 0
                                    Builder\\arena_name_to_int\\missed(arena name)
                                    told@ := 4
                                    return: 0
""", "lexical import")
builder = one(builder, """                    here := here\\parent
                told@ := reason
                return: 0
        ---
        arena_level_name_to_int:
""", """                    here := here\\parent
                if: reason = 0
                    Builder\\arena_name_to_int\\missed(arena name)
                told@ := reason
                return: 0
        ---
        arena_level_name_to_int:
""", "lexical end")

# a step of a path that finds nothing: the word of the first step cannot tell when this one arrives
builder = one(builder, """                    seen := seen + 1U
                if: matches != 1U
                    return: 0
                return: found
""", """                    seen := seen + 1U
                if: matches = 0U
                    arena\\missed_deep := 1
                if: matches != 1U
                    return: 0
                return: found
""", "only")

# the method beside `coloned`
builder = one(builder, """        arena_name_to_int:
            arena :@KernelArena
            name :@KernelLmx
            return: int
""", """        arena_name_to_int:
            arena :@KernelArena
            name :@KernelLmx
            return: int
            # a name a look did not find: one is remembered; a second, or one with a dot (a package's member), makes the word useless for the filter
            missed:
                if: name = 0
                    return: 0
                if: (arena\\missed_word != 0 && arena\\missed_word != name) || Builder\\name_to_int_dot\\dotted(name) != 0
                    arena\\missed_deep := 1
                arena\\missed_word := name
                return: 0
""", "method")

# the pass over a new text: clear the marks before the four steps, list only what missed, the root's cells among them
builder = one(builder, """                        before :@ ((cast: (@@) at\\storage) + declared_at)@
                        failed := Builder\\arena_structure_at_to_int\\owed(arena at declared_at)
""", """                        before :@ ((cast: (@@) at\\storage) + declared_at)@
                        arena\\missed_word := 0
                        arena\\missed_deep := 0
                        failed := Builder\\arena_structure_at_to_int\\owed(arena at declared_at)
""", "clear")
rows = builder.split("\n")
k = [i for i, r in enumerate(rows) if "&& at != root && Builder\\arena_structure_at_to_int\\waits(arena at declared_at) != 0" in r]
assert len(k) == 1, k
rows[k[0]] = rows[k[0]].replace("&& at != root && ", "&& (arena\\missed_word != 0 || arena\\missed_deep != 0) && ")
builder = "\n".join(rows)
# the word of the entry is the missed one; the reading of the frame for `Model 0` goes
start = builder.index("                                waiting[3] := 0\n                                waited :@KernelLmx")
end = builder.index("                                arena\\waiting_cells := (cast: (@) waiting)\n", start)
builder = builder[:start] + """                                waiting[3] := 0
                                if: arena\\missed_deep = 0
                                    waiting[3] := (cast: (@) arena\\missed_word)
""" + builder[end:]

# owing: a cell of the root is its own holder; the separate walk over the root's cells goes
builder = one(builder, """                        if: top != 0 && top\\parent = root && AddressTable\\table_address\\find(olds (cast: (@) top)) >= 0
                            stands := 1
""", """                        if: top != 0 && top\\parent = root && AddressTable\\table_address\\find(olds (cast: (@) top)) >= 0
                            stands := 1
                        if: named != 0 && holder = root && index < from
                            stands := 1
""", "root stands")
start = builder.index("                    # THE ROOT'S OWN CELLS are not in the list")
end = builder.index("                return: failed\n", start)
builder = builder[:start] + builder[end:]
store("builder.lm2", builder, nl)
print("applied waits: a cell waits only for a name a look did not find; the root's cells are listed with the others")
