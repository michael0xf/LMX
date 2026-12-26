# apply.py (haiku, case len_sys_name): the written identifier of sys.name(identifier), given to an Array input, is made a local Array as a written literal is (LMX_semantics 13.8, :2426); before this change the translator wrote its bytes as a C string ("foo") in the call.
# Anchored blocks in walk.lm2; each old text must occur exactly once; a second run changes nothing.
# Usage: python apply.py PATH/TO/lmx-dev/kernel-3/kernel
import os, sys

BLOCKS = [
    # array_local: the frame sys.name(word) is a written literal for the local Array (the copy of its text), not a declaration cell
    (r'''                # a written literal given to an Array input is no holder of cells (state_slot_literal_to_int actual)
                written_literal :int (cast: (int) (from_cell != 0 && (Printer\arena_place\field(arena slot) = Printer\field\record || Printer\arena_place\field(arena slot) = Printer\field\literal || Printer\arena_place\field(arena slot) = Printer\field\square)))
''',
     r'''                # a written literal given to an Array input is no holder of cells (state_slot_literal_to_int actual); so is the written identifier of sys.name (LMX_semantics 13.8), which the actual takes as a literal does
                written_literal :int (cast: (int) (from_cell != 0 && (Printer\arena_place\field(arena slot) = Printer\field\record || Printer\arena_place\field(arena slot) = Printer\field\literal || Printer\arena_place\field(arena slot) = Printer\field\square || (Printer\arena_place\field(arena slot) = Printer\field\frame && Names\arena_slot\lookup(arena slot) != 0 && Walk\lmx_text_to_int\among(Names\arena_slot\lookup(arena slot) "sys.name") != 0 && Walk\state_identifier_to_ref_lmx\written(state slot) != 0))))
'''),
    # bind_write: the given sys.name word is no named Array, so the literal route makes its local (state_slot_literal_to_int actual)
    (r'''                            if: Printer\arena_place\field(arena given_slot) = Printer\field\atom || Printer\arena_place\field(arena given_slot) = Printer\field\frame
                                had_array := Walk\state_array_of_to_ref_lmx\of(state given_slot)
''',
     r'''                            # the written identifier of sys.name is no named Array: as a written literal it is made a local Array (state_slot_literal_to_int actual; LMX_semantics 13.8)
                            sys_given :int (cast: (int) (Printer\arena_place\field(arena given_slot) = Printer\field\frame && Names\arena_slot\lookup(arena given_slot) != 0 && Walk\lmx_text_to_int\among(Names\arena_slot\lookup(arena given_slot) "sys.name") != 0 && Walk\state_identifier_to_ref_lmx\written(state given_slot) != 0))
                            if: sys_given = 0 && (Printer\arena_place\field(arena given_slot) = Printer\field\atom || Printer\arena_place\field(arena given_slot) = Printer\field\frame)
                                had_array := Walk\state_array_of_to_ref_lmx\of(state given_slot)
'''),
    # state_slot_literal_to_int actual: the sys.name frame is accepted as a source of the local, as a literal is
    (r'''                else:
                    if: field != Printer\field\record && field != Printer\field\literal
                        return: -1
''',
     r'''                else:
                    # the written identifier of sys.name is written as a literal is (LMX_semantics 13.8): its bytes are the text of the local Array that the literal route makes here
                    sys_given :int (cast: (int) (field = Printer\field\frame && Names\arena_slot\lookup(arena slot) != 0 && Walk\lmx_text_to_int\among(Names\arena_slot\lookup(arena slot) "sys.name") != 0 && Walk\state_identifier_to_ref_lmx\written(state slot) != 0))
                    if: field != Printer\field\record && field != Printer\field\literal && sys_given = 0
                        return: -1
'''),
]

path = os.path.join(sys.argv[1], 'walk.lm2')
text = open(path, encoding='utf-8', newline='').read()
changed = 0
for number, (old, new) in enumerate(BLOCKS, 1):
    if text.count(new) >= 1:
        continue
    count = text.count(old)
    assert count == 1, f'block {number}: old text occurs {count} times, expected 1'
    text = text.replace(old, new)
    changed += 1
if changed == 0:
    print('already applied; nothing changed')
else:
    open(path, 'w', encoding='utf-8', newline='').write(text)
    print('applied', changed, 'of', len(BLOCKS), 'blocks to', path)
