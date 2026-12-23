#!/usr/bin/env python3
"""make_typeindex1.py (helper, 23 December 2026): the derived index of the TYPE rows by their target (Opus's choice of 23 December:
(b), an index derived from the rows and made again from them, like the index of names; one look instead of a walk of all the rows).

The index holds only the ADDRESS of each row: chains by the hash of the target (the chain of a target is newest first, the order of
the list), and every other property is compared on the row by item_to_int\\matches, as before. A row is put at the head of its chain
when it is made (Types link), the index is dropped where the list changes otherwise (a join, a revert, a collection, the restore of
the roots, a copy of the roots), and made again from the list when next used (ready). Where the index cannot be made, the walk of
the list answers as before. A check beside the names' one (arena_type_index_check): every row of the list is in the chain of its
target, and the chains hold as many entries as the list has rows.

usage: make_typeindex1.py LAYOUT TYPES OWNERSHIP CHECKPOINT COLLECTION OUT_FOLDER
(writes OUT_FOLDER/kernel-3/kernel/{layout,types,ownership,checkpoint,collection}.lm2; the inputs may be plain or marked).
Every replacement matches the number of times given; lines are matched by content and indentation relative to an anchor.
"""
import os
import sys


def stripped(line):
    return line.strip(" ")


def indentation(line):
    return len(line) - len(line.lstrip(" "))


def find_lines(lines, text, indent):
    return [i for i, line in enumerate(lines) if stripped(line) == text and indentation(line) == indent]


def insert_after(lines, name, text, indent, new, expected=1):
    """insert the new lines (rel to indent) after each line matching text at indent"""
    hits = find_lines(lines, text, indent)
    if len(hits) != expected:
        sys.exit("%s: expected %d anchor(s), found %d" % (name, expected, len(hits)))
    out = list(lines)
    for i in sorted(hits, reverse=True):
        out[i + 1:i + 1] = [" " * (indent + rel) + content for rel, content in new]
    print("applied: %s (%d)" % (name, expected))
    return out


def insert_before(lines, name, text, indent, new, expected=1):
    hits = find_lines(lines, text, indent)
    if len(hits) != expected:
        sys.exit("%s: expected %d anchor(s), found %d" % (name, expected, len(hits)))
    out = list(lines)
    for i in sorted(hits, reverse=True):
        out[i:i] = [" " * (indent + rel) + content for rel, content in new]
    print("applied: %s (%d)" % (name, expected))
    return out


def replace_range(lines, name, start, start_indent, end, end_indent, new, expected=1):
    """replace the lines from each start line through the first end line after it, both at their indents"""
    starts = find_lines(lines, start, start_indent)
    if len(starts) != expected:
        sys.exit("%s: expected %d start(s), found %d" % (name, expected, len(starts)))
    out = list(lines)
    for i in sorted(starts, reverse=True):
        j = i + 1
        while j < len(out) and not (stripped(out[j]) == end and indentation(out[j]) == end_indent):
            j += 1
        if j >= len(out):
            sys.exit("%s: no end line after line %d" % (name, i + 1))
        out[i:j + 1] = [" " * (start_indent + rel) + content for rel, content in new]
    print("applied: %s (%d)" % (name, expected))
    return out


GROUP = [
    (0, "arena_type_index:"),
    (4, "arena :@KernelArena"),
    (4, "roots :@KernelRootFields"),
    (4, "return: @KernelTypeIndex"),
    (4, "# the derived index of the rows of a root's list by their target: each entry is the address of one row; the chain of a target (through the entries, from its slot) lists its rows newest first, as the list does, so its first row that matches is the first row of the list that matches"),
    (4, "ready:"),
    (8, "index :@KernelTypeIndex (cast: (@KernelTypeIndex) (roots\\type_index)@)"),
    (8, "if: index != 0"),
    (12, "return: index"),
    (8, "return: Types\\arena_type_index\\build(arena roots)"),
    (4, "build:"),
    (8, "count :size_t 0U"),
    (8, "row :@KernelLmx (cast: (@KernelLmx) (roots\\type_rows)@)"),
    (8, "while: row != 0"),
    (12, "link :@KernelLinkFields (cast: (@KernelLinkFields) row\\storage)"),
    (12, "count := count + 1U"),
    (12, "row := (cast: (@KernelLmx) (link\\next)@)"),
    (8, "room :size_t 16U"),
    (8, "while: room < count * 2U"),
    (12, "room := room * 2U"),
    (8, "index :@KernelTypeIndex (cast: (@KernelTypeIndex) Arena\\arena_count_alignment\\allocate(arena sizeof(KernelTypeIndex) sys.alignof(KernelTypeIndex)))"),
    (8, "if: index = 0"),
    (12, "return: 0"),
    (8, "index\\heads := (cast: (@size_t) Arena\\arena_count_alignment\\allocate(arena, room * sizeof(size_t), sys.alignof(size_t)))"),
    (8, "index\\links := (cast: (@size_t) Arena\\arena_count_alignment\\allocate(arena, room * sizeof(size_t), sys.alignof(size_t)))"),
    (8, "index\\rows := (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, room * sizeof(@), sys.alignof(@)))"),
    (8, "if: index\\heads = 0 || index\\links = 0 || index\\rows = 0"),
    (12, "return: 0"),
    (8, "Memory\\destination_value_count\\fill(index\\heads, 0, room * sizeof(size_t))"),
    (8, "at :size_t 0U"),
    (8, "row := (cast: (@KernelLmx) (roots\\type_rows)@)"),
    (8, "while: row != 0"),
    (12, "listed :@KernelLinkFields (cast: (@KernelLinkFields) row\\storage)"),
    (12, "index\\rows[at] := (cast: (@) listed\\value)"),
    (12, "at := at + 1U"),
    (12, "row := (cast: (@KernelLmx) (listed\\next)@)"),
    (8, "index\\count := count"),
    (8, "index\\room := room"),
    (8, "index\\mask := room - 1U"),
    (8, "while: count > 0U"),
    (12, "count := count - 1U"),
    (12, "item :@KernelLmx (cast: (@KernelLmx) index\\rows[count])"),
    (12, "fields :@KernelTypeFields (cast: (@KernelTypeFields) item\\storage)"),
    (12, "slot :size_t Names\\address_to_size_t\\hash((fields\\target)@) & index\\mask"),
    (12, "index\\links[count] := index\\heads[slot]"),
    (12, "index\\heads[slot] := count + 1U"),
    (8, "(roots\\type_index)@ := (cast: (@) index)"),
    (8, "return: index"),
    (0, "---"),
]

CHECK = [
    (0, "arena_type_index_check:"),
    (4, "arena :@KernelArena"),
    (4, "roots :@KernelRootFields"),
    (4, "return: int"),
    (4, "# a check for the tests, beside the names': every row of the list is in the chain of its target, and the chains hold as many entries as the list has rows; 0 where the index is not made"),
    (4, "verify:"),
    (8, "index :@KernelTypeIndex (cast: (@KernelTypeIndex) (roots\\type_index)@)"),
    (8, "if: index = 0"),
    (12, "return: 0"),
    (8, "wrong :int 0"),
    (8, "listed :size_t 0U"),
    (8, "row :@KernelLmx (cast: (@KernelLmx) (roots\\type_rows)@)"),
    (8, "while: row != 0"),
    (12, "link :@KernelLinkFields (cast: (@KernelLinkFields) row\\storage)"),
    (12, "item :@KernelLmx"),
    (12, "item := link\\value"),
    (12, "fields :@KernelTypeFields (cast: (@KernelTypeFields) item\\storage)"),
    (12, "listed := listed + 1U"),
    (12, "found :int 0"),
    (12, "slot :size_t Names\\address_to_size_t\\hash((fields\\target)@) & index\\mask"),
    (12, "entry :size_t index\\heads[slot]"),
    (12, "while: entry != 0U"),
    (16, "if: index\\rows[entry - 1U] = (cast: (@) item)"),
    (20, "found := 1"),
    (16, "entry := index\\links[entry - 1U]"),
    (12, "if: found = 0"),
    (16, "wrong := wrong + 1"),
    (12, "row := (cast: (@KernelLmx) (link\\next)@)"),
    (8, "counted :size_t 0U"),
    (8, "slot_all :size_t 0U"),
    (8, "while: slot_all <= index\\mask"),
    (12, "entry_all :size_t index\\heads[slot_all]"),
    (12, "while: entry_all != 0U"),
    (16, "counted := counted + 1U"),
    (16, "entry_all := index\\links[entry_all - 1U]"),
    (12, "slot_all := slot_all + 1U"),
    (8, "if: counted != listed || index\\count != listed"),
    (12, "wrong := wrong + 1"),
    (8, "return: wrong"),
    (0, "---"),
]

FIND_NEW = [
    (0, "index :@KernelTypeIndex Types\\arena_type_index\\ready(canonical roots)"),
    (0, "if: index != 0"),
    (4, "entry :size_t index\\heads[Names\\address_to_size_t\\hash((cast: (@) target)) & index\\mask]"),
    (4, "while: entry != 0U"),
    (8, "item :@KernelLmx"),
    (8, "item := (cast: (@KernelLmx) index\\rows[entry - 1U])"),
    (8, "if: item_to_int\\matches(item) != 0"),
    (12, "return: item"),
    (8, "entry := index\\links[entry - 1U]"),
    (0, "else:"),
    (4, "row :@KernelLmx 0"),
    (4, "if: roots\\type_rows != 0"),
    (8, "row := (cast: (@KernelLmx) (roots\\type_rows)@)"),
    (4, "while: row != 0"),
    (8, "link :@KernelLinkFields (cast: (@KernelLinkFields) row\\storage)"),
    (8, "if: item_to_int\\matches(link\\value) != 0"),
    (12, "return: link\\value"),
    (8, "row := (cast: (@KernelLmx) (link\\next)@)"),
]

MADE_NEW = [
    (0, "index :@KernelTypeIndex Types\\arena_type_index\\ready(arena roots)"),
    (0, "if: index != 0"),
    (4, "entry :size_t index\\heads[Names\\address_to_size_t\\hash((cast: (@) target)) & index\\mask]"),
    (4, "while: entry != 0U"),
    (8, "item :@KernelLmx"),
    (8, "item := (cast: (@KernelLmx) index\\rows[entry - 1U])"),
    (8, "if: item_to_int\\matches(item) != 0"),
    (12, "return: item"),
    (8, "entry := index\\links[entry - 1U]"),
    (0, "else:"),
    (4, "row :@KernelLmx (cast: (@KernelLmx) (roots\\type_rows)@)"),
    (4, "while: row != 0"),
    (8, "link :@KernelLinkFields (cast: (@KernelLinkFields) row\\storage)"),
    (8, "if: item_to_int\\matches(link\\value) != 0"),
    (12, "return: link\\value"),
    (8, "row := (cast: (@KernelLmx) (link\\next)@)"),
]

CANON_NEW = [
    (0, "# Computed descriptions are fresh in the supplied frame/local"),
    (0, "# arena. Equal text or equal counters never identify their scope."),
    (0, "# The canonical row of the key is the first of the list that matches, found by find through the index of the rows by target"),
    (0, "if: template = 0 && requirements = 0 && rank = 0"),
    (4, "existing :@KernelLmx Types\\arena_family_bytes_alignment_target_shape_requirements_template_rank\\find(canonical family bytes alignment target shape 0 0 0)"),
    (4, "if: existing != 0"),
    (8, "return: existing"),
]

LINK_NEW = [
    (0, "# the derived index of the rows by target: the new row is the newest of its target, so it heads the chain of its slot"),
    (0, "index :@KernelTypeIndex (cast: (@KernelTypeIndex) (roots\\type_index)@)"),
    (0, "if: index != 0"),
    (4, "if: index\\count >= index\\room"),
    (8, "(roots\\type_index)@ := 0"),
    (4, "else:"),
    (8, "slot :size_t Names\\address_to_size_t\\hash((cast: (@) target)) & index\\mask"),
    (8, "index\\rows[index\\count] := (cast: (@) item)"),
    (8, "index\\links[index\\count] := index\\heads[slot]"),
    (8, "index\\count := index\\count + 1U"),
    (8, "index\\heads[slot] := index\\count"),
]

LAYOUT_TYPE_FIELDS = [
    (0, "# the derived index of the TYPE rows of a root by their target: the cell of a KernelTypeIndex, 0 until Types makes it; a walk of the list from the newest answers the same"),
    (0, "type_index :@@"),
]

LAYOUT_STRUCT = [
    (-4, "KernelTypeIndex:"),
    (0, "heads :@size_t"),
    (0, "links :@size_t"),
    (0, "rows :@@"),
    (0, "count :size_t, room :size_t, mask :size_t"),
]


def main():
    layout_in, types_in, own_in, check_in, coll_in, out = sys.argv[1:7]

    def read(path):
        with open(path, "rb") as f:
            return f.read().decode("utf-8").replace("\r\n", "\n").split("\n")

    layout = read(layout_in)
    layout = insert_after(layout, "layout: the type index cell of the roots", "names_index :@@, spellings_index :@@", 12, LAYOUT_TYPE_FIELDS)
    layout = insert_after(layout, "layout: the struct of the type index", "count :size_t, mask :size_t", 12, LAYOUT_STRUCT)

    types = read(types_in)
    types = insert_before(types, "types: the cell of the index in a new root", "roots\\names := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))", 20,
                         [(0, "roots\\type_index := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))"),
                          (0, "if: roots\\type_index = 0"),
                          (4, "return: 0")])
    types = replace_range(types, "types: find uses the index",
                          "row :@KernelLmx 0", 16, "row := (cast: (@KernelLmx) (link\\next)@)", 20, FIND_NEW)
    types = replace_range(types, "types: made_here uses the index",
                          "row :@KernelLmx (cast: (@KernelLmx) (roots\\type_rows)@)", 16, "row := (cast: (@KernelLmx) (link\\next)@)", 20, MADE_NEW)
    types = replace_range(types, "types: canonical interning finds the row through find",
                          "roots :@KernelRootFields (cast: (@KernelRootFields) canonical\\root\\storage)", 20, "row := (cast: (@KernelLmx) (link\\next)@)", 24, CANON_NEW)
    types = insert_after(types, "types: link puts the new row into the index", "(roots\\type_rows)@ := row", 16, LINK_NEW)
    types = insert_after(types, "types: the restore of the list drops the index", "(roots\\type_rows)@ := previous", 20, [(0, "(roots\\type_index)@ := 0")])
    types = insert_before(types, "types: a copy of the roots gets its own cell of the index", "into\\names := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena from\\pointer sizeof(@) sys.alignof(@) @empty))", 16,
                          [(0, "into\\type_index := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena from\\pointer sizeof(@) sys.alignof(@) @empty))"),
                           (0, "if: into\\type_index = 0"),
                           (4, "return: 1")])

    # the new group goes in last: its own lines carry the same texts as the starts of the replacements above
    types = insert_before(types, "types: the group of the index", "arena_family_bytes_alignment_target_shape_requirements_template_rank:", 8, GROUP + CHECK)

    own = read(own_in)
    own = insert_after(own, "ownership: the join drops the index of both lists", "(roots\\type_rows)@ := 0", 16,
                       [(0, "(roots\\type_index)@ := 0"), (0, "(into\\type_index)@ := 0")])

    check = read(check_in)
    check = insert_after(check, "checkpoint: a revert drops the index", "Names\\arena_to_int\\forget(arena)", 16, [(0, "(roots\\type_index)@ := 0")])

    coll = read(coll_in)
    coll = insert_after(coll, "collection: a collection drops the index", "Names\\arena_to_int\\forget(arena)", 20, [(0, "(roots\\type_index)@ := 0")])

    target = os.path.join(out, "kernel-3", "kernel")
    os.makedirs(target, exist_ok=True)
    for name, lines in (("layout", layout), ("types", types), ("ownership", own), ("checkpoint", check), ("collection", coll)):
        with open(os.path.join(target, name + ".lm2"), "wb") as f:
            f.write("\n".join(lines).encode("utf-8"))
        print("written: %s" % os.path.join(target, name + ".lm2"))


if __name__ == "__main__":
    main()
