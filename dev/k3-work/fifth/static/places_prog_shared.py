# places_prog_shared.py TRANSLATION START (dumps of apply_places_prog.py): the records that one side holds at two places and the other at one. For each such place:
# the path by names, on each side, and the first place of the record that is reused. Then a count by the last name of the path and by what the record is (a text or not).
import sys, collections


def read(path):
    first, rows, stack = {}, [], []
    for line in open(path, encoding="utf-8", errors="replace"):
        w = line.rstrip("\n").split(" ")
        if not w or w[0] in ("chunk", "from", ""):
            continue
        depth, index = int(w[0]), int(w[1])
        label, text = "", None
        rest = " ".join(w[4:]) if len(w) > 4 else ""
        if rest.startswith("name="):
            label = rest[5:]
            if " text=" in label:
                label, text = label.split(" text=", 1)
        elif rest.startswith("text="):
            text = rest[5:]
        del stack[depth - 1:]
        stack.append((index, label))
        address = None if w[2] == "none" else int(w[2])
        if address is not None:
            first.setdefault(address, len(rows))
        rows.append((tuple(stack), None if address is None else first[address], label, text, None if len(w) < 4 or w[2] == "none" else int(w[3])))
    return rows


def named(path):
    return "/".join("%s%s" % (i, ("=" + n) if n else "") for i, n in path)


a, b = read(sys.argv[1]), read(sys.argv[2])
differs = [n for n in range(min(len(a), len(b))) if a[n][1] != b[n][1]]
print("lines %d / %d; held differently: %d" % (len(a), len(b), len(differs)))
kinds = collections.Counter()
for n in differs:
    ra, rb = a[n], b[n]
    structured = ra[4]
    kinds[(ra[2] or "(no name)", "structure" if structured else ("text" if ra[3] is not None else "other"))] += 1
for n in differs[:8]:
    ra, rb = a[n], b[n]
    print("at %s  [%s%s]" % (named(ra[0]), "structure " if ra[4] else "", ("text=" + ra[3]) if ra[3] is not None else ""))
    print("    translation: %s" % ("its own record" if ra[1] == n else "the record of " + named(a[ra[1]][0])))
    print("    start:       %s" % ("its own record" if rb[1] == n else "the record of " + named(b[rb[1]][0])))
print("by name and kind: %s" % ", ".join("%s %s: %d" % (k[0], k[1], v) for k, v in kinds.most_common(20)))
