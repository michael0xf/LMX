r"""Apply the changed LINES of a unified patch to a sibling copy of the file, ignoring the hunk context.

    python -I -B dev/pointer_forms/coder/p2911/mirror_hunks.py PATCH FILE

coder, 4 December 2026. For a file that another overlay carries in a different generation (the Linux delivery's copy of
tools/build.lm2): the patch's context lines do not match there, but its changed lines do. A replaced line (a `-` line
paired with the `+` line at the same rank of the hunk) must be found exactly once in FILE and is replaced by it; an
inserted line (a `+` line of a hunk without `-` lines) is written after the hunk's last context line before it, which
must be found exactly once. Any anchor not found exactly once refuses the whole run; FILE is written only when every
hunk applied. The file's line ends are kept.
"""
import sys

patch, name = sys.argv[1], sys.argv[2]


def parse(text):
    rows = text.replace("\r\n", "\n").split("\n")
    hunks = []
    i = 0
    while i < len(rows):
        if not rows[i].startswith("@@"):
            i += 1
            continue
        head = rows[i].split(" ")
        old_left = int(head[1].split(",")[1]) if "," in head[1] else 1
        new_left = int(head[2].split(",")[1]) if "," in head[2] else 1
        i += 1
        body = []
        while i < len(rows) and (old_left > 0 or new_left > 0):
            row = rows[i]
            if not row.startswith("\\"):
                if row.startswith(" "):
                    old_left -= 1
                    new_left -= 1
                elif row.startswith("-"):
                    old_left -= 1
                elif row.startswith("+"):
                    new_left -= 1
                else:
                    raise SystemExit("MIRROR-REFUSED: a hunk ended early near: " + row[:80])
            body.append(row)
            i += 1
        if old_left != 0 or new_left != 0:
            raise SystemExit("MIRROR-REFUSED: a hunk's counts do not close")
        hunks.append(body)
    return hunks


raw = open(name, "rb").read()
eol = "\r\n" if b"\r\n" in raw else "\n"
text = raw.decode("utf-8").replace("\r\n", "\n")
trailing = text.endswith("\n")
lines = text.split("\n")
if trailing:
    lines.pop()

applied = 0
for body in parse(open(patch, encoding="utf-8").read()):
    removed = [row[1:] for row in body if row.startswith("-")]
    added = [row[1:] for row in body if row.startswith("+")]
    # The anchor of a pure insertion: the last context row that stands BEFORE the first added row of the hunk.
    first_add = next((i for i, row in enumerate(body) if row.startswith("+")), len(body))
    context = [row[1:] for row in body[:first_add] if row.startswith(" ")]
    if removed:
        if len(added) < len(removed):
            raise SystemExit("MIRROR-REFUSED: a hunk removes more than it adds")
        for old, new in zip(removed, added):
            hits = [i for i, line in enumerate(lines) if line == old]
            if len(hits) != 1:
                raise SystemExit("MIRROR-REFUSED: an old line is found %d times: %s" % (len(hits), old[:90]))
            lines[hits[0]] = new
            applied += 1
            last = hits[0]
        extra = added[len(removed):]
        if extra:
            lines[last + 1:last + 1] = extra
            applied += len(extra)
    elif added:
        if not context:
            raise SystemExit("MIRROR-REFUSED: an insertion without an anchor line")
        hits = [i for i, line in enumerate(lines) if line == context[-1]]
        if len(hits) != 1:
            raise SystemExit("MIRROR-REFUSED: the anchor line is found %d times: %s" % (len(hits), context[-1][:90]))
        lines[hits[0] + 1:hits[0] + 1] = added
        applied += len(added)

out = "\n".join(lines) + ("\n" if trailing else "")
open(name, "wb").write(out.replace("\n", eol).encode("utf-8"))
print("mirror: %d line(s) applied to %s" % (applied, name[-70:]))
