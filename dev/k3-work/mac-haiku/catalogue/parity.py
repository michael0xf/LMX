#!/usr/bin/env python3
"""parity.py REFERENCE.sqlite NEW.sqlite (mac-haiku, 25 December 2026): the rows of two catalogue databases, table by table.

It calls tools/lmx_dev/catalogue.py compare(first, second, limit). For each table of catalogue.COMPARED that function returns
{"first": rows, "second": rows, "same": whether the two lists are equal in order, "differences": the first pairs (row of first,
row of second) that differ at one position, up to the limit}. A table that differs only in its count has no such pair, so the
first row the longer table has beyond the other is read here. Each printed line names the table and the row's key (the leading
columns that name it: a path, a number, a pair of numbers); the rest of the row are its values.

Exit 0: every table is equal. Exit 1: a table differs (the lines printed say which). Exit 2: a file is missing or not a catalogue.
"""
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools.lmx_dev import catalogue  # noqa: E402

LIMIT = 20  # what compare() keeps per table
SHOW = 3  # lines printed per table
KEY = {"file": 1, "node": 2, "diag": 3, "walk": 1, "method": 1, "call": 2, "binding": 4, "kernel_call": 2,
       "walk_source": 1, "walk_listing": 1, "walk_recipe": 1}  # the leading columns of a COMPARED row that name it


def key_text(table, first, second):
    width = KEY[table]
    if first[:width] == second[:width]:
        return f"key {first[:width]!r}"
    return f"key {first[:width]!r} / {second[:width]!r}"


def first_extra(path, table, offset):
    connection = catalogue.connect_at(path, write=False)
    try:
        return connection.execute(catalogue.COMPARED[table] + " LIMIT 1 OFFSET ?", (offset,)).fetchone()
    finally:
        connection.close()


def main():
    if len(sys.argv) != 3:
        print("usage: parity.py REFERENCE.sqlite NEW.sqlite", file=sys.stderr)
        return 2
    first, second = (Path(argument).resolve() for argument in sys.argv[1:])
    for path in (first, second):
        if not path.is_file():
            print(f"no database: {path}", file=sys.stderr)
            return 2
    try:
        result = catalogue.compare(first, second, LIMIT)
    except sqlite3.Error as error:
        print(f"not a catalogue database: {error}", file=sys.stderr)
        return 2
    differing = [table for table, item in result.items() if not item["same"]]
    if not differing:
        print("parity green: " + ", ".join(f"{table} {item['first']}" for table, item in result.items()))
        return 0
    print(f"parity red: {len(differing)} of {len(result)} tables differ: {', '.join(differing)}")
    for table in differing:
        item = result[table]
        print(f"{table}: {item['first']} rows in the reference, {item['second']} in the new")
        pairs = item["differences"]
        for one, other in pairs[:SHOW]:
            print(f"  {table} {key_text(table, one, other)}: reference {one!r} | new {other!r}")
        if len(pairs) > SHOW:
            print(f"  {table}: {len(pairs)} differing positions up to the limit {LIMIT}; the first {SHOW} are shown")
        if not pairs:  # the counts differ and every row up to the shorter table agrees
            longer_is_first = item["first"] > item["second"]
            row = first_extra(first if longer_is_first else second, table, min(item["first"], item["second"]))
            side = "reference" if longer_is_first else "new"
            print(f"  {table} first row only in the {side}: key {row[:KEY[table]]!r}: {row!r}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
