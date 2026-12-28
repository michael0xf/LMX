"""The copy of a made Thread takes what its code names, in one pass (book 15.8.1; docs/spec/LMX_semantics :3151, :3234; COPIED-METHOD-ROW section 11).

A copy for a Thread carries the flag `lexical`. Where `context_structure\\filled` fills a Structure that begins a tree of its own (its parent is not copied, or is only a link
of the chain), the names its code reads and does not declare are sought from THAT Structure upward (`free_carry`, the nearest cell of each name, `independent` cuts) and
copied by the one map; the ancestor stays a link and takes what was copied. So a name read by a Structure reached by reference belongs to its own nearest owner, not to the
root's. A cell that holds a method (`frame`) is taken as a record is. `copy_free` no longer scans the root alone; `merge` and every other copy are byte for byte as before.

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])


def edit(name, pairs):
    p = kernel / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:120])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


edit('layout.lm2', [
    ('''            error :@int, external :@int, materialize :@int
''', '''            error :@int, external :@int, materialize :@int
            # 1 in the copy of a made Thread: what the code names lexically in an ancestor is copied by the one map (kernel/graph_transfer.lm2)
            lexical :@int
'''),
])

edit('graph_transfer.lm2', [
    ('''                fields\\materialize := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
''', '''                fields\\materialize := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
                fields\\lexical := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
'''),
    ('''                if: owner != 0 && checkpoint != 0 && context != 0
                    result := (cast: (@KernelLmx) context_value\\copy(context, (cast: (@byte) graph) 0))
                    if: result = 0 || GraphTransfer\\free_carry\\carried(context source graph) != 0 || GraphTransfer\\env\\pointers(context) != 0
''', '''                if: owner != 0 && checkpoint != 0 && context != 0
                    # a made Thread: the copy takes what its code names, wherever it stands (book 15.8.1)
                    of_thread :@TransferFields (cast: (@TransferFields) context\\storage)
                    (of_thread\\lexical)@ := 1
                    result := (cast: (@KernelLmx) context_value\\copy(context, (cast: (@byte) graph) 0))
                    if: result = 0 || GraphTransfer\\env\\pointers(context) != 0
'''),
    ('''                        above := above\\parent
                    ---
                return: 0
            # the cells of an ancestor copied as a link''', '''                        above := above\\parent
                    ---
                # a tree of its own begins here: the names its code reads from above are its own lexical ones (the parent is not copied, or is only a link)
                if: (fields\\lexical)@ != 0 && old\\parent != 0
                    held_above :@KernelLmx GraphTransfer\\context_row\\exact(context (cast: (@byte) old\\parent))
                    begins :int (cast: (int) (held_above = 0))
                    if: held_above != 0
                        of_above :@TransferPairFields (cast: (@TransferPairFields) held_above\\storage)
                        begins := (of_above\\linked)@
                    if: begins != 0 && GraphTransfer\\free_carry\\carried(context (cast: (@KernelArena) (fields\\source)@) old) != 0
                        (fields\\error)@ := 1
                        return: 1
                return: 0
            # the cells of an ancestor copied as a link'''),
    ('''                            if: form = Printer\\field\\record || form = Printer\\field\\declaration
                                its :@KernelLmx''', '''                            if: form = Printer\\field\\record || form = Printer\\field\\declaration || form = Printer\\field\\frame
                                its :@KernelLmx'''),
])

edit('walk.lm2', [
    ('''                # A LETTER TO A MADE THREAD MAY NAME ANY METHOD OF ITS STRUCTURE (`sys.thread(@S)`)''', '''                # A LETTER TO A MADE THREAD MAY NAME ANY METHOD OF ITS COPY (`sys.thread(@S)`)'''),
])
