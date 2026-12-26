# apply_find.py KERNEL_FOLDER: slice 1 of the step by name (work_plan item 37; fable_pc, COMPILED-CODE-AND-THE-GRAPH): the one search that compiled
# code asks where it takes a step by name into a Structure known only while running. It only reads: the name's spelling is found, never interned, and
# fields are compared by the addresses of their names. By an anchor over 80b4601155 (222) or later.
import io, sys
K = sys.argv[1]
p = K + "/names.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
anchor = """        arena_structure_name_occurrence:
"""
assert s.count(anchor) == 1, s.count(anchor)
method = """        arena_structure_bytes_count:
            arena :@KernelArena
            structure :@KernelLmx
            bytes :@char
            count :size_t
            return: @@
            # THE STEP BY NAME into a Structure known only while running (LMX_semantics 9.1.4): the slot of its one field of that name, the name the
            # program's bytes. It creates nothing: a spelling the arena does not have is a field no Structure here has. No field of the name, or two,
            # fails at the access, in the interpreter's words and the translator's
            step:
                if: arena = 0 || structure = 0
                    Platform\\text\\abort("a dereference of a null pointer")
                name :@KernelLmx Names\\arena_bytes_count\\find(arena bytes count)
                slot :@@ 0
                if: name != 0
                    slot := Names\\arena_structure_name_index\\field(arena structure name 0U)
                if: slot = 0
                    c.fputs("the record that the pointer aims at has no field of this name: " c.stderr)
                    c.fwrite(bytes 1U count c.stderr)
                    Platform\\text\\abort("\\n")
                if: Names\\arena_structure_name_index\\field(arena structure name 1U) != 0
                    c.fputs("the name is declared more than once at this level; write (i)name: " c.stderr)
                    c.fwrite(bytes 1U count c.stderr)
                    Platform\\text\\abort("\\n")
                return: slot
            # as `step`, for a step after which the translator takes the field as a Structure (a further step, length, the address of a Structure): a field
            # that is no Structure holds a value, and a value read through such a step is not written yet
            held:
                slot_of :@@ Names\\arena_structure_bytes_count\\step(arena structure bytes count)
                if: slot_of@ = 0 || Records\\value\\type_of((cast: (@byte) slot_of@)) != Types\\arena_to_ref_lmx\\structure(arena)
                    c.fputs("a value read through a step by name is not written yet: " c.stderr)
                    c.fwrite(bytes 1U count c.stderr)
                    Platform\\text\\abort("\\n")
                return: slot_of
        ---
"""
s = s.replace(anchor, method + anchor)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok names: the step by name")
