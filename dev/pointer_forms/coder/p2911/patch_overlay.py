r"""The tree overlay of a patch written against repository paths: the stage files of BASE_TREE with the patch's hunks
applied, at their tree paths, for overlay_tree.py (dev/leaf_writer/opus/l1).

    python -I -B dev/pointer_forms/coder/p2911/patch_overlay.py REPO PATCH BASE_TREE OUT_OVERLAY [SIDE_ROOT]

coder, 4 December 2026. A lead's tool to build a candidate from a patch that is not committed. The patch's file paths
are repository paths; each is mapped to its stage path by the overlay rule of the s5 line: `selfbuild/<rest>` is
`<rest>`, and a file of an overlay folder is the tail from its stage directory (`src`, `tools`, `tests`, `headers`,
`l1src`, `l2src`) on. Every hunk is applied to the bytes BASE_TREE holds at that path with exact context (no fuzz); a
hunk whose old lines are not found once is refused, and so is a path outside these families. With SIDE_ROOT (helper's
side copies at repository paths) each result is compared with the side copy byte for byte. OUT_OVERLAY is new: its
files go to overlay_tree.py as the last overlay.

A hunk line counts: the header `@@ -l,s +l,s @@` gives how many old and new lines follow; the lines of a hunk start
with ' ', '-' or '+', and a line `\ No newline at end of file` marks the end of the file for the line before it.
"""
import subprocess
import sys
from pathlib import Path

STAGE_DIRS = ("src", "tools", "tests", "headers")


def tree_path(repo_path):
    parts = repo_path.split("/")
    if parts[0] == "selfbuild":
        return "/".join(parts[1:])
    if parts[0] == "dev":
        for i in range(len(parts) - 2, 0, -1):
            if parts[i] in STAGE_DIRS and parts[i + 1] not in ("",):
                tail = parts[i:]
                if len(tail) >= 2:
                    return "/".join(tail)
    raise SystemExit("PATCH-OVERLAY-REFUSED: path outside the known families: " + repo_path)


def parse(text):
    """The sections of a unified diff: [(repo_path, [(old_start, old_count, new_start, new_count, [lines])], has_new_path)]."""
    rows = text.replace("\r\n", "\n").split("\n")
    if rows and rows[-1] == "":
        rows.pop()
    sections = []
    i = 0
    n = len(rows)
    while i < n:
        if not rows[i].startswith("--- "):
            i += 1
            continue
        if i + 1 >= n or not rows[i + 1].startswith("+++ "):
            i += 1
            continue
        old_path = rows[i][4:].split("\t")[0]
        new_path = rows[i + 1][4:].split("\t")[0]
        i += 2
        hunks = []
        while i < n and rows[i].startswith("@@"):
            head = rows[i].split(" ")
            old_start, old_count = head[1][1:].split(",") if "," in head[1] else (head[1][1:], "1")
            new_start, new_count = head[2][1:].split(",") if "," in head[2] else (head[2][1:], "1")
            old_left, new_left = int(old_count), int(new_count)
            body = []
            i += 1
            while i < n and (old_left > 0 or new_left > 0):
                row = rows[i]
                if row.startswith("\\"):
                    body.append(row)
                    i += 1
                    continue
                if row.startswith(" "):
                    old_left -= 1
                    new_left -= 1
                elif row.startswith("-"):
                    old_left -= 1
                elif row.startswith("+"):
                    new_left -= 1
                else:
                    raise SystemExit("PATCH-OVERLAY-REFUSED: a hunk ended early at: " + row[:80])
                body.append(row)
                i += 1
            if old_left != 0 or new_left != 0:
                raise SystemExit("PATCH-OVERLAY-REFUSED: hunk counts do not close in " + old_path)
            hunks.append((int(old_start), int(old_count), int(new_start), int(new_count), body))
        path = new_path if old_path == "/dev/null" else old_path
        sections.append((path.lstrip("a").lstrip("/") if path.startswith("a/") else path, hunks, old_path != "/dev/null"))
    return sections


def apply(data, hunks):
    """data: bytes of the base file; returns the bytes of the patched file."""
    text = data.decode("utf-8")
    trailing = text.endswith("\n")
    lines = text.split("\n")
    if trailing:
        lines.pop()
    delta = 0
    new_trailing = None
    for old_start, old_count, new_start, new_count, body in hunks:
        old_seq, new_seq = [], []
        for row in body:
            if row.startswith("\\"):
                continue
            mark, content = row[0], row[1:]
            if mark == " ":
                old_seq.append(content)
                new_seq.append(content)
            elif mark == "-":
                old_seq.append(content)
            else:
                new_seq.append(content)
        if body[-1].startswith("\\"):
            last = [row for row in body if not row.startswith("\\")][-1]
            new_trailing = not (last[0] == "-")
        want = old_start - 1 + delta if old_count > 0 else old_start + delta
        hits = []
        for at in range(max(0, want - 300), min(len(lines), want + 301)):
            if lines[at:at + len(old_seq)] == old_seq:
                hits.append(at)
        if len(hits) != 1:
            raise SystemExit("PATCH-OVERLAY-REFUSED: the old lines of a hunk are found %d times (expected 1) near line %d" % (len(hits), old_start))
        at = hits[0]
        lines[at:at + len(old_seq)] = new_seq
        delta += len(new_seq) - len(old_seq)
    if new_trailing is None:
        new_trailing = trailing
    return ("\n".join(lines) + ("\n" if new_trailing else "")).encode("utf-8")


def main():
    repo, patch, base, out = (Path(p) for p in sys.argv[1:5])
    side = Path(sys.argv[5]) if len(sys.argv) > 5 else None
    if out.exists():
        raise SystemExit("PATCH-OVERLAY-REFUSED: the output folder exists: %s" % out)
    sections = parse(Path(patch).read_text(encoding="utf-8"))
    written = 0
    same = differ = absent = 0
    for path, hunks, existing in sections:
        if not existing:
            raise SystemExit("PATCH-OVERLAY-REFUSED: a new file is not supported here: " + path)
        rel = tree_path(path)
        source = base / rel
        origin = "tree"
        if source.is_file():
            data = source.read_bytes()
        elif path.startswith("selfbuild/"):
            # A partial tree holds only the overlay files; the other inputs come from selfbuild/ of the checkout at HEAD.
            data = subprocess.run(["git", "-C", str(repo), "show", "HEAD:" + path], capture_output=True, check=True).stdout
            origin = "HEAD"
        else:
            raise SystemExit("PATCH-OVERLAY-REFUSED: the base tree does not hold %s (%s)" % (rel, path))
        result = apply(data, hunks)
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(result)
        written += 1
        note = ""
        if side is not None:
            copy = side / path
            if copy.is_file():
                if copy.read_bytes() == result:
                    same += 1
                    note = "side copy equal"
                else:
                    differ += 1
                    note = "SIDE COPY DIFFERS"
            else:
                absent += 1
                note = "no side copy"
        print("%-58s %2d hunks base %-4s %s" % (rel, len(hunks), origin, note))
    print("files written: %d | side copies equal %d, differ %d, absent %d" % (written, same, differ, absent))


if __name__ == "__main__":
    main()
