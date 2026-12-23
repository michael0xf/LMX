#!/usr/bin/env python3
"""make_names1.py (helper, 23 December 2026): the address table of the names keeps the key and the row of a slot as the TWO
WORDS of one slot, one after the other in ONE array (slots[2*at] the key, slots[2*at+1] the row), so that a probe compares the key
beside the row and reads the row (a second memory line, the cost of 43 % of the time of the probe) only for a slot it answers with.
The table is derived, made again from the rows (the rows are the truth), so no structure is added to the graph; the spellings
table is unchanged. Authorized by Opus on 23 December (the conditions: put_address and the widening write both words at one place;
the check of the index against the chain compares the key too; the spelling index stays as it is; the size of the table doubles).

usage: make_names1.py NAMES OUT_FOLDER   (writes OUT_FOLDER/kernel-3/kernel/names.lm2)
Every replacement matches the number of times given; lines are matched by content and relative indentation (marked or plain).
"""
import os
import sys

REPLACEMENTS = [
    ("put_address: the key and the row as the two words of a slot", 1,
     [(0, "put_address:"),
      (4, "fields :@KernelAssociationFields (cast: (@KernelAssociationFields) row\\storage)"),
      (4, "at :size_t (Names\\address_to_size_t\\hash((fields\\key)@) & index\\mask)"),
      (4, "tries :size_t 0U"),
      (4, "while: tries <= index\\mask"),
      (8, "held :@KernelLmx (cast: (@KernelLmx) index\\slots[at])"),
      (8, "if: held = 0"),
      (12, "index\\slots[at] := row"),
      (12, "index\\count := index\\count + 1U"),
      (12, "return: 0"),
      (8, "other :@KernelAssociationFields (cast: (@KernelAssociationFields) held\\storage)"),
      (8, "if: (other\\key)@ = (fields\\key)@"),
      (12, "return: 0"),
      (8, "at := (at + 1U) & index\\mask"),
      (8, "tries := tries + 1U"),
      (4, "return: 1")],
     [(0, "put_address:"),
      (4, "fields :@KernelAssociationFields (cast: (@KernelAssociationFields) row\\storage)"),
      (4, "# the key and the row are the two words of one slot, in one array: a probe compares the key beside the row, and reads the row only where it is set"),
      (4, "key :@ (fields\\key)@"),
      (4, "at :size_t (Names\\address_to_size_t\\hash(key) & index\\mask)"),
      (4, "tries :size_t 0U"),
      (4, "while: tries <= index\\mask"),
      (8, "held :@KernelLmx (cast: (@KernelLmx) index\\slots[2U * at + 1U])"),
      (8, "if: held = 0"),
      (12, "index\\slots[2U * at] := key"),
      (12, "index\\slots[2U * at + 1U] := row"),
      (12, "index\\count := index\\count + 1U"),
      (12, "return: 0"),
      (8, "if: index\\slots[2U * at] = key"),
      (12, "return: 0"),
      (8, "at := (at + 1U) & index\\mask"),
      (8, "tries := tries + 1U"),
      (4, "return: 1")]),

    ("find: the key beside the row answers; the row is read only for the answer", 1,
     [(0, "find:"),
      (4, "at :size_t (Names\\address_to_size_t\\hash(address) & index\\mask)"),
      (4, "tries :size_t 0U"),
      (4, "while: tries <= index\\mask"),
      (8, "held :@KernelLmx (cast: (@KernelLmx) index\\slots[at])"),
      (8, "if: held = 0"),
      (12, "return: 0"),
      (8, "fields :@KernelAssociationFields (cast: (@KernelAssociationFields) held\\storage)"),
      (8, "if: (fields\\key)@ = address"),
      (12, "return: held"),
      (8, "at := (at + 1U) & index\\mask"),
      (8, "tries := tries + 1U"),
      (4, "return: 0")],
     [(0, "find:"),
      (4, "at :size_t (Names\\address_to_size_t\\hash(address) & index\\mask)"),
      (4, "tries :size_t 0U"),
      (4, "while: tries <= index\\mask"),
      (8, "held :@KernelLmx (cast: (@KernelLmx) index\\slots[2U * at + 1U])"),
      (8, "if: held = 0"),
      (12, "return: 0"),
      (8, "if: index\\slots[2U * at] = address"),
      (12, "return: held"),
      (8, "at := (at + 1U) & index\\mask"),
      (8, "tries := tries + 1U"),
      (4, "return: 0")]),

    ("widen_addresses: twice the slots, each of two words; the rows put again", 1,
     [(0, "widen_addresses:"),
      (4, "size :size_t ((index\\mask + 1U) * 2U)"),
      (4, "grown :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, size * sizeof(@), sys.alignof(@)))"),
      (4, "if: grown = 0"),
      (8, "return: 1"),
      (4, "Memory\\destination_value_count\\fill(grown, 0, size * sizeof(@))"),
      (4, "old :@@ index\\slots"),
      (4, "room :size_t (index\\mask + 1U)"),
      (4, "index\\slots := grown"),
      (4, "index\\mask := size - 1U"),
      (4, "index\\count := 0U"),
      (4, "at :size_t 0U"),
      (4, "while: at < room"),
      (8, "held :@KernelLmx (cast: (@KernelLmx) old[at])"),
      (8, "if: held != 0 && Names\\name_index_row\\put_address(arena index held) != 0"),
      (12, "return: 1"),
      (8, "at := at + 1U"),
      (4, "return: 0")],
     [(0, "widen_addresses:"),
      (4, "size :size_t ((index\\mask + 1U) * 2U)"),
      (4, "grown :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, size * 2U * sizeof(@), sys.alignof(@)))"),
      (4, "if: grown = 0"),
      (8, "return: 1"),
      (4, "Memory\\destination_value_count\\fill(grown, 0, size * 2U * sizeof(@))"),
      (4, "old :@@ index\\slots"),
      (4, "room :size_t (index\\mask + 1U)"),
      (4, "index\\slots := grown"),
      (4, "index\\mask := size - 1U"),
      (4, "index\\count := 0U"),
      (4, "at :size_t 0U"),
      (4, "while: at < room"),
      (8, "held :@KernelLmx (cast: (@KernelLmx) old[2U * at + 1U])"),
      (8, "if: held != 0 && Names\\name_index_row\\put_address(arena index held) != 0"),
      (12, "return: 1"),
      (8, "at := at + 1U"),
      (4, "return: 0")]),

    ("create_pairs: the table of slot pairs, made beside create", 1,
     [(4, "index\\mask := slots - 1U"),
      (4, "return: index")],
     [(4, "index\\mask := slots - 1U"),
      (4, "return: index"),
      (0, "# a table of slot pairs for the address table: the key and the row of a slot one after the other in one array (two words a slot), all empty; 0 where there is no memory"),
      (0, "create_pairs:"),
      (4, "index :@KernelNameIndex (cast: (@KernelNameIndex) Arena\\arena_count_alignment\\allocate(arena sizeof(KernelNameIndex) sys.alignof(KernelNameIndex)))"),
      (4, "if: index = 0"),
      (8, "return: 0"),
      (4, "index\\slots := (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, 2U * slots * sizeof(@), sys.alignof(@)))"),
      (4, "if: index\\slots = 0"),
      (8, "return: 0"),
      (4, "Memory\\destination_value_count\\fill(index\\slots, 0, 2U * slots * sizeof(@))"),
      (4, "index\\count := 0U"),
      (4, "index\\mask := slots - 1U"),
      (4, "return: index")]),

    ("addresses: the address table is made of slot pairs", 1,
     [(0, "table := Names\\arena_slots_to_ref_name_index\\create(arena Names\\size_t_to_size_t\\room(Names\\head_to_size_t\\rows(roots\\names)))"),
      (0, "if: table = 0"),
      (4, "return: 0"),
      (0, "row :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)"),
      (0, "while: row != 0"),
      (4, "if: Names\\name_index_row\\put_address(arena table row) != 0")],
     [(0, "table := Names\\arena_slots_to_ref_name_index\\create_pairs(arena Names\\size_t_to_size_t\\room(Names\\head_to_size_t\\rows(roots\\names)))"),
      (0, "if: table = 0"),
      (4, "return: 0"),
      (0, "row :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)"),
      (0, "while: row != 0"),
      (4, "if: Names\\name_index_row\\put_address(arena table row) != 0")]),

    ("verify: every key beside its row is the key of the row", 1,
     [(0, "return: wrong")],
     [(0, "# every slot of the address table keeps the key of its row beside the row: a key word that is not the key of its row is wrong"),
      (0, "position :size_t 0U"),
      (0, "while: position <= addresses\\mask"),
      (4, "held_row :@KernelLmx (cast: (@KernelLmx) addresses\\slots[2U * position + 1U])"),
      (4, "if: held_row != 0"),
      (8, "row_fields :@KernelAssociationFields (cast: (@KernelAssociationFields) held_row\\storage)"),
      (8, "if: addresses\\slots[2U * position] != (row_fields\\key)@"),
      (12, "wrong := wrong + 1"),
      (4, "position := position + 1U"),
      (0, "return: wrong")]),
]


def stripped(line):
    return line.strip(" ")


def indentation(line):
    return len(line) - len(line.lstrip(" "))


def find_block(lines, old):
    hits = []
    width = len(old)
    for i in range(len(lines) - width + 1):
        base = indentation(lines[i]) - old[0][0]
        if base < 0:
            continue
        good = True
        for k, (rel, content) in enumerate(old):
            line = lines[i + k]
            if stripped(line) != content or indentation(line) != base + rel:
                good = False
                break
        if good:
            hits.append((i, base))
    return hits


def apply(lines, name, expected, old, new):
    hits = find_block(lines, old)
    if len(hits) != expected:
        sys.exit("%s: expected %d match(es), found %d" % (name, expected, len(hits)))
    out = list(lines)
    for i, base in sorted(hits, reverse=True):
        out[i:i + len(old)] = [" " * (base + rel) + content for rel, content in new]
    return out


def main():
    names_path, out = sys.argv[1], sys.argv[2]
    with open(names_path, "rb") as f:
        lines = f.read().decode("utf-8").replace("\r\n", "\n").split("\n")
    for name, expected, old, new in REPLACEMENTS:
        lines = apply(lines, name, expected, old, new)
        print("applied: %s (%d)" % (name, expected))
    target = os.path.join(out, "kernel-3", "kernel")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "names.lm2"), "wb") as f:
        f.write("\n".join(lines).encode("utf-8"))
    print("written: %s" % os.path.join(target, "names.lm2"))


if __name__ == "__main__":
    main()
