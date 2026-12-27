"""memctx.py LOG (haiku, 27 Dec 2026): reads a valgrind memcheck log written with --log-file (lines prefixed ==PID==). For every "Invalid read"
context it prints three stacks: the reading stack, the stack where the block was freed, and the stack where it was allocated, as kernel and test
frames (name and lmx.c line); when the first kernel frames do not reach the test, the first WalkCheck frame of the stack is added. Read-only:
it writes nothing. Used to name the owner of each invalid read (Opus, 27 Dec: the test's list or the kernel)."""
import re
import sys

PREFIX = re.compile(r"^==\d+==\s?")
FRAME = re.compile(r"^\s*(?:at|by) 0x[0-9A-Fa-f]+: (\S+)(?: \((.*)\))?\s*$")


def load(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return [PREFIX.sub("", line.rstrip("\n"), count=1) for line in f]


def blocks_of(lines):
    out, cur = [], []
    for line in lines:
        if line.strip():
            cur.append(line)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def stack(block, start):
    frames = []
    for line in block[start:]:
        m = FRAME.match(line)
        if not m:
            break
        frames.append((m.group(1), m.group(2) or ""))
    return frames


def describe(frames, limit):
    kernel = [(n, w) for n, w in frames if n.startswith("l_") or n == "main"]
    lines = ["%s [%s]" % (n, w) for n, w in kernel[:limit]]
    test = [(n, w) for n, w in kernel if "WalkCheck" in n]
    if test and test[0] not in kernel[:limit]:
        lines.append("first test frame: %s [%s]" % test[0])
    return lines


def main():
    blocks = [b for b in blocks_of(load(sys.argv[1])) if b[0].strip().startswith("Invalid read")]
    print("invalid-read contexts: %d" % len(blocks))
    for n, b in enumerate(blocks, 1):
        print("\n#%d %s" % (n, b[0].strip()))
        print("  read by:")
        for line in describe(stack(b, 1), 4):
            print("    " + line)
        for i, line in enumerate(b):
            if "free'd" in line:
                print("  freed by:")
                for item in describe(stack(b, i + 1), 4):
                    print("    " + item)
            if "Block was alloc'd" in line:
                print("  allocated by:")
                for item in describe(stack(b, i + 1), 4):
                    print("    " + item)


if __name__ == "__main__":
    main()
