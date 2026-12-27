#!/usr/bin/env python3
# A document read by `sys.fromLmx` is read as this platform reads it: a suffixed integer that C types by the platform (`2147483648L`) is a record of its declared TYPE, as `9L` is
# (mac-opus; the Builder keeps such a declaration unsettled so that the C written for a program is one for every platform, and a document has no C).   python3 -B apply.py TREE
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("literal.lm2", [(
    '''        arena_literal_text_count:
''', '''        arena_structure_to_int_platformed:
            arena :@KernelArena
            structure :@KernelLmx
            return: int
            # every unsettled declaration of a 64-bit integer whose suffixed spelling this platform's TYPE holds becomes its record, in the Structures of the document; 0, or 1 without memory
            read:
                cells :@@ (cast: (@@) structure\\storage)
                at :size_t 0U
                while: at < length(structure)
                    held :@byte (cast: (@byte) cells[at])
                    if: held = 0 || Records\\value\\type_of(held) != Types\\arena_to_ref_lmx\\structure(arena)
                        at := at + 1U
                        continue
                    child :@KernelLmx (cast: (@KernelLmx) held)
                    declared :@KernelLmx 0
                    head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared)
                    if: head = 0
                        if: child\\parent = structure && Literal\\arena_structure_to_int_platformed\\read(arena child) != 0
                            return: 1
                        at := at + 1U
                        continue
                    made :@byte 0
                    if: length(child) >= 3U && declared != 0 && Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\characters(arena)
                        type :@KernelLmx Types\\arena_spelling\\system(arena head)
                        value_at :@@ (cast: (@@) child\\storage) + 2U
                        value :@byte (cast: (@byte) value_at@)
                        # a minus before the number is a node of its own over the spelling
                        negated :int 0
                        if: value != 0 && Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\structure(arena) && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena value_at) "-") != 0 && length((cast: (@KernelLmx) value)) = 1U
                            value := (cast: (@byte) ((cast: (@@) ((cast: (@KernelLmx) value))\\storage))[0])
                            negated := 1
                        if: type != 0 && value != 0 && Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\literal_spelling(arena)
                            made := Literal\\arena_type_literal_negated_to_ref_byte\\here(arena type value negated)
                    if: made != 0
                        cells[at] := (cast: (@) made)
                        if: Names\\arena_slot_record\\rename(arena cells + at declared) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        arena_type_literal_negated_to_ref_byte:
            arena :@KernelArena
            type :@KernelLmx
            literal :@byte
            negated :int
            return: @byte
            # the record of that TYPE holding the suffixed integer spelled, where the TYPE is an integer of eight bytes on this platform and holds it; 0 otherwise
            here:
                class :@KernelLmx Types\\item_to_ref_lmx\\numeric(type)
                unsigned_type :int (cast: (int) (class != 0 && class = Types\\arena_to_ref_lmx\\unsigned_class(arena)))
                if: class = 0 || (class != Types\\arena_to_ref_lmx\\signed_class(arena) && unsigned_type = 0) || Types\\item\\bytes(type) != sizeof(ulonglong)
                    return: 0
                held :@@ (cast: (@@) literal)
                characters :@KernelLmx (cast: (@KernelLmx) held@)
                const: text :@char (cast: (@char) characters\\storage)
                count :size_t length(characters)
                skip :size_t 0U
                if: count > 1U && text[0] = '-'
                    skip := 1U
                negative :int (cast: (int) ((skip != 0U) != (negated != 0)))
                radix :uint 0U
                value :ulonglong 0
                suffix :int 0
                if: Literal\\text_count_radix_value_suffix\\integer(text + skip count - skip @radix @value @suffix) != 1 || suffix < 2
                    return: 0
                if: unsigned_type = 0 && value > 9223372036854775807ULL + (cast: (ulonglong) negative)
                    return: 0
                if: negative != 0
                    value := 0ULL - value
                return: Records\\arena_description_source\\write(arena type (cast: (@) @value))
        ---
        arena_literal_text_count:
''', 1)])

edit("sys.lm2", [(
    '''            return: L1Graph\\arena_bytes_count\\read(arena (cast: (@char) operand\\storage) length(operand))
''', '''            document :@KernelLmx L1Graph\\arena_bytes_count\\read(arena (cast: (@char) operand\\storage) length(operand))
            if: document != 0 && Literal\\arena_structure_to_int_platformed\\read(arena document) != 0
                return: 0
            return: document
''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a suffixed 64-bit integer of a document is a record on this platform")
