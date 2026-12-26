#!/usr/bin/env python3
# The name in C belongs to the declaration, not to the word (s2311, s0387, s1941): a nested list written as a statement is a block of C; a place of a method's own
# list beside a value of the DATA of the same name is that name's next occurrence and takes its C name; `(i)name` counts from the DATA; the address of a local is
# refused as an element of an Array of lmx. usage: python3 -I apply_cname.py TREE
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"; t = p.read_bytes().decode("utf-8")
crlf = "\r\n" in t
t = t.replace("\r\n", "\n")
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:110])
    t = t.replace(old, new)
def ind(n, block):
    return "".join((" " * n + l if l.strip() else l) + "\n" for l in block.split("\n")[:-1])

# 1. a nested list written as a statement is a block of C
rep(ind(16, """if: field = Printer\\field\\group
    return: Walk\\state_slot_indent_text_to_int\\cells(state slot indent text)
if: field = Printer\\field\\declaration
"""), ind(16, """if: field = Printer\\field\\group
    # the group that is the body of a form of control is written with the form's own block
    if: state\\list = 0 || slot != (cast: (@@) state\\list\\storage) + state\\index
        return: Walk\\state_slot_indent_text_to_int\\cells(state slot indent text)
    # a list nested in the code as a statement is a level of its own, whose names hide the outer ones (LMX_semantics, declaration levels): in C it is a block of its own, so two declarations never share one C scope
    opened_from :size_t text\\used
    LowerOut\\text_count_to_int\\spaces(text indent)
    if: LowerOut\\text_word_to_int\\add(text "if: 1\\n") != 0
        return: 2
    inside_from :size_t text\\used
    nested :int Walk\\state_slot_indent_text_to_int\\cells(state slot indent + 4U text)
    if: nested = 0 && text\\used = inside_from
        text\\used := opened_from
        text\\bytes[opened_from] := 0
    return: nested
if: field = Printer\\field\\declaration
"""))

# 2. the number of a declaration of the method's own list counts the values of the DATA of that name before it, as (i)name counts them
rep(ind(16, """state\\wanted := kept_wanted
state\\found := kept_found
return: (cast: (size_t) met\\hits)
"""), ind(16, """state\\wanted := kept_wanted
state\\found := kept_found
number :size_t (cast: (size_t) met\\hits)
# «With DATA x :int 3, reaching CODE x :int touch() creates a second place at the same frame level; (0)x and (1)x then select different places» (LMX_semantics, Functions): the values of the
# DATA are the parameters of the method in C, so a place of its own list is the next occurrence of the name after them, under its own C name
held :@KernelLmx state\\list
while: held != 0 && held != state\\method && held\\parent != 0 && Modifiers\\arena_name_to_int\\modifier(state\\arena Names\\arena_address\\lookup(state\\arena (cast: (@) held))) != 0
    held := held\\parent
if: held != 0 && held = state\\method && state\\group != 0 && Walk\\method_group_to_ref_lmx\\of(state state\\method) = state\\group
    number := number + Walk\\state_places_name_size_to_size_t\\again(state state\\group (cast: (size_t) -1) name)
return: number
"""))

# 3. `(i)name` counts from the DATA: at the level of the method the values of the DATA stand before the places of its list
rep(ind(20, """if: handing = 0
    Walk\\state_container_limit_into_to_int\\scan(state cur limit into)
"""), ind(20, """# `(i)name` counts the occurrences in the order of their declarations: at the level of the method the values of the DATA stand first (LMX_semantics, Functions)
data_first :int (cast: (int) (into\\asked > 0 && cur = state\\method && state\\group != 0))
if: data_first != 0
    into\\level := 2
    Walk\\state_container_limit_into_to_int\\scan(state state\\group (cast: (size_t) -1) into)
    into\\level := 1
if: handing = 0
    Walk\\state_container_limit_into_to_int\\scan(state cur limit into)
"""))
rep(ind(24, """into\\level := 2
before := state\\scanned_cells
Walk\\state_container_limit_into_to_int\\scan(state state\\group (cast: (size_t) -1) into)
"""), ind(24, """into\\level := 2
before := state\\scanned_cells
if: data_first = 0
    Walk\\state_container_limit_into_to_int\\scan(state state\\group (cast: (size_t) -1) into)
"""))

# 4. «A checked lmx element must address an arena value»
rep(ind(24, """element_outcome :int 0
if: element_model != 0
    if: element != Types\\arena_to_ref_lmx\\lmx_pointer(arena) && Walk\\arena_type_to_int\\pointer(arena element) = 0
"""), ind(24, """# «A checked lmx element must address an arena value» (LMX_semantics, arrays): the address of a local of the method with a value is an address in the frame of C, not in the arena
addressed :@KernelLmx 0
if: Printer\\arena_place\\field(arena element_slot) = Printer\\field\\atom
    written_as :@KernelLmx Names\\arena_slot\\lookup(arena element_slot)
    if: written_as != 0 && length(written_as) > 1U && ((cast: (@char) written_as\\storage))[0U] = '@' && ((cast: (@char) written_as\\storage))[1U] != '@'
        addressed := Names\\arena_bytes_count\\intern(arena (cast: (@char) written_as\\storage) + 1U length(written_as) - 1U)
if: Printer\\arena_place\\field(arena element_slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena element_slot) "@") != 0 && length((cast: (@KernelLmx) element_slot@)) = 1U
    addressed_cell :@@ (cast: (@@) (cast: (@KernelLmx) element_slot@)\\storage)
    if: Printer\\arena_place\\field(arena addressed_cell) = Printer\\field\\atom
        addressed := Names\\arena_slot\\lookup(arena addressed_cell)
if: addressed != 0 && (element = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || (Walk\\arena_type_to_int\\pointer(arena element) != 0 && Walk\\arena_type_to_ref_lmx\\target(arena element) = Types\\arena_to_ref_lmx\\structure(arena)))
    addressed_met :c.NameHit sys.c\\zero(c.NameHit)
    addressed_met\\level := 2
    state\\wanted := addressed
    state\\found := 0
    if: Walk\\state_into_to_int\\find(state @addressed_met) = 1 && addressed_met\\place = 1 && state\\found != 0 && Walk\\arena_type_to_int\\pointer(arena state\\found) = 0 && Walk\\arena_type_to_int\\array(arena state\\found) = 0 && state\\found != Types\\arena_to_ref_lmx\\structure(arena) && Walk\\state_model_to_ref_lmx\\of_type(state state\\found 0) = 0
        LowerOut\\text_to_int\\release(element_text)
        Memory\\address\\free(element_cells)
        # a note left by an earlier try of this square says nothing about the program: the rule of the book is the reason
        state\\form := 0
        return: Walk\\state_rule_to_int\\refuse(state "an element of an Array of lmx must address a value of the arena; this is the address of a local of the method")
element_outcome :int 0
if: element_model != 0
    if: element != Types\\arena_to_ref_lmx\\lmx_pointer(arena) && Walk\\arena_type_to_int\\pointer(arena element) = 0
"""))
if crlf:
    t = t.replace("\n", "\r\n")
p.write_bytes(t.encode("utf-8"))
print("patched")
