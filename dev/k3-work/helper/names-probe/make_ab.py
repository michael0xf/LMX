#!/usr/bin/env python3
"""make_ab.py (helper, 22 December 2026): experiment A+B on a COPY of the generated C of the tool. Nothing else is changed.

usage: make_ab.py A_C OUT_C

A_C is the copy made by instrument.py with the full 64-bit mix as the address hash (experiment A). Experiment B: the key of
each row is kept in the table beside the row, in a second array `keys` of the same length as `slots` (parallel arrays; the
task said "two words a slot", interleaving is a later question). A probe compares keys[at] alone and loads the row only on a
match. An empty slot has key 0 (an address is never 0). The hash, the probing order, the insertion and the growth are those
of A, so the table layout, and the product C, must be the same as in A.
"""
import sys

FIND_DEF = ("static KernelLmx * l_Names_name_index_address_find_10570ed9e81fd241(KernelNameIndex * index, void * address)\n{\n")
NEXT_DEF = ("\nstatic int l_Names_arena_name_index_widen_addresses_d0370470df06043d(KernelArena * arena, KernelNameIndex * index)\n{")
WIDEN_DEF = ("static int l_Names_arena_name_index_widen_addresses_d0370470df06043d(KernelArena * arena, KernelNameIndex * index)\n{\n")
STRUCT_OLD = "struct KernelNameIndex {\n    void ** slots;\n    size_t count;\n    size_t mask;\n};\n"
STRUCT_NEW = "struct KernelNameIndex {\n    void ** slots;\n    void ** keys;\n    size_t count;\n    size_t mask;\n};\n"
CREATE_ANCHOR = "    l_Memory_destination_value_count_fill_11cdaecbbbdc9fe5(index->slots, 0, slots * sizeof(void *));\n"
CREATE_KEYS = ("    (index->keys) = ((((void **)l_Arena_arena_count_alignment_allocate_a484f9774cd0b134(arena, slots * sizeof(void *), offsetof(struct { char c; void * v; }, v)))));\n"
               "    if ((index->keys) == 0) {\n"
               "    return 0;\n"
               "    }\n"
               "    l_Memory_destination_value_count_fill_11cdaecbbbdc9fe5(index->keys, 0, slots * sizeof(void *));\n")
PUT_ANCHOR = "    (index->slots[at]) = row;\n"
PUT_KEY = "    (index->keys[at]) = fields->key[0];\n"
WIDEN_ANCHOR = "    (index->slots) = grown;\n"
WIDEN_KEYS = ("    void ** grown_keys = (((void **)l_Arena_arena_count_alignment_allocate_a484f9774cd0b134(arena, size * sizeof(void *), offsetof(struct { char c; void * v; }, v))));\n"
              "    if (grown_keys == 0) {\n"
              "    return 1;\n"
              "    }\n"
              "    l_Memory_destination_value_count_fill_11cdaecbbbdc9fe5(grown_keys, 0, size * sizeof(void *));\n"
              "    (index->keys) = grown_keys;\n")
FIND_B = ("static KernelLmx * l_Names_name_index_address_find_10570ed9e81fd241(KernelNameIndex * index, void * address)\n"
          "{\n"
          "    size_t at = l_Names_address_to_size_t_hash_2f6dfc3c084a5144(address) & (index->mask);\n"
          "    size_t tries = 0U;\n"
          "    while (tries <= (index->mask)) {\n"
          "    void * stored = index->keys[at];\n"
          "    if (stored == 0) {\n"
          "    return 0;\n"
          "    }\n"
          "    if (stored == address) {\n"
          "    return (((KernelLmx *)(index->slots[at])));\n"
          "    }\n"
          "    at = ((at + 1U) & (index->mask));\n"
          "    tries = (tries + 1U);\n"
          "    }\n"
          "    return 0;\n"
          "}")


def replace_once(text, old, new):
    found = text.count(old)
    if found != 1:
        sys.exit("expected one match, found %d: %r" % (found, old[:70]))
    return text.replace(old, new)


def replace_after(text, header, anchor, new):
    if text.count(header) != 1:
        sys.exit("header not unique or missing: %r" % header[:70])
    h = text.index(header)
    p = text.find(anchor, h)
    if p < 0:
        sys.exit("anchor missing after header: %r" % anchor[:70])
    return text[:p] + new + text[p + len(anchor):]


def main():
    a_path, out_path = sys.argv[1], sys.argv[2]
    src = open(a_path, encoding="utf-8").read()
    src = replace_once(src, STRUCT_OLD, STRUCT_NEW)
    src = replace_once(src, CREATE_ANCHOR, CREATE_ANCHOR + CREATE_KEYS)
    src = replace_once(src, PUT_ANCHOR, PUT_ANCHOR + PUT_KEY)
    src = replace_after(src, WIDEN_DEF, WIDEN_ANCHOR, WIDEN_KEYS + WIDEN_ANCHOR)
    a = src.index(FIND_DEF)
    b = src.index(NEXT_DEF, a)
    src = src[:a] + FIND_B + src[b:]
    open(out_path, "w", encoding="utf-8", newline="\n").write(src)
    print("written: %s" % out_path)


if __name__ == "__main__":
    main()
