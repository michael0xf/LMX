#!/usr/bin/env python3
# dev/k3-work/mac-haiku/rename_units.py (mac-haiku, 23 December 2026): renames unit names in one LMX file, whole words only, so that
# each file's top-level names are its own (the acceptance puts the tests of a folder together, and two files that declare one name
# refuse each other). It prints the count of each replacement, and it writes the file back only when every pair is given.
#   python3 -B rename_units.py <file> <Old> <New> [<Old> <New> ...]
import re
import sys


def main(argv):
    if len(argv) < 3 or (len(argv) - 1) % 2:
        sys.exit('usage: rename_units.py <file> <Old> <New> [<Old> <New> ...]')
    path = argv[0]
    with open(path, encoding='utf-8', newline='') as handle:
        text = handle.read()
    for old, new in zip(argv[1::2], argv[2::2]):
        text, count = re.subn(r'\b' + re.escape(old) + r'\b', new, text)
        print('%s: %s -> %s, %d occurrence(s)' % (path, old, new, count))
    with open(path, 'w', encoding='utf-8', newline='') as handle:
        handle.write(text)


if __name__ == '__main__':
    main(sys.argv[1:])
