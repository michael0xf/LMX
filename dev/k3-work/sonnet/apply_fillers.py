#!/usr/bin/env python3
# The fillers of a new Structure (opus, 28 December; the graph count, GRAPH-BY-THE-BOOK-20261228.md; approved by fable_pc): a field of a new Structure has
# no record until it is set. Graph\arena_parent_count\create wrote an 8-byte record of absence into every field, and the maker replaced it at once. Now the
# storage is zeroed (chunks come from malloc), and a place that stays without a value gets its own record where it is left (its name hangs on its address).
# usage: python3 -I apply_fillers.py TREE
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/graph.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")

old = """                if: result = 0 || count = 0U
                    return: result
                absent_type :@KernelLmx Types\\arena_to_ref_lmx\\absent_pointer(arena)
                if: absent_type = 0
                    return: 0
                fields :@@ (cast: (@@) result\\storage)
                index :size_t 0U
                while: index < count
                    fields[index] := Records\\arena_description\\fresh(arena absent_type)
                    if: fields[index] = 0
                        return: 0
                    index += 1U
                return: result
"""
new = """                if: result = 0 || count = 0U
                    return: result
                # a field holds nothing until the maker sets it, and no finished graph keeps one so: a place left without a value takes a record of its own there
                Memory\\destination_value_count\\fill(result\\storage 0 count * sizeof(@))
                return: result
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)
path.write_bytes(text.replace("\n", nl).encode("utf-8"))

# THE OPERATIONS keep a position empty in the finished graph (semantics :632-636; a ruling of fable_pc): such a position takes its own record where it is left
path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/operations.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")


def once(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), count, old)
    text = text.replace(old, new)


once("""                return: Records\\value\\type_of((cast: (@byte) slots[index])) = list\\absent
""", """                return: slots[index] = 0 || Records\\value\\type_of((cast: (@byte) slots[index])) = list\\absent
            # a position that stays empty takes its own record of the absent pointer TYPE: its name, where it gets one, hangs on that address
            skipped:
                slots :@@ (cast: (@@) node\\storage)
                if: slots[index] = 0
                    slots[index] := Records\\arena_description\\fresh(list\\arena list\\absent)
                    if: slots[index] = 0
                        return: -1
                return: 0
""")
# an operation that closes with its operand empty
once("""                    list\\waiting := 0
                    list\\slot := 0U
                    return: 0
                return: unfinished()
""", """                    if: Operations\\list_node_index_to_int\\skipped(list list\\waiting list\\slot) != 0
                        return: -1
                    list\\waiting := 0
                    list\\slot := 0U
                    return: 0
                return: unfinished()
""")
# the empty position between two neighbouring signs is the left operand of the second
once("""                    list\\holder := list\\waiting
                    list\\index := list\\slot
                    list\\last := slots[list\\slot]
""", """                    if: Operations\\list_node_index_to_int\\skipped(list list\\waiting list\\slot) != 0
                        return: -1
                    list\\holder := list\\waiting
                    list\\index := list\\slot
                    list\\last := slots[list\\slot]
""")
# a sign of two with no operand before it: its first position is skipped, it waits for the second
once("""                list\\slot := 1U
                return: Operations\\list_node_to_int\\modified(list made)
            # a sign between two operands""", """                list\\slot := 1U
                if: Operations\\list_node_index_to_int\\skipped(list made 0U) != 0
                    return: -1
                return: Operations\\list_node_to_int\\modified(list made)
            # a sign between two operands""")
path.write_bytes(text.replace("\n", nl).encode("utf-8"))

# the tests that counted on a new Structure's fields being records already: the atoms they name are their own now
path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/names.lm2"
if path.exists():
    data = path.read_bytes()
    nl = "\r\n" if b"\r\n" in data else "\n"
    text = data.decode("utf-8").replace("\r\n", "\n")
    once("""        slots :@@ (cast: (@@) data\\storage)
""", """        slots :@@ (cast: (@@) data\\storage)
        # a new Structure's field holds nothing until it is set: the atoms named here are this test's own records
        slots[0] := (cast: (@) Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\absent_pointer(arena)))
        slots[1] := (cast: (@) Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\absent_pointer(arena)))
        if: slots[0] = 0 || slots[1] = 0
            return: 2
""")
    path.write_bytes(text.replace("\n", nl).encode("utf-8"))


def load(name):
    global path, text, nl
    path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests" / name
    if not path.exists():
        return False
    data = path.read_bytes()
    nl = "\r\n" if b"\r\n" in data else "\n"
    text = data.decode("utf-8").replace("\r\n", "\n")
    return True


def keep():
    path.write_bytes(text.replace("\n", nl).encode("utf-8"))


if load("graph_tables.lm2"):
    once("""        absent_type :@KernelLmx Types\\arena_item\\absent(arena Types\\arena_to_ref_lmx\\pointer(arena))
        if: Records\\value\\type_of((cast: (@byte) slots[0])) != absent_type || Types\\item\\bytes(absent_type) != 0U
            return: 3
        if: Records\\value\\type_of((cast: (@byte) slots[1])) != absent_type || Records\\value\\type_of((cast: (@byte) slots[2])) != absent_type || Records\\value\\type_of((cast: (@byte) slots[3])) != absent_type
            return: 22
""", """        # a new Structure's field holds nothing until its maker sets it
        if: slots[0] != 0 || slots[1] != 0 || slots[2] != 0 || slots[3] != 0
            return: 3
        absent_type :@KernelLmx Types\\arena_item\\absent(arena Types\\arena_to_ref_lmx\\pointer(arena))
""")
    keep()
if load("name_identity.lm2"):
    once("""            slots_b :@@ (cast: (@@) data_b\\storage)
""", """            slots_b :@@ (cast: (@@) data_b\\storage)
            # a new Structure's field holds nothing until it is set: the names below are bound to records of the test's own
            slots_a[0] := (cast: (@) Records\\arena_description\\fresh(child_a Types\\arena_to_ref_lmx\\absent_pointer(child_a)))
            slots_b[0] := (cast: (@) Records\\arena_description\\fresh(child_b Types\\arena_to_ref_lmx\\absent_pointer(child_b)))
            if: slots_a[0] = 0 || slots_b[0] = 0
                return: 22
""", 2)
    once("""            slots :@@ (cast: (@@) data\\storage)
            if: Names\\arena_slot_bytes_count\\bind(child @slots[0] "name" 4U) != 0
""", """            slots :@@ (cast: (@@) data\\storage)
            slots[0] := (cast: (@) Records\\arena_description\\fresh(child Types\\arena_to_ref_lmx\\absent_pointer(child)))
            if: slots[0] = 0
                return: 62
            if: Names\\arena_slot_bytes_count\\bind(child @slots[0] "name" 4U) != 0
""")
    keep()
if load("root_rows_interp2.lm2"):
    once("""            root :@KernelLmx Graph\\arena_parent_count\\create(home 0 2U)
            if: root = 0
                return: 0
""", """            root :@KernelLmx Graph\\arena_parent_count\\create(home 0 2U)
            if: root = 0
                return: 0
            # the two reserved cells of the root stay without a value: each takes its own record
            reserved :@@ (cast: (@@) root\\storage)
            reserved[0] := (cast: (@) Records\\arena_description\\fresh(home Types\\arena_to_ref_lmx\\absent_pointer(home)))
            reserved[1] := (cast: (@) Records\\arena_description\\fresh(home Types\\arena_to_ref_lmx\\absent_pointer(home)))
            if: reserved[0] = 0 || reserved[1] = 0
                return: 0
""", 2)
    keep()
print("applied fillers")
