"""Compact the memory index MEMORY.md under the read limit without losing an entry.

    python compact_memory_index.py [--write]

Every entry stays reachable: kept entries stay in MEMORY.md with a shorter hook (cut at a word boundary; the full
text is in the topic file); the entries named in MOVE go verbatim into a second-level archive file, and MEMORY.md
keeps one pointer line to it. The moved ones are superseded role records and dated technical facts of closed steps.
"""
import io
import re
import sys
from pathlib import Path

MEMORY = Path("C:/Users/mtkra/.claude/projects/C--Nyasha-Planet-LMX/memory")
INDEX = MEMORY / "MEMORY.md"
ARCHIVE = MEMORY / "memory-archive-index-20261124b.md"
LIMIT = 17000
CAP_HEAD = 180          # bytes of hook for the first 10 entries
CAP = 78                # bytes of hook for the other kept entries
MOVE = (
    "Coordinator is Codex", "Routing: lead Codex FB", "Handover to Codex 2026-11-23", "Index slice 21.25 state",
    "Working-graph study", "Helper role setup", "Sonnet role restart", "W4 docs package 270 frozen",
    "L3 role records lived one turn", "Selftest crash is path length", "Selftest compiles predefs in",
    "Mail close quiescence", "Two clock samples as one", "PE hash is not code identity", "Stale build sources",
    "Two L2 trees", "L2 library open fails", "Arena array is chunk chain", "home != arena immutability",
    "build/ dates history", "mixa sees two kernel ABIs", "Activation plan is occurrence", "Numbers compare refs only",
    "Mutating debug API spec", "Graph reading superlinear", "Reachable lexical copies compound",
    "L2_PATH_FACTS witnesses receiving", "Header ordinals, call rings", "Delegate routine subtasks to Haiku",
    "New docs 2026-11-21: opus notes", "newdocs/ removed", "Edition 2026-11-22", "Packet 2026-11-23 (4) merge",
    "Step 21.25 operation sites", "Step 21.26: entry, receivers, path index",
)


def cut(hook, cap):
    data = hook.encode("utf-8")
    if len(data) <= cap:
        return hook
    text = data[:cap + 1].decode("utf-8", "ignore")
    mark = max(text.rfind("; "), text.rfind(", "), text.rfind(": "), text.rfind(" — "))
    if mark < cap // 2:
        mark = text.rfind(" ")
    if mark < cap // 2:
        mark = cap
    return text[:mark].rstrip(" ,;:—") + " …"


def main():
    lines = io.open(INDEX, encoding="utf-8").read().split("\n")
    entries = [line for line in lines if line.startswith("- [")]
    other = [line for line in lines if line.strip() and not line.startswith("- [")]
    kept, moved, unparsed = [], [], []
    for number, line in enumerate(entries):
        match = re.match(r"- \[(.*?)\]\((.*?)\)\s*—\s*(.*)$", line)
        if not match:
            unparsed.append(line)
            continue
        title, name, hook = match.groups()
        if not (MEMORY / name).exists():
            unparsed.append("MISSING FILE: " + line)
            continue
        if any((prefix in title) and not (prefix == "Edition 2026-11-22" and title != prefix) for prefix in MOVE):
            moved.append(line)
            continue
        cap = CAP_HEAD if len(kept) < 10 else CAP
        kept.append("- [%s](%s) — %s" % (title, name, cut(hook, cap)))
    pointer = ("- [Archive index b (2026-11-24)](%s) — %d pointers moved from this index on 2026-11-24 (superseded role "
               "records, closed steps); grep it and archive 20261123 before saying a fact is not recorded" % (ARCHIVE.name, len(moved)))
    text = "\n".join(other + kept + [pointer]) + "\n"
    size = len(text.encode("utf-8"))
    print("entries %d | kept %d | moved %d | unparsed %d | new index bytes %d (limit %d)" % (
        len(entries), len(kept), len(moved), len(unparsed), size, LIMIT))
    for line in unparsed:
        print("   UNPARSED:", line[:150])
    if "--write" in sys.argv:
        if size >= LIMIT or unparsed:
            raise SystemExit("not written")
        ARCHIVE.write_bytes(("# Archive index b: pointers moved from MEMORY.md on 2026-11-24\n\n"
                             "Verbatim lines of the main index: superseded role records and dated technical facts of closed steps.\n"
                             "Every file lives in this folder; grep here before saying a fact is not recorded.\n\n"
                             + "\n".join(moved) + "\n").encode("utf-8"))
        INDEX.write_bytes(text.encode("utf-8"))
        print("written")


if __name__ == "__main__":
    main()
