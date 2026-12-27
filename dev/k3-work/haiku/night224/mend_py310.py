"""Mend 1 of night224 (haiku, 26 Dec 2026): WSL has Python 3.10, and cases.py calls hashlib.file_digest, which exists from 3.11.

The mend changes that one call in the night's own copy of cases.py into the same SHA-256 over the file's bytes, read in blocks.
Run: python3 -B mend_py310.py /tmp/k3-night224/scripts/cases.py   (a second run changes nothing).
"""
import sys

OLD = "        return hashlib.file_digest(h, 'sha256').hexdigest()\n"
NEW = ("        digest = hashlib.sha256()\n"
       "        for block in iter(lambda: h.read(1 << 20), b''):\n"
       "            digest.update(block)\n"
       "        return digest.hexdigest()\n")


def main(path):
    with open(path, encoding='utf-8') as f:
        text = f.read()
    count = text.count(OLD)
    if count != 1:
        print('mend 1: nothing to replace in', path, '(matches:', count, ')')
        return 0
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text.replace(OLD, NEW))
    print('mend 1: hashlib.file_digest replaced by the same SHA-256 loop in', path)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
