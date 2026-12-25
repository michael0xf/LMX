#!/usr/bin/env python3
"""substitute.py REFERENCE.sqlite COPY.sqlite (mac-haiku, 25 December 2026): a copy of a catalogue database with ONE value of one table
changed, for the red check of parity_test.sh. The copy is a file copy of the reference; the change is one UPDATE through sqlite3: the
path of the first method row (table method) gets the suffix `_changed`. Nothing else differs."""
import shutil
import sqlite3
import sys
from pathlib import Path

SUFFIX = "_changed"


def main():
    if len(sys.argv) != 3:
        print("usage: substitute.py REFERENCE.sqlite COPY.sqlite", file=sys.stderr)
        return 2
    source, copy = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    if not source.is_file() or copy.exists():
        print("the reference must exist and the copy must not", file=sys.stderr)
        return 2
    shutil.copyfile(source, copy)
    connection = sqlite3.connect(copy)
    try:
        with connection:
            number, path = connection.execute("SELECT number, path FROM method ORDER BY rowid LIMIT 1").fetchone()
            connection.execute("UPDATE method SET path = ? WHERE number = ?", (path + SUFFIX, number))
    finally:
        connection.close()
    print(f"substituted in table method, number {number}: {path!r} -> {path + SUFFIX!r} (copy: {copy.name})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
