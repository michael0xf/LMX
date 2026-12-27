"""hunt227_five.py SRC DST (haiku, 27 Dec 2026): the five hashes of the TYPE index of the 227 C, made 0 (`0U & ` in front of the hash call), chosen
BY FUNCTION NAME (Opus, 27 Dec): the index build (Types_arena_type_index_build_...), the two finds (Types_arena_family_bytes_alignment_targe_f2c43d...
and ..._54d3da...), the writer of a row (Types_arena_item_family_bytes_alignment__029aedfe...), and the older-rows join
(Types_arena_type_index_older_joined_...). Inside those functions only, every call of the address hash is prefixed; the count must be five, or the
script stops. The same change as coll's on 226 (its five lines), so the two can be compared the same way."""
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
FUNCTIONS = (
    "l_Types_arena_type_index_build_1ef0af22675676b5",
    "l_Types_arena_family_bytes_alignment_targe_f2c43d5b705fccc0",
    "l_Types_arena_family_bytes_alignment_targe_54d3da7b57387e0d",
    "l_Types_arena_item_family_bytes_alignment__029aedfe899d67a4",
    "l_Types_arena_type_index_older_joined_3b0a30da3fb49879",
)
HASH = "l_Names_address_to_size_t_hash_2f6dfc3c084a5144("
header = re.compile(r"^static [^;]*?\b(l_[A-Za-z0-9_]+)\(")

lines = open(src, encoding="utf-8").read().split("\n")
current = None
changed = []
for i, line in enumerate(lines):
    m = header.match(line)
    if m and not line.rstrip().endswith(";"):
        current = m.group(1)
    if current in FUNCTIONS and HASH in line and not line.startswith("static "):
        n = line.count(HASH)
        if n != 1:
            sys.exit("refused: line %d has %d hash calls in %s" % (i + 1, n, current))
        lines[i] = line.replace(HASH, "0U & " + HASH, 1)
        changed.append((i + 1, current))

if len(changed) != 5:
    sys.exit("refused: %d hash calls changed, expected 5: %r" % (len(changed), changed))
open(dst, "w", encoding="utf-8").write("\n".join(lines))
print("written", dst, "; five TYPE-index hashes at 0:", [n for n, _ in changed], "in", sorted({f.split("_")[-1] for _, f in changed}))
