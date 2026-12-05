"""Old and new records of named fixtures of the parser suite, line by line (the derivation check of a migration).

    python -I -B records_old_new.py FIXTURE_NAME...

FIXTURE_NAME is the file name of the fixture under tests/parser/current (for example quotes_block_n3.lmx). The old
record is read from git HEAD, the new one from the working tree. For each fixture: the source bytes (repr), the
record's keys, and every line of stdout_exact that differs (old and new, repr); then the lines that are equal are
counted. coder, 5 December 2026: a migrated record is checked against the rule by the texts -- old atom -> new atom --
never by the run.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
REL = "tests/parser/current/expectations.json"


def load(text):
    return json.loads(text)


def entries(data):
    """The list of case records, whatever the shape of the top object."""
    if isinstance(data, list):
        return data
    for key in ("cases", "entries", "fixtures"):
        if key in data and isinstance(data[key], list):
            return data[key]
    raise SystemExit("unknown shape of expectations.json: keys %s" % sorted(data)[:10])


def main():
    old = load(subprocess.run(["git", "-C", str(ROOT), "show", "HEAD:" + REL], capture_output=True).stdout.decode("utf-8"))
    new = load((ROOT / REL).read_bytes().decode("utf-8"))
    old_list, new_list = entries(old), entries(new)
    print("entries: old %d, new %d; same order of names: %s" % (len(old_list), len(new_list), [e.get("file", e.get("name")) for e in old_list] == [e.get("file", e.get("name")) for e in new_list]))
    changed = [i for i, (a, b) in enumerate(zip(old_list, new_list)) if a != b]
    print("entries that differ old -> new: %s" % changed)
    for name in sys.argv[1:]:
        at = [i for i, e in enumerate(new_list) if str(e.get("path", "")).replace("\\", "/").endswith("/" + name) or e.get("path") == name]
        if not at:
            print("== %s: NO ENTRY" % name)
            continue
        i = at[0]
        a, b = old_list[i], new_list[i]
        print("== %s (entry %d): keys %s; differs from HEAD: %s" % (name, i, sorted(b), a != b))
        src = (ROOT / "tests/parser/current" / name).read_bytes()
        print("   source (%d bytes): %r" % (len(src), src))
        key = "stdout_exact"
        if key not in b:
            print("   no %s in the entry" % key)
            continue
        ol = a.get(key, "").split("\n") if isinstance(a.get(key), str) else a.get(key)
        nl = b[key].split("\n") if isinstance(b[key], str) else b[key]
        same = 0
        for n, (x, y) in enumerate(zip(ol, nl)):
            if x == y:
                same += 1
            else:
                print("   line %d OLD %r" % (n + 1, x))
                print("   line %d NEW %r" % (n + 1, y))
        if len(ol) != len(nl):
            print("   LINE COUNT old %d new %d" % (len(ol), len(nl)))
            for n in range(min(len(ol), len(nl)), max(len(ol), len(nl))):
                print("   line %d ONLY IN %s: %r" % (n + 1, "OLD" if len(ol) > len(nl) else "NEW", (ol if len(ol) > len(nl) else nl)[n]))
        print("   equal lines: %d of %d" % (same, max(len(ol), len(nl))))
        other = [k for k in sorted(set(a) | set(b)) if k != key and a.get(k) != b.get(k)]
        print("   other keys that differ: %s" % other)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
