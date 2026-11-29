# coder: independent verification of an applied documentation part: every file of the packet's folder must exist in
# the working tree at the target path byte for byte, and the target must hold no file the packet does not.
#   python -I docs_verify_copy.py PACKET_FOLDER TARGET_FOLDER
import hashlib
import os
import sys

packet, target = sys.argv[1:3]


def listing(root):
    found = {}
    for base, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d != '.git')
        for name in names:
            full = os.path.join(base, name)
            found[os.path.relpath(full, root).replace('\\', '/')] = hashlib.sha256(open(full, 'rb').read()).hexdigest()
    return found


source, applied = listing(packet), listing(target)
missing = sorted(set(source) - set(applied))
extra = sorted(set(applied) - set(source))
differ = sorted(name for name in set(source) & set(applied) if source[name] != applied[name])
bad_eol = sorted(name for name, digest in applied.items() if b'\r' in open(os.path.join(target, name), 'rb').read())
print('packet files %d | applied files %d | equal %d | missing %d | extra %d | differing %d | with CR %d' % (
    len(source), len(applied), len(source) - len(missing) - len(differ), len(missing), len(extra), len(differ), len(bad_eol)))
for title, names in (('missing', missing), ('extra', extra), ('differing', differ), ('with CR', bad_eol)):
    for name in names[:10]:
        print('   %s: %s' % (title, name))
