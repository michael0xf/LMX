# speed, 26 December: the instances of an Array of Structures lie one after another. Each cell of an instance has a name row (80 bytes of the name table);
# made between the instances it spread one Node over 256 bytes, of which the program reads about 70. Now the records of all the instances are made first and
# the names are bound in a second pass, over the same cells in the same order: the same graph, the same names. apply.py KERNEL_FOLDER
import sys

p = sys.argv[1] + "/arrays.lm2"
s = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")
def put(old, new):
    global s
    assert s.count(old) == 1, (old[:80], s.count(old))
    s = s.replace(old, new)
# the two loops
put("""                    at :size_t filled
                    while: at < count
                        one :@KernelLmx Arrays\\instance_owner_to_ref_lmx\\made(arena model item)
                        if: one = 0
                            return: 1
                        slots[at] := one
                        at += 1U
                    return: 0
""", """                    at :size_t filled
                    while: at < count
                        one :@KernelLmx Arrays\\instance_owner_to_ref_lmx\\bare(arena model item)
                        if: one = 0
                            return: 1
                        slots[at] := one
                        at += 1U
                    at := filled
                    while: at < count
                        if: Arrays\\arena_instance_to_int\\named(arena model (cast: (@KernelLmx) slots[at])) != 0
                            return: 1
                        at += 1U
                    return: 0
""")
put("""                while: at < count
                    instance :@KernelLmx Arrays\\instance_owner_to_ref_lmx\\made(arena structure made)
                    if: instance = 0
                        return: 0
                    elements[at] := instance
                    at := at + 1U
                return: made
""", """                while: at < count
                    instance :@KernelLmx Arrays\\instance_owner_to_ref_lmx\\bare(arena structure made)
                    if: instance = 0
                        return: 0
                    elements[at] := instance
                    at := at + 1U
                at := 0U
                while: at < count
                    if: Arrays\\arena_instance_to_int\\named(arena structure (cast: (@KernelLmx) elements[at])) != 0
                        return: 0
                    at := at + 1U
                return: made
""")
# the method: `made` without the names is `bare`; the names are a method of their own
put("""            made:
                if: arena = 0 || structure = 0 || owner = 0
                    return: 0
                fields :@@ (cast: (@@) structure\\storage)
                instance :@KernelLmx Records\\arena_description_parent_count\\create(""", """            bare:
                if: arena = 0 || structure = 0 || owner = 0
                    return: 0
                fields :@@ (cast: (@@) structure\\storage)
                instance :@KernelLmx Records\\arena_description_parent_count\\create(""")
put("""                    named :@KernelLmx Names\\arena_slot\\lookup(arena @fields[index])
                    if: named != 0 && Names\\arena_slot_record\\bind(arena @into[index] named) != 0
                        return: 0
                    index := index + 1U
                return: instance
        ---
""", """                    index := index + 1U
                return: instance
        ---
        # the names of the places of an instance that `bare` made, taken from the Model cell by cell. 0, or 1 where memory is short
        arena_instance_to_int:
            arena :@KernelArena
            structure :@KernelLmx
            instance :@KernelLmx
            return: int
            named:
                fields :@@ (cast: (@@) structure\\storage)
                into :@@ (cast: (@@) instance\\storage)
                index :size_t 0U
                while: index < length(structure)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena @fields[index])
                    if: name != 0 && Names\\arena_slot_record\\bind(arena @into[index] name) != 0
                        return: 1
                    index := index + 1U
                return: 0
        ---
""")
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
