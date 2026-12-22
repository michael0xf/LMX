#!/usr/bin/env python3
"""make_steps.py (helper, 22 December 2026): the three steps of the change to the kernel sources, each made from the pristine
sources of BASE (main at 81b224b20), one step at a time, so that each step can be measured alone: the tree of a step carries
only that step's edits.

  step1  types.lm2 arena_bytes_description\\get asks the spelling table of the canonical arena first (names.lm2: the new
         group arena_spellings, which reads the table that is there and never makes one). No table: the search decides, as
         before. A table without the text: 0 at once. The text is in it: the search of the 33 names, as today.
  step2  names.lm2 the address table keeps the key of each row beside the row: two words a slot, the key first, sized with the
         table (arena_pairs_to_ref_name_index). The spelling table is unchanged (one word a slot).
  step3  printer.lm2 (Printer\\arena_place\\field) hands the name it has found to Builder\\arena_place_named_declared_to_ref_lmx\\head;
         builder.lm2 keeps head as it was (its callers, walk.lm2 among them, are unchanged): head looks the name up and calls
         the named reader, which is the rest of head.

usage: make_steps.py PRISTINE_DIR OUT_DIR
  PRISTINE_DIR  the four files of BASE as git has them (names.lm2, types.lm2, printer.lm2, builder.lm2; LF, as git stores them)
  OUT_DIR       the folder steps/: writes OUT_DIR/stepN/kernel-3/kernel/<file>.lm2, LF as in git
"""
import os
import sys


def load(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8').replace('\r\n', '\n')


def replace_once(text, old, new, label):
    found = text.count(old)
    if found != 1:
        sys.exit('%s: expected one match, found %d: %r' % (label, found, old[:90]))
    return text.replace(old, new)


def save(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(text.encode('utf-8'))


def step1(pristine, out):
    names = load(os.path.join(pristine, 'names.lm2'))
    types = load(os.path.join(pristine, 'types.lm2'))
    names = replace_once(names, r'''    # The names chain of an arena: its rows, one self-row for each spelling it names. chain_spelling finds the spelling of a text
''', r'''    # the spelling table of an arena, read by the arenas that other arenas read: the table that is there, or 0 where none is made yet;
    # it is never made here, so a caller that gets 0 searches the rows as before
    arena_spellings:
        arena :@KernelArena
        return: @KernelNameIndex
        held:
            if: arena = 0 || arena\root = 0
                return: 0
            roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
            table :@KernelNameIndex (cast: (@KernelNameIndex) (roots\spellings_index)@)
            return: table
    ---
    # The names chain of an arena: its rows, one self-row for each spelling it names. chain_spelling finds the spelling of a text
''', 'names step1')
    types = replace_once(types, r'''            canonical :@KernelArena Types\arena_to_ref_KernelArena\canonical(arena)
            if: canonical = 0
                return: 0
            roots :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
''', r'''            canonical :@KernelArena Types\arena_to_ref_KernelArena\canonical(arena)
            if: canonical = 0
                return: 0
            # the spelling table of the canonical arena, made at its start and read here without a write, holds the spelling of each of
            # its names, the names of the system TYPEs among them: a spelling it does not hold names no system TYPE, so the 33 names are
            # not searched for it. Where the arena has no table of spellings yet, the search below decides: no table and no such text
            # are two different answers
            spellings :@KernelNameIndex Names\arena_spellings\held(canonical)
            if: spellings != 0 && Names\name_index_text\find(spellings spelled count) = 0
                return: 0
            roots :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
''', 'types step1')
    save(os.path.join(out, 'step1', 'kernel-3', 'kernel', 'names.lm2'), names)
    save(os.path.join(out, 'step1', 'kernel-3', 'kernel', 'types.lm2'), types)


def step2(pristine, out):
    names = load(os.path.join(pristine, 'names.lm2'))
    names = replace_once(names, r'''    name_index_row:
''', r'''    # a table of slots slots, a power of two, that keeps the key of each row beside the row: two words a slot, the key first and then
    # the row, all empty (an arena's bytes are not zeroed); 0 where there is no memory. The address table is made by it; the spelling
    # table keeps one word a slot
    arena_pairs_to_ref_name_index:
        arena :@KernelArena
        slots :size_t
        return: @KernelNameIndex
        create:
            index :@KernelNameIndex (cast: (@KernelNameIndex) Arena\arena_count_alignment\allocate(arena sizeof(KernelNameIndex) sys.alignof(KernelNameIndex)))
            if: index = 0
                return: 0
            index\slots := (cast: (@@) Arena\arena_count_alignment\allocate(arena, 2U * slots * sizeof(@), sys.alignof(@)))
            if: index\slots = 0
                return: 0
            Memory\destination_value_count\fill(index\slots, 0, 2U * slots * sizeof(@))
            index\count := 0U
            index\mask := slots - 1U
            return: index
    ---
    name_index_row:
''', 'names step2 group')
    names = replace_once(names, r'''        put_address:
            fields :@KernelAssociationFields (cast: (@KernelAssociationFields) row\storage)
            at :size_t (Names\address_to_size_t\hash((fields\key)@) & index\mask)
            tries :size_t 0U
            while: tries <= index\mask
                held :@KernelLmx (cast: (@KernelLmx) index\slots[at])
                if: held = 0
                    index\slots[at] := row
                    index\count := index\count + 1U
                    return: 0
                other :@KernelAssociationFields (cast: (@KernelAssociationFields) held\storage)
                if: (other\key)@ = (fields\key)@
                    return: 0
                at := (at + 1U) & index\mask
                tries := tries + 1U
            return: 1
''', r'''        put_address:
            fields :@KernelAssociationFields (cast: (@KernelAssociationFields) row\storage)
            key :@ (fields\key)@
            at :size_t (Names\address_to_size_t\hash(key) & index\mask)
            tries :size_t 0U
            while: tries <= index\mask
                stored :@ (cast: (@) index\slots[2U * at])
                if: stored = 0
                    index\slots[2U * at] := key
                    index\slots[2U * at + 1U] := row
                    index\count := index\count + 1U
                    return: 0
                if: stored = key
                    return: 0
                at := (at + 1U) & index\mask
                tries := tries + 1U
            return: 1
''', 'names step2 put')
    names = replace_once(names, r'''        find:
            at :size_t (Names\address_to_size_t\hash(address) & index\mask)
            tries :size_t 0U
            while: tries <= index\mask
                held :@KernelLmx (cast: (@KernelLmx) index\slots[at])
                if: held = 0
                    return: 0
                fields :@KernelAssociationFields (cast: (@KernelAssociationFields) held\storage)
                if: (fields\key)@ = address
                    return: held
                at := (at + 1U) & index\mask
                tries := tries + 1U
            return: 0
''', r'''        find:
            at :size_t (Names\address_to_size_t\hash(address) & index\mask)
            tries :size_t 0U
            while: tries <= index\mask
                stored :@ (cast: (@) index\slots[2U * at])
                if: stored = 0
                    return: 0
                if: stored = address
                    row :@KernelLmx (cast: (@KernelLmx) index\slots[2U * at + 1U])
                    return: row
                at := (at + 1U) & index\mask
                tries := tries + 1U
            return: 0
''', 'names step2 find')
    names = replace_once(names, r'''            table := Names\arena_slots_to_ref_name_index\create(arena Names\size_t_to_size_t\room(Names\head_to_size_t\rows(roots\names)))
            if: table = 0
                return: 0
            row :@KernelLmx (cast: (@KernelLmx) (roots\names)@)
            while: row != 0
                if: Names\name_index_row\put_address(arena table row) != 0
''', r'''            table := Names\arena_pairs_to_ref_name_index\create(arena Names\size_t_to_size_t\room(Names\head_to_size_t\rows(roots\names)))
            if: table = 0
                return: 0
            row :@KernelLmx (cast: (@KernelLmx) (roots\names)@)
            while: row != 0
                if: Names\name_index_row\put_address(arena table row) != 0
''', 'names step2 addresses')
    names = replace_once(names, r'''            grown :@@ (cast: (@@) Arena\arena_count_alignment\allocate(arena, size * sizeof(@), sys.alignof(@)))
            if: grown = 0
                return: 1
            Memory\destination_value_count\fill(grown, 0, size * sizeof(@))
            old :@@ index\slots
            room :size_t (index\mask + 1U)
            index\slots := grown
            index\mask := size - 1U
            index\count := 0U
            at :size_t 0U
            while: at < room
                held :@KernelLmx (cast: (@KernelLmx) old[at])
                if: held != 0 && Names\name_index_row\put_address(arena index held) != 0
''', r'''            grown :@@ (cast: (@@) Arena\arena_count_alignment\allocate(arena, 2U * size * sizeof(@), sys.alignof(@)))
            if: grown = 0
                return: 1
            Memory\destination_value_count\fill(grown, 0, 2U * size * sizeof(@))
            old :@@ index\slots
            room :size_t (index\mask + 1U)
            index\slots := grown
            index\mask := size - 1U
            index\count := 0U
            at :size_t 0U
            while: at < room
                held :@KernelLmx (cast: (@KernelLmx) old[2U * at + 1U])
                if: held != 0 && Names\name_index_row\put_address(arena index held) != 0
''', 'names step2 widen')
    save(os.path.join(out, 'step2', 'kernel-3', 'kernel', 'names.lm2'), names)


def step3(pristine, out):
    builder = load(os.path.join(pristine, 'builder.lm2'))
    printer = load(os.path.join(pristine, 'printer.lm2'))
    builder = replace_once(builder, r'''            name :@KernelLmx Names\arena_slot\lookup(arena place)
            if: name = 0 || length(name) = 0U || Records\value\type_of((cast: (@byte) name)) != Types\arena_to_ref_lmx\characters(arena)
''', r'''            name :@KernelLmx Names\arena_slot\lookup(arena place)
            return: Builder\arena_place_named_declared_to_ref_lmx\head(arena place name declared)
    ---
    # the reader above for a place whose name the caller has looked up already: name is Names\arena_slot\lookup(arena place), and the
    # name is not looked up a second time (the printer's field has it); the rest is the reader above, unchanged
    arena_place_named_declared_to_ref_lmx:
        arena :@KernelArena
        place :@@
        name :@KernelLmx
        declared :@@KernelLmx
        return: @KernelLmx
        head:
            if: Records\value\type_of((cast: (@byte) place@)) != Types\arena_to_ref_lmx\structure(arena)
                return: 0
            if: name = 0 || length(name) = 0U || Records\value\type_of((cast: (@byte) name)) != Types\arena_to_ref_lmx\characters(arena)
''', 'builder step3')
    printer = replace_once(printer, r'''            if: Builder\arena_place_declared_to_ref_lmx\head(arena place 0) != 0
''', r'''            if: Builder\arena_place_named_declared_to_ref_lmx\head(arena place name 0) != 0
''', 'printer step3')
    save(os.path.join(out, 'step3', 'kernel-3', 'kernel', 'builder.lm2'), builder)
    save(os.path.join(out, 'step3', 'kernel-3', 'kernel', 'printer.lm2'), printer)


def main():
    pristine, out = sys.argv[1], sys.argv[2]
    step1(pristine, out)
    step2(pristine, out)
    step3(pristine, out)
    print('written: step1, step2, step3 under %s' % out)


if __name__ == '__main__':
    main()
