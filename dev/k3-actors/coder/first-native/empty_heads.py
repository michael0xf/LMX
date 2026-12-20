"""A probe, not a gate: the block heads of a text that have NO body — an `if:`, `else:` or `while:` line followed by a line that stands
at its indent or shallower (the next statement). In the sources of the kernel such a head stands where the statements under it were
taken out (main ba10b9364: kernel/arena.lm2:97, `if: arena\\warm != 0` after the observed calls left); the Reader and the bootstrap read
it, and the writer of the flat unit refuses it («a block needs its condition cells and a vertical body»).

Usage: python empty_heads.py <text> [<text> ...]        (prints each head with its line and the line that follows)
       python empty_heads.py --drop <text to change in place>   (leaves the heads out)
"""
from __future__ import annotations

import sys

HEADS = ("if:", "else:", "while:")


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def empty_heads(lines: list[str]) -> list[int]:
    found = []
    for index, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith(HEADS) or not stripped.endswith(":") and ":" in stripped[3:]:
            continue
        if not stripped.endswith(":") and not (stripped.startswith("if: ") or stripped.startswith("while: ")):
            continue
        own = indent_of(line)
        following = index + 1
        while following < len(lines) and not lines[following].strip():
            following += 1
        if following >= len(lines) or indent_of(lines[following]) <= own:
            found.append(index)
    return found


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__.split("\n")[0])
        return 2
    if sys.argv[1] == "--drop":
        path = sys.argv[2]
        lines = open(path, encoding="utf-8").read().split("\n")
        found = empty_heads(lines)
        for index in reversed(found):
            print("left out %d: %s   (followed by %d: %s)" % (index + 1, lines[index].strip()[:90], index + 2, lines[index + 1].strip()[:70]))
            del lines[index]
        open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("%d heads without a body left out" % len(found))
        return 0
    for name in sys.argv[1:]:
        lines = open(name, encoding="utf-8").read().split("\n")
        found = empty_heads(lines)
        print("%s: %d heads without a body" % (name, len(found)))
        for index in found:
            print("  %d: %s" % (index + 1, lines[index].strip()[:100]))
            print("  %d: %s   <- follows at the same indent or shallower" % (index + 2, lines[index + 1].strip()[:90]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
