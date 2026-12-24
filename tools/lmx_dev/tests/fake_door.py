# A stand-in for a program with the door, for the tests of tools/lmx_dev/door.py: it prints its arguments first, then answers each
# document by its name, prints one line of its own before every answer, takes its time for the name `slow`, answers twice under
# the name `twice`, answers a text that begins no block under `document`, answers the waiting `quit` with a refusal at its end
# and exits 0 (the program has ended), and ends with exit 0 after the answer to `stop`.
import re
import sys
import time

BLOCK = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):[ \t]*$")
END = re.compile(r"^end: ([A-Za-z_][A-Za-z0-9_]*)[ \t]*$")


def value_block(name: str, value: int) -> None:
    print("%s:" % name, flush=True)
    print("    value :int %d" % value, flush=True)
    print("end: %s" % name, flush=True)


def answer(name: str) -> None:
    print("the program's own line before %s" % name, flush=True)
    if name == "document":
        print("document:", flush=True)
        print('    refused "a statement of this form is not interpreted yet"', flush=True)
        print("end: document", flush=True)
        return
    if name == "quit":
        print("quit:", flush=True)
        print('    refused "the program has ended"', flush=True)
        print("end: quit", flush=True)
        sys.exit(0)
    if name == "twice":
        value_block(name, 1)
        value_block(name, 2)
        return
    if name == "slow":
        time.sleep(2.0)
    value_block(name, 7)
    if name == "stop":
        sys.exit(0)


def main() -> None:
    if len(sys.argv) > 1:
        print("argv: " + " ".join(sys.argv[1:]), flush=True)
    block = []
    for raw in sys.stdin.buffer:
        line = raw.decode("utf-8").rstrip("\r\n")
        if not block and (not line.strip() or line.startswith("#")):
            continue
        block.append(line)
        head = BLOCK.match(block[0])
        if head is None:
            answer("document")
            block = []
            continue
        ended = END.match(line)
        if ended and ended.group(1) == head.group(1):
            answer(head.group(1))
            block = []


if __name__ == "__main__":
    main()
