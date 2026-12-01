"""The AFTER block of a graph row's three route logs: its hash per route (equal when the routes print the same) and,
when the interpreter's log has one, the block written to <row>.after -- the canonical text of an expectation.

    python after_block.py ROW_DIR
"""
import hashlib
import sys

ROUTES = (("interp", "interp.log"), ("native", "native/run.log"), ("forced", "forced/run.log"))


def block(path, mark):
    try:
        data = open(path, "rb").read().replace(b"\r", b"")
    except OSError:
        return None
    begin = ("GRAPH-%s-BEGIN\n" % mark).encode()
    end = ("GRAPH-%s-END\n" % mark).encode()
    first = data.find(begin)
    last = data.find(end)
    if first < 0 or last < 0 or last < first:
        return None
    return data[first + len(begin):last]


def main():
    base = sys.argv[1]
    after = dict((mode, block("%s/%s" % (base, part), "AFTER")) for mode, part in ROUTES)
    print("   AFTER sha: " + " ".join("%s=%s" % (mode, hashlib.sha256(text).hexdigest()[:12] if text is not None else "none")
                                    for mode, text in after.items()))
    if after["interp"] is not None:
        with open(base + ".after", "wb") as handle:
            handle.write(after["interp"])


if __name__ == "__main__":
    main()
