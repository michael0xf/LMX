"""memfirst.py LOG (haiku, 27 Dec 2026; Opus: one memcheck of the tool on the flaky row: invalid reads and jumps on uninitialised values, with
the first stack). Reads a valgrind memcheck log written with --log-file (lines prefixed ==PID==). Prints the summary lines (ERROR SUMMARY, total
heap usage, in use at exit), the count of each kind of error, and the first block of each kind (up to 30 lines, long lines cut to 200 characters).
Read-only: it writes nothing but its output."""
import re
import sys

PREFIX = re.compile(r"^==\d+==\s?")
KINDS = (
    "Invalid read",
    "Invalid write",
    "Conditional jump or move depends on uninitialised value",
    "Use of uninitialised value",
    "Invalid free",
    "Mismatched free",
    "Syscall param",
)


def main():
    with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
        lines = [PREFIX.sub("", raw.rstrip("\n"), count=1) for raw in f]
    blocks, cur = [], []
    for line in lines:
        if line.strip():
            cur.append(line)
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    counts, first = {}, {}
    for block in blocks:
        head = block[0].strip()
        for kind in KINDS:
            if head.startswith(kind):
                counts[kind] = counts.get(kind, 0) + 1
                first.setdefault(kind, block)
    for line in lines:
        if "ERROR SUMMARY" in line or "total heap usage" in line or "in use at exit" in line:
            print(line.strip())
    print("error kinds: " + (", ".join("%s: %d" % (k, counts[k]) for k in KINDS if k in counts) or "none"))
    for kind in KINDS:
        if kind in first:
            print("\nFIRST %s:" % kind)
            for line in first[kind][:30]:
                print("  " + line[:200])


if __name__ == "__main__":
    main()
