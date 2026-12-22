"""Append cases to a reader-own-reference.txt: each case is (name, source, tree); the source is escaped as the check unescapes it (usage: add_cases.py REF CASES.py)."""
import sys
ref = sys.argv[1]
exec(open(sys.argv[2], encoding='utf-8').read())  # CASES
data = open(ref, 'rb').read()
for name, source, tree in CASES:
    escaped = source.replace('\\', '\\\\').replace('\t', '\\t').encode()
    record = b'== %s %d %d 0\n%s%s' % (name.encode(), len(escaped), len(tree.encode()), escaped, tree.encode())
    if (b'== %s ' % name.encode()) in data:
        raise SystemExit('already there: %s' % name)
    data += record
open(ref, 'wb').write(data)
print('added', len(CASES))
