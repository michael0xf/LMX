#!/usr/bin/env python3
"""Remove named method blocks from L2 kernel files (helper, 25 December 2026).

A method is found by content, never by line number. Its header is a line that holds
the label, a colon, and at most an end-of-line comment. Its block is that header plus
every following line indented deeper than the header, up to the first non-blank line
at the same or a smaller indent. Blank lines between blocks stay.

A label that heads more than one line of a file is an error: such a removal needs a
hand decision, so no method is removed by a guess.
"""
import re
import sys
from pathlib import Path


def indent_of(line):
    return len(line) - len(line.lstrip(" "))


def header_lines(lines, label):
    pattern = re.compile(r"^\s*" + re.escape(label) + r"\s*:\s*(#.*)?$")
    return [i for i, line in enumerate(lines) if pattern.match(line.rstrip("\r\n"))]


def parent_label(lines, head):
    """The label of the nearest group above a header, the group the header is written in."""
    indent = indent_of(lines[head])
    for j in range(head - 1, -1, -1):
        line = lines[j].rstrip("\r\n")
        if line.strip() == "" or indent_of(line) >= indent:
            continue
        match = re.match(r"^\s*([^\s:#][^:#]*?)\s*:\s*(#.*)?$", line)
        if match:
            return match.group(1).strip()
        indent = indent_of(line)
    return None


def block_last(lines, head):
    indent = indent_of(lines[head])
    last = head
    for j in range(head + 1, len(lines)):
        line = lines[j].rstrip("\r\n")
        if line.strip() == "":
            continue
        if indent_of(line) <= indent:
            break
        last = j
    return last


def remove_methods(tree, targets):
    """targets: (path relative to tree, method label[, parent label]). Returns a log, one line per removal.

    The parent label picks one header among several with the same label: the group the
    method is written in (its nearest group above). Without it the label must be unique.
    """
    log = []
    for target in targets:
        rel, label = target[0], target[1]
        parent = target[2] if len(target) > 2 else None
        path = Path(tree) / rel
        # newline="" keeps CRLF and LF exactly as they are in the file
        with open(path, encoding="utf-8", newline="") as handle:
            lines = handle.read().splitlines(keepends=True)
        heads = header_lines(lines, label)
        if parent is not None:
            heads = [head for head in heads if parent_label(lines, head) == parent]
        if len(heads) != 1:
            raise SystemExit(f"{rel}: label {label!r} (parent {parent!r}) heads {len(heads)} lines; not removed")
        head = heads[0]
        last = block_last(lines, head)
        removed = lines[head:last + 1]
        del lines[head:last + 1]
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write("".join(lines))
        log.append(f"{rel}\t{label}\tline {head + 1}\t{len(removed)} lines\t{removed[0].strip()}")
    return log


if __name__ == "__main__":
    print("import remove_methods and call remove_methods(tree, targets) from a component apply.py")
    sys.exit(0)
