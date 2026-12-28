# apply.py KERNELFOLDER: one hash of an address in the kernel (mac-sonnet, 28 December; opus). The walk's set of a collection and the tables of addresses of
# the copier and of the writer call Names\address_to_size_t\hash (kernel/names.lm2), which the table of names already uses
import pathlib, sys

K = pathlib.Path(sys.argv[1]) / 'kernel'


def swap(name, old, new, times):
    p = K / name
    s = p.read_bytes().decode('utf-8')
    if s.count(old) != times:
        sys.exit('%s: %d places, %d expected: %s' % (name, s.count(old), times, old.splitlines()[0]))
    p.write_bytes(s.replace(old, new).encode('utf-8'))


# the collector: the low bits of (a >> 4) ^ (a >> 12) fall together for records laid evenly, and linear probing then walks long runs
swap('collection.lm2',
     '                address :uintptr_t (cast: (uintptr_t) value)\n                at :size_t ((cast: (size_t) ((address >> 4U) ^ (address >> 12U))) & set\\mask)\n',
     '                at :size_t (Names\\address_to_size_t\\hash(value) & set\\mask)\n', 1)
# a product's low bits depend on the low bits of the address alone
swap('address_table.lm2', '(((cast: (size_t) met[i]) >> 3U) * 2654435761U) & (room - 1U)', 'Names\\address_to_size_t\\hash(met[i]) & (room - 1U)', 1)
swap('address_table.lm2', '(((cast: (size_t) address) >> 3U) * 2654435761U) & (table\\table_room - 1U)', 'Names\\address_to_size_t\\hash(address) & (table\\table_room - 1U)', 2)
swap('graph_walk.lm2', '(((cast: (size_t) met[i]) >> 3U) * 2654435761U) & (room - 1U)', 'Names\\address_to_size_t\\hash(met[i]) & (room - 1U)', 1)
swap('graph_walk.lm2', '(((cast: (size_t) address) >> 3U) * 2654435761U) & mask', 'Names\\address_to_size_t\\hash((cast: (@) address)) & mask', 1)
print('one hash of an address: collection, address_table, graph_walk')
