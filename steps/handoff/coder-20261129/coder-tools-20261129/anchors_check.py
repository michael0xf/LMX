"""Check anchors of a witness: for each (label, line, needle) confirm the line of the given text holds the needle.

    python anchors_check.py TEXT_FILE LIST.json
"""
import io
import json
import sys


def main():
    lines = io.open(sys.argv[1], encoding="utf-8").read().split("\n")
    bad = 0
    for label, number, needle in json.load(io.open(sys.argv[2], encoding="utf-8")):
        text = lines[number - 1] if 0 < number <= len(lines) else ""
        if needle not in text:
            bad += 1
            print("MISMATCH %s :%d wants %r, has %r" % (label, number, needle, text[:90]))
    print("anchors checked %d, mismatches %d" % (len(json.load(io.open(sys.argv[2], encoding="utf-8"))), bad))


if __name__ == "__main__":
    main()
