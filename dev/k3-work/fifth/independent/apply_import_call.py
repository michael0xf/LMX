# apply_import_call.py KERNEL_FOLDER (a delta over apply_independent.py, 42ae5035b): an `import` frame is the directive only where it is no step of a path and each operand is a
# source's writing (a word, `@...`, a path of names). `S\import(a b)` is a call by name of a method called import, and the definition of such a method has statements below it.
import io, sys
K = sys.argv[1]
p = K + "/unit.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def sub(old, new):
    global s
    assert s.count(old) == 1, (old[:80], s.count(old))
    s = s.replace(old, new)
sub(r"""Printer\arena_name_word\equals(arena label "import") != 0
                            operands :@@ (cast: (@@) child\storage)
""", r"""Printer\arena_name_word\equals(arena label "import") != 0 && Unit\arena_node_child_to_int_import\directive(arena node child) != 0
                            operands :@@ (cast: (@@) child\storage)
""")
sub(r"""        arena_node_slot_to_int_import:
""", r"""        arena_node_child_to_int_import:
            arena :@KernelArena
            node :@KernelLmx
            child :@KernelLmx
            return: int
            # 1 where child, an `import` frame among the cells of node, is the directive
            directive:
                # a step of a path, `S\import(a)`, is a call by its name
                said :@KernelLmx Names\arena_address\lookup(arena (cast: (@) node))
                if: said != 0 && Printer\arena_name_word\equals(arena said "\\") != 0
                    return: 0
                cells :@@ (cast: (@@) child\storage)
                k :size_t 0U
                while: k < length(child)
                    if: Unit\arena_slot_to_int_import\source_written(arena cells + k) = 0
                        return: 0
                    k := k + 1U
                return: 1
        ---
        arena_slot_to_int_import:
            arena :@KernelArena
            slot :@@
            return: int
            # 1 where the operand at slot is written as a source: a word, the Frame `@` over one, or a path of words. A method called import has statements there
            source_written:
                if: Printer\arena_place\field(arena slot) = Printer\field\atom
                    return: 1
                if: Printer\arena_place\field(arena slot) != Printer\field\frame
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                inner :@KernelLmx (cast: (@KernelLmx) slot@)
                steps :@@ (cast: (@@) inner\storage)
                if: word != 0 && Printer\arena_name_word\equals(arena word "@") != 0
                    return: (cast: (int) (length(inner) = 1U && Unit\arena_slot_to_int_import\source_written(arena steps) != 0))
                if: word = 0 || Printer\arena_name_word\equals(arena word "\\") = 0
                    return: 0
                at :size_t 0U
                while: at < length(inner)
                    if: Printer\arena_place\field(arena steps + at) != Printer\field\atom
                        return: 0
                    at := at + 1U
                return: 1
        ---
        arena_node_slot_to_int_import:
""")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok a method called import is no directive")
