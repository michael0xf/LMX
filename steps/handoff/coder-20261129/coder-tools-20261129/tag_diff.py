"""Do two generated text files differ only by renaming their generated type tags (L2S<16 hex>)?

    python tag_diff.py FILE_A FILE_B [STAGE_A STAGE_B]

The texts are split at the tags; the pieces between the tags must be equal one for one; each tag of A must always
meet the same tag of B (a consistent mapping, not necessarily one-to-one).
"""
import re
import sys
from pathlib import Path

TAG = re.compile(rb"L2S[0-9A-F]{16}")


def split(data):
    pieces, tags, at = [], [], 0
    for m in TAG.finditer(data):
        pieces.append(data[at:m.start()])
        tags.append(m.group(0))
        at = m.end()
    pieces.append(data[at:])
    return pieces, tags


def main():
    a = Path(sys.argv[1]).read_bytes().replace(b"\r\n", b"\n")
    b = Path(sys.argv[2]).read_bytes().replace(b"\r\n", b"\n")
    if len(sys.argv) > 4:
        a = a.replace(sys.argv[3].encode(), b"STAGE")
        b = b.replace(sys.argv[4].encode(), b"STAGE")
    la, lb = a.split(b"\n"), b.split(b"\n")
    raw = sum(1 for x, y in zip(la, lb) if x != y) + abs(len(la) - len(lb))
    pa, ta = split(a)
    pb, tb = split(b)
    print("lines %d / %d; differing lines as is: %d; tags: A %d, B %d" % (len(la), len(lb), raw, len(ta), len(tb)))
    if len(pa) != len(pb):
        print("the number of tags differs: the files differ beyond tag renaming")
        return
    bad = [i for i in range(len(pa)) if pa[i] != pb[i]]
    print("pieces between the tags: %d; unequal pieces: %d" % (len(pa), len(bad)))
    forward, backward = {}, {}
    for x, y in zip(ta, tb):
        if forward.setdefault(x, y) != y or y in backward and backward[y] != x:
            print("inconsistent tag correspondence: %s -> %s and %s" % (x, forward[x], y))
            return
        backward[y] = x
    changed = sorted((x, y) for x, y in forward.items() if x != y)
    print("tag correspondence consistent and one-to-one; tags: %d; renamed: %d" % (len(forward), len(changed)))
    for x, y in changed[:20]:
        i = ta.index(x)
        print("  %s -> %s  followed by %r" % (x.decode(), y.decode(), pa[i + 1][:60].decode("ascii", "replace")))
    for i in bad[:5]:
        print("  A: " + pa[i][:200].decode("ascii", "replace"))
        print("  B: " + pb[i][:200].decode("ascii", "replace"))


if __name__ == "__main__":
    main()
