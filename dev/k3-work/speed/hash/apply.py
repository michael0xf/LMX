# speed, 26 December: the address table's hash keeps neighbours together. The keys are value addresses, the Reader lays values one after another, and a walk
# asks them in that order; the old mix sent neighbours to unrelated slots (a miss at every ask). Now the group of 256 words is mixed, and the place inside it
# (by 2 words) is kept. Two places of names.lm2, both of size_t: the lookup and Names address_to_size_t hash. apply.py [KERNEL_FOLDER]
import sys

p = (sys.argv[1] if len(sys.argv) > 1 else "lmx-dev/kernel-3/kernel") + "/names.lm2"
s = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
def put(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)
mix = "mixed :size_t (word * 2654435761U)"
grouped = "mixed :size_t ((word >> 8U) * 2654435761U)"
kept = "(((mixed ^ (mixed >> 15U) ^ (mixed >> 31U)) << 7U) | ((word >> 1U) & 127U))"
a = " " * 16
put(a + mix + nl + a + "hashed :size_t (mixed ^ (mixed >> 15U) ^ (mixed >> 31U))" + nl, a + grouped + nl + a + "hashed :size_t " + kept + nl)
put(a + mix + nl + a + "return: mixed ^ (mixed >> 15U) ^ (mixed >> 31U)" + nl, a + grouped + nl + a + "return: " + kept + nl)
put("# the hash of an address: the word it is, mixed" + nl, "# the hash of an address: its group of 256 words mixed, its place in the group (by 2 words) kept, so that neighbours fall on neighbouring slots" + nl)
open(p, "w", encoding="utf-8", newline="").write(s)
print("ok")
