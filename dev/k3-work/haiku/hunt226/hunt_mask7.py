"""hunt_mask7.py SRC DST (haiku, 27 Dec 2026): the release C (SRC, /tmp/k3-opus-t226f/lmx.c, sha16 8ab0279c55e10c36) with every address hash of the
index masked to eight values: the result of the hash function and of its inline copies gets `& 7U` before the table's mask, so that an
address hash can meet only eight other keys: "eight chains" (Opus, 27 Dec). Changed: the function's return (the mixing of the hash), the slot
lookup's `hashed` (the same mixing, inline), and the five index computations `at = (... * 2654435761U) & mask` (levels and slots).
Not changed, on purpose: the two-term hash of the named_kept cache (its probe is at most four and a miss there is harmless; it is a cache,
not an index of names, levels or slots). Each replacement must match exactly the number of times given, or the script stops."""
import sys

src, dst = sys.argv[1], sys.argv[2]
text = open(src, "rb").read().decode("utf-8")

REPLACEMENTS = [
    ("    size_t hashed = (mixed ^ (mixed >> 15U)) ^ (mixed >> 31U);",
     "    size_t hashed = ((mixed ^ (mixed >> 15U)) ^ (mixed >> 31U)) & 7U;", 1),
    ("    return (mixed ^ (mixed >> 15U)) ^ (mixed >> 31U);",
     "    return ((mixed ^ (mixed >> 15U)) ^ (mixed >> 31U)) & 7U;", 1),
    ("2654435761U) & ",
     "2654435761U) & 7U & ", 5),
]

for old, new, count in REPLACEMENTS:
    found = text.count(old)
    if found != count:
        sys.exit("refused: %r occurs %d times, expected %d" % (old[:60], found, count))
    text = text.replace(old, new)

open(dst, "wb").write(text.encode("utf-8"))
print("written", dst, "; changed lines:", sum(c for _, _, c in REPLACEMENTS))
