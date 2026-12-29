"""A collection asks once whose an address is (mac, 29 December, for 233; opus, plan item 58: cheaper collection, no new rule).

About nine times a marked record the collector asks which chunk holds an address, 81 % of them «is it in the judged part» before a
push (mac/letter-profile/RESULTS.md). Here:
- the chunk of the last answer is tried first: the records of a graph lie together;
- a push of a record met already returns at once, before any question; a new one is asked once, and its owned region is looked up in the
  chunk so found;
- `scan` does not ask again what `push` asked before queueing;
- `shallow` asks for the chunk of the record's head once and keeps that chunk; `push` of the TYPE does its own question.
Nothing else changes: the same chunks are marked and swept. It goes over base232 (232bac907).

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

folder = pathlib.Path(sys.argv[1])


def lay(name, swaps):
    path = folder / name
    raw = path.read_bytes()
    text = raw.decode('utf-8').replace('\r\n', '\n')
    for old, new in swaps:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    path.write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw else text).encode('utf-8'))


lay('layout.lm2', [
    ('''            # 1 where the walk enters the sealed chunks as well: the walk of an attach, whose sealed records travel with the rest
            eternal :@int
''', '''            # 1 where the walk enters the sealed chunks as well: the walk of an attach, whose sealed records travel with the rest
            eternal :@int
            # the chunk of the last answer of state_chunk\\find: the records of a graph lie together
            last :@@
'''),
])
lay('collection.lm2', [
    ('''                    fields\\eternal := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
''', '''                    fields\\eternal := RuntimeRecords\\arena_value_to_ref_int\\make(scratch 0)
                    fields\\last := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch 0)
'''),
    ('''                fields :@CollectionFields (cast: (@CollectionFields) state\\storage)
                chunk :@KernelChunk Arena\\arena_address_count_to_ref_KernelChunk\\probe((cast: (@KernelArena) (fields\\arena)@), address, count)
                if: chunk = 0 || (chunk\\sealed != 0 && (fields\\eternal)@ = 0)
                    return: 0
                offset :size_t (cast: (size_t) ((cast: (uintptr_t) address) - (cast: (uintptr_t) chunk\\bytes)))
                if: offset > chunk\\used || count > chunk\\used - offset
                    return: 0
                return: chunk
''', '''                fields :@CollectionFields (cast: (@CollectionFields) state\\storage)
                # the chunk of the last answer first
                last :@KernelChunk (cast: (@KernelChunk) (fields\\last)@)
                if: last != 0 && (cast: (uintptr_t) address) >= (cast: (uintptr_t) last\\bytes)
                    behind :size_t (cast: (size_t) ((cast: (uintptr_t) address) - (cast: (uintptr_t) last\\bytes)))
                    if: behind <= last\\used && count <= last\\used - behind
                        return: last
                chunk :@KernelChunk Arena\\arena_address_count_to_ref_KernelChunk\\probe((cast: (@KernelArena) (fields\\arena)@), address, count)
                if: chunk = 0 || (chunk\\sealed != 0 && (fields\\eternal)@ = 0)
                    return: 0
                offset :size_t (cast: (size_t) ((cast: (uintptr_t) address) - (cast: (uintptr_t) chunk\\bytes)))
                if: offset > chunk\\used || count > chunk\\used - offset
                    return: 0
                (fields\\last)@ := (cast: (@) chunk)
                return: chunk
'''),
    ('''                if: (cast: (uintptr_t) value) < sizeof(@)
                    return: 0
                if: state_address\\swept(state value) = 0
                    return: 0
                # a pointer into the storage of an Array holds the Array, which holds its storage, its length and its parent
                region :@KernelOwned Arena\\arena_address_to_ref_KernelOwned\\held((cast: (@KernelArena) (fields\\arena)@), (cast: (@byte) value))
                held :@ value
''', '''                if: (cast: (uintptr_t) value) < sizeof(@)
                    return: 0
                # a record met already was judged then
                if: set_value\\contains((cast: (@KernelSet) (fields\\queue)@), value) != 0
                    return: 0
                chunk :@KernelChunk state_chunk\\find(state, (cast: (@byte) value), 0U)
                if: chunk = 0
                    return: 0
                # a pointer into the storage of an Array holds the Array, which holds its storage, its length and its parent
                region :@KernelOwned Arena\\chunk_address_to_ref_KernelOwned\\find(chunk, (cast: (@byte) value))
                held :@ value
'''),
    ('''                if: value = (cast: (@byte) arena\\root)
                    return: 0
                if: state_address\\swept(state value) = 0
                    return: 0
                if: shallow() != 0
''', '''                if: value = (cast: (@byte) arena\\root)
                    return: 0
                # every value of the queue passed the question of push
                if: shallow() != 0
'''),
    ('''                if: value = 0 || (cast: (uintptr_t) value) < sizeof(@)
                    return: 1
                if: state_address\\swept(state value) = 0
                    return: 0
''', '''                if: value = 0 || (cast: (uintptr_t) value) < sizeof(@)
                    return: 1
'''),
    ('''                if: ((cast: (uintptr_t) value) % sys.alignof(@)) != 0U
                    return: 1
                prefix :@byte (value - sizeof(@))
                if: state_chunk\\find(state prefix sizeof(@)) = 0
                    return: 1
''', '''                if: ((cast: (uintptr_t) value) % sys.alignof(@)) != 0U
                    return: (cast: (int) (state_address\\swept(state value) != 0))
                prefix :@byte (value - sizeof(@))
                # an address of no judged chunk is not judged; one of a judged chunk whose head is not held there is a failure
                chunk :@KernelChunk state_chunk\\find(state prefix sizeof(@))
                if: chunk = 0
                    return: (cast: (int) (state_address\\swept(state value) != 0))
'''),
    ('''                if: state_address\\swept(state (cast: (@) type)) != 0 && state_value_ref_to_int\\push(state (cast: (@) type)) != 0
                    return: 1
                return: state_address_count\\keep(state, prefix, count + sizeof(@))
''', '''                if: state_value_ref_to_int\\push(state (cast: (@) type)) != 0
                    return: 1
                # the record stands where its head does: that chunk is kept, without asking again
                if: count + sizeof(@) <= chunk\\used - (cast: (size_t) ((cast: (uintptr_t) prefix) - (cast: (uintptr_t) chunk\\bytes)))
                    return: arena_set_value\\add((cast: (@KernelArena) (fields\\scratch)@), (cast: (@KernelSet) (fields\\chunks)@), chunk)
                return: 0
'''),
    ('''                if: width = 2U
                    return: RowTable\\arena_table_width_to_int\\settle(arena table 2U)
                return: Names\\arena_table_to_int\\settled_spellings(arena table)
''', '''                # a settled table may give a chunk back: the last answer is forgotten
                (context\\last)@ := 0
                if: width = 2U
                    return: RowTable\\arena_table_width_to_int\\settle(arena table 2U)
                return: Names\\arena_table_to_int\\settled_spellings(arena table)
'''),
])
