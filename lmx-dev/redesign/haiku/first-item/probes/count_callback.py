"""Count the names that Astra's callback probe follows, in one translated C file.

usage: python -B count_callback.py FILE.c

The file is the output of astra_callback_c.py (callback_full.c in the export directory).
A line that defines a function with the same name is not counted; every other line that contains the
name is counted once.
"""
import re
import sys

NAMES = [
    "lm_callback_create(", "calloc(", "malloc(", "pthread_mutex_lock(", "canonical->gate",
    "invoke_callback", "bridge", "lm_find(", "lm_bound(", "native_l_",
]


def count(path):
    lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    result = {}
    for name in NAMES:
        definition = re.compile(r"^\s*(static\s+)?[\w\s\*]+\b" + re.escape(name.rstrip("(")) + r"\s*\([^;]*\)\s*\{\s*$")
        result[name] = sum(1 for line in lines if name in line and not definition.match(line))
    return result


if __name__ == "__main__":
    for name, value in count(sys.argv[1]).items():
        print("%-22s %d" % (name, value))
