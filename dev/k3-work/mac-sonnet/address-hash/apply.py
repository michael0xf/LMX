# apply.py KERNELFOLDER: the walk's set of a collection takes the hash of an address that the kernel has (mac-sonnet, 28 December; opus):
# Names\address_to_size_t\hash of kernel/names.lm2, which the table of names uses. The other tables of addresses stay: the copier's cost is elsewhere (speed)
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
print('the collector asks Names\\address_to_size_t\\hash')
