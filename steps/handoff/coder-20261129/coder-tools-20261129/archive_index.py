"""Move the index lines of given memory files from MEMORY.md into a new archive index file.

    python archive_index.py MEMORY.md OUT_ARCHIVE.md "archive title" "hook" NAME [NAME ...]
"""
import io
import sys


def main():
    index, out, title, hook = sys.argv[1:5]
    names = sys.argv[5:]
    lines = io.open(index, encoding="utf-8", newline="").read().split("\n")
    moved, kept = [], []
    for line in lines:
        target = None
        if line.startswith("- [") and "](" in line:
            target = line.split("](", 1)[1].split(")", 1)[0]
        if target in names:
            moved.append(line)
        else:
            kept.append(line)
    if len(moved) != len(names):
        raise SystemExit("found %d of %d lines" % (len(moved), len(names)))
    text = "---\nname: %s\ndescription: %s\nmetadata:\n  type: reference\n---\n\n" % (
        out.replace("\\", "/").rsplit("/", 1)[1][:-3], hook)
    text += "Index lines moved here on 2026-11-25 to keep MEMORY.md under its limit; the memory files themselves stay in the memory folder. %s\n\n" % title
    text += "\n".join(moved) + "\n"
    with io.open(out, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    at = kept.index(lines[19]) if lines[19] in kept else 20
    kept.insert(at, "- [Archive index d (2026-11-25)](%s) — %s" % (out.replace("\\", "/").rsplit("/", 1)[1], hook))
    with io.open(index, "w", encoding="utf-8", newline="") as handle:
        handle.write("\n".join(kept))
    print("moved %d lines; index %d bytes" % (len(moved), len("\n".join(kept).encode("utf-8"))))


if __name__ == "__main__":
    main()
