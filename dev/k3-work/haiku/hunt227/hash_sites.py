"""hash_sites.py C (haiku, 27 Dec 2026): read-only. In a translator's C, lists every call of an address hash (`..._to_size_t_hash_...(`) and every
multiplier of the address hash (2654435761U, 40503U), with the line, the enclosing function (its header line) and the text of the line, so that the
sites can be chosen BY NAME (Opus, 27 Dec: the five hashes of the TYPE index are the ones inside its functions). Also lists the function
headers whose names contain the given words (type_index, family_bytes_alignment, item_family).
Usage (WSL): python3 -I -B hash_sites.py /tmp/k3-haiku-hunt/t227/src/lmx.c"""
import re
import sys

path = sys.argv[1]
lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
header = re.compile(r"^static [^;]*?\b(l_[A-Za-z0-9_]+)\(")
hashcall = re.compile(r"(l_[A-Za-z0-9_]*hash[A-Za-z0-9_]*)\(")
mult = re.compile(r"2654435761U|40503U")

current = "-"
enclosing = []
for i, line in enumerate(lines, 1):
    m = header.match(line)
    if m and not line.rstrip().endswith(";"):
        current = m.group(1)
    if hashcall.search(line) and "address_to_size_t_hash" in line:
        enclosing.append(("call", i, current, line.strip()[:150]))
    if mult.search(line):
        enclosing.append(("mult", i, current, line.strip()[:150]))

print("address hash calls and multiplier lines:", len(enclosing))
for kind, i, fn, text in enclosing:
    print("%s %6d %s | %s" % (kind, i, fn, text))

words = ("type_index", "family_bytes_alignment", "item_family")
print("function headers with", words)
seen = set()
for i, line in enumerate(lines, 1):
    m = header.match(line)
    if m and not line.rstrip().endswith(";") and any(w in m.group(1) for w in words):
        if m.group(1) not in seen:
            seen.add(m.group(1))
            print("%6d %s" % (i, m.group(1)))
