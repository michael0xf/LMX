# RETIRED 15 Dec 2026: the references are maintained directly; expected texts come from a native run; do not regenerate.
# The cases below stay as the record of how the first references were written: the references of kernel-3 have been edited since the kernel-3
# migration and no longer equal what this script writes, so running it would put old expectations over the checked ones.
r"""The expected results of tests/binding.lm2 (stage 3, phase P3): the words of a method bound to what they denote.

usage: python -I -B binding_samples.py OUT_FILE

A case is a source whose group `probe` has the method `run`; the parser reads it, Binding binds the fields of the group as the DATA of
the method and those of the method as its CODE, the module of the source being the only one. The expectation is a line for each node
that was bound, in the order it was bound: its noun (declaration, name, call, alias, os, index or frame), its text, and
`-> kind place path`, the place only for a variable, the path the numbers of the fields from the root of the source to the slot the
word denotes (the fields of a body are read as they are written: a line adds no field of its own); or the line of a refusal,
`refused RULE path`. A Structure of the program in DATA stays data and binds nothing; a receiver in DATA is executed, so that `int: x 5`
binds a declaration. The expectations are written by hand from the rules of design/stage-3-translator/P3-BINDING.md, never taken
from a run. OUT_FILE is tests/binding-reference.txt: for each case a line `== name source-bytes expected-bytes target-bytes`, then
the source, the expectation and the target.
"""
import sys
sys.exit("RETIRED 15 Dec 2026: the references are maintained directly; expected texts come from a native run; do not regenerate.")

import pathlib
import sys

CASES = {
    # a word of the DATA of the method is a variable that is an input; run is a member Structure
    "input": ("""probe:
    int: x 1
    return: int
    run:
        return: x
""", """declaration int: x 1 -> variable input 0 0
name x -> variable input 0 0
"""),
    # a local declared before is a variable of the CODE
    "local": ("""probe:
    return: int
    run:
        int: y 2
        return: y
""", """declaration int: y 2 -> variable local 0 1 0
name y -> variable local 0 1 0
"""),
    # a local is not seen before its declaration, B1
    "before_declaration": ("""probe:
    return: int
    run:
        return: y
        int: y 2
""", "refused B1 0 1 0 0\n"),
    # the DATA of the method is complete before its CODE, whatever follows the method
    "data_after_method": ("""probe:
    return: int
    run:
        return: later
    int: later 5
""", """declaration int: later 5 -> variable input 0 2
name later -> variable input 0 2
"""),
    # an initializer in DATA sees the earlier declarations only, B1
    "data_forward": ("""probe:
    int: a b + 1
    int: b 2
    return: int
    run:
        return: a
""", "refused B1 0 0 1\n"),
    # and sees the earlier ones
    "data_backward": ("""probe:
    int: a 1
    int: b a + 1
    return: int
    run:
        return: b
""", """declaration int: a 1 -> variable input 0 0
declaration int: -> variable input 0 1
name a -> variable input 0 0
name b -> variable input 0 1
"""),
    # a local of the CODE hides an input of the same name
    "shadow": ("""probe:
    int: x 1
    return: int
    run:
        int: x 2
        return: x
""", """declaration int: x 1 -> variable input 0 0
declaration int: x 2 -> variable local 0 2 0
name x -> variable local 0 2 0
"""),
    # two declarations of one variable at one level, B4
    "duplicate": ("""probe:
    return: int
    run:
        int: x 1
        int: x 2
        return: x
""", "refused B4 0 1 1\n"),
    # a Structure of the module, before and after the one that uses it
    "module_before": ("""Other:
    int: k 1
probe:
    return: int
    run:
        return: Other
""", """name Other -> structure 0
"""),
    "module_after": ("""probe:
    return: int
    run:
        return: Later
Later:
    int: k 1
""", """name Later -> structure 1
"""),
    # a system TYPE, a door, a word that is seen nowhere
    "type_word": ("""probe:
    return: int
    run:
        return: sizeof(int)
""", """call sizeof: -> system
name int -> type
"""),
    "door_word": ("""probe:
    return: int
    run:
        int: r 0
        r := c.errno
""", """declaration int: r 0 -> variable local 0 1 0
name r -> variable local 0 1 0
name c.errno -> door
"""),
    "unknown": ("""probe:
    return: int
    run:
        return: nothere
""", "refused B1 0 1 0 0\n"),
    # a record of the layout of the module is a TYPE
    "layout_type": ("""layout:
    Rec:
        int: a
probe:
    return: int
    run:
        return: sizeof(Rec)
""", """call sizeof: -> system
name Rec -> type 0 0
"""),
    # a declaration under a modifier is seen from the level of the modifier
    "modifier": ("""probe:
    const: int: limit 10
    return: int
    run:
        return: limit
""", """declaration int: limit 10 -> variable input 0 0 0
name limit -> variable input 0 0 0
"""),
    # two same-named places of one DATA are the same-named members of the bracket contract, section 10: the declarations
    # bind, and the access without its occurrence is refused by the count of the members (B5). The redeclaration of one
    # local of the CODE stays B4 (the case duplicate)
    "duplicate_data": ("""probe:
    int: x 1
    int: x 2
    return: int
    run:
        return: x
""", "refused B5 0 3 0 0\n"),
    # the members the unadorned access is refused over are the declarations of the DATA level the word was found in,
    # whatever the list the step stands in: one member of the same-named pair is a Structure, and the step stands in
    # the CODE of run, so the flag of the found level (not of the step list) decides - the promotion of a Frame to a
    # member Structure holds for the DATA level, and the count is 2, refused B5. The verdict is derived from the rule
    # before the run: the found level is the DATA of s (walk\place = stands\group), the step stands in the CODE of run;
    # the path numbers are the addressing of the refusal printer, aligned with its mechanical output (0 2 0 2, the step
    # slot after the backslash, as path_occurrence_structure_beyond prints)
    "member_structure_bare_in_code": ("""probe:
    s:
        int: f 1
        f:
            return: int
    return: int
    run:
        return: s\\f
""", "refused B5 0 2 0 2\n"),
    # a local of a block is not seen after the block, and is seen in the blocks inside it
    "block_scope": ("""probe:
    return: int
    run:
        if: 1
            int: z 1
        return: z
""", "refused B1 0 1 1 0\n"),
    "block_outer": ("""probe:
    return: int
    run:
        int: z 1
        if: 1
            return: z
""", """declaration int: z 1 -> variable local 0 1 0
name z -> variable local 0 1 0
"""),
    # a local declared after a block is not seen in the block, and a block is a level of its own: it may declare the name again
    # (a block is the second field of its keyword's Frame, the first being its condition)
    "later_outer": ("""probe:
    return: int
    run:
        if: 1
            return: z
        int: z 1
""", "refused B1 0 1 0 1 0 0\n"),
    "shadow_block": ("""probe:
    return: int
    run:
        int: x 1
        if: 1
            int: x 2
            return: x
""", """declaration int: x 1 -> variable local 0 1 0
declaration int: x 2 -> variable local 0 1 1 1 0
name x -> variable local 0 1 1 1 0
"""),
    # a modifier in CODE declares as it does in DATA
    "modifier_local": ("""probe:
    return: int
    run:
        const: int: y 3
        return: y
""", """declaration int: y 3 -> variable local 0 1 0 0
name y -> variable local 0 1 0 0
"""),
    # a TYPE alias is a TYPE of its Structure
    "alias": ("""probe:
    Pair :: (int int)
    return: int
    run:
        return: sizeof(Pair)
""", """alias Pair -> type 0 0
call sizeof: -> system
name Pair -> type 0 0
"""),
    # a variable of a Structure above the method, and one of the root of the module
    "group_variable": ("""Outer:
    int: shared 1
    probe:
        return: int
        run:
            return: shared
""", """name shared -> variable group 0 0
"""),
    "module_variable": ("""int: g 7
probe:
    return: int
    run:
        return: g
""", """name g -> variable module 0
"""),
    # a line that writes a TYPE as a path under a pointer series declares the name its last Frame opens with
    "type_path": ("""Calls:
    Host:
        int: n
    Body:
        int: m
probe:
    int: x 1
    @Calls\\Host: entry
    return: int
    run:
        @Calls\\Body: action @x
        return: entry
""", """declaration int: x 1 -> variable input 1 0
name @Calls -> structure 0
declaration Host: -> variable input 1 3
name @Calls -> structure 0
declaration Body: -> variable local 1 5 2
name @x -> variable input 1 0
name entry -> variable input 1 3
"""),
    # a pointer series is no part of the word it goes on with
    "pointer_word": ("""probe:
    int: x 1
    return: int
    run:
        @int: p @x
        return: p
""", """declaration int: x 1 -> variable input 0 0
declaration @int: -> variable local 0 2 0
name @x -> variable input 0 0
name p -> variable local 0 2 0
"""),
    # a comma ends an expression and is kept nowhere, so the labels of several actuals stand in groups of their own
    "labels": ("""probe:
    int: p 1
    int: q 2
    f:
        int: a
        int: b
        return: int
    return: int
    run:
        f(a := p, b := q)
""", """declaration int: p 1 -> variable input 0 0
declaration int: q 2 -> variable input 0 1
call f: -> method 0 2 formals p q returns
name p -> variable input 0 0
name q -> variable input 0 1
"""),
    # a door word whose tail is a record of a layout is a TYPE, and writes one before the name it declares
    "door_type": ("""layout:
    timespec:
        foreign: "<time.h>"
        long: tv_sec
probe:
    return: int
    run:
        c.timespec: spec sys\\c\\zero(c.timespec)
        spec\\tv_sec := 1
        return: 0
""", """declaration c.timespec: -> variable local 1 1 0
name sys -> system
name c.timespec -> type 0 0
name spec -> variable local 1 1 0
name tv_sec -> variable field 0 0 1
"""),
    # the label of an actual and a step of a path are no references
    "label": ("""probe:
    int: p 1
    f:
        int: a
        return: int
    return: int
    run:
        f(a := p)
""", """declaration int: p 1 -> variable input 0 0
call f: -> method 0 1 formals p returns
name p -> variable input 0 0
"""),
    # a step of a path is no reference: it names a member of what the step before it denotes
    "path_structure": ("""probe:
    inner:
        int: a 1
    return: int
    run:
        return: inner\\a
""", """name inner -> structure 0 0
name a -> variable field 0 0 0
"""),
    # a variable whose TYPE is a record of the layout, or a pointer to one, selects from the record
    "path_record": ("""layout:
    Rec:
        int: left
        int: right
probe:
    @Rec: p
    return: int
    run:
        return: p\\right
""", """declaration @Rec: -> variable input 1 0
name p -> variable input 1 0
name right -> variable field 0 0 1
"""),
    # each step is bound to the member of the owner the step before it gives
    "path_chain": ("""layout:
    Inner:
        int: n
    Outer:
        @Inner: inner
probe:
    @Outer: o
    return: int
    run:
        return: o\\inner\\n
""", """declaration @Outer: -> variable input 1 0
name o -> variable input 1 0
name inner -> variable field 0 1 0
name n -> variable field 0 0 0
"""),
    # lmx is a system TYPE and a record of the layout: a variable of it selects from the record
    "path_system": ("""layout:
    lmx:
        @lmx: parent
        size_t: length
probe:
    @lmx: child
    return: int
    run:
        return: child\\parent\\length
""", """declaration @lmx: child -> variable input 1 0
name child -> variable input 1 0
name parent -> variable field 0 0 0
name length -> variable field 0 0 1
"""),
    # an owner that has no such member, B2
    "path_missing": ("""layout:
    Rec:
        int: left
probe:
    @Rec: p
    return: int
    run:
        return: p\\middle
""", "refused B2 1 2 0 2\n"),
    # the same through a variable of a system TYPE
    "path_missing_system": ("""layout:
    lmx:
        size_t: length
probe:
    @lmx: child
    return: int
    run:
        return: child\\x
""", "refused B2 1 2 0 2\n"),
    # a step through a scalar is neither a step through a Structure nor through a pointer to one, B3
    "path_scalar": ("""probe:
    int: d 1
    return: int
    run:
        return: d\\anything
""", "refused B3 0 2 0 2\n"),
    # also where the declaration has no value
    "path_scalar_absent": ("""probe:
    ulong: limit
    return: int
    run:
        return: limit\\x
""", "refused B3 0 2 0 2\n"),
    # a pointer deeper than one level needs an explicit \\ for each extra level, B3
    "path_deep": ("""layout:
    Rec:
        int: left
probe:
    @@Rec: pp
    return: int
    run:
        return: pp\\left
""", "refused B3 1 2 0 2\n"),
    # several Structures of one name need the occurrence, B5
    "path_ambiguous": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
    return: int
    run:
        return: s\\f
""", "refused B5 0 2 0 2\n"),
    # and the occurrence selects one, counting from zero (structure-index, docs/spec/LMX_semantics.en.md: the consumer
    # obtains the owner, evaluates the occurrence number among same-named members once, and returns the selected place;
    # reads, writes and address-taking use the selected place; the bracket contract, section 9). The provider of slice
    # S5a routes both seams of the step into member: the member is bound at the step, the occurrence number of a constant
    # checked against the same-named count, the number of an expression bound with the mark of the run-time selection
    "path_occurrence": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
    return: int
    run:
        return: s\\[1]f
""", """name s -> structure 0 0
name [1]f -> structure 0 0 1
"""),
    # a call written with an occurrence has a head of two parts, and the occurrence is the same
    "path_occurrence_call": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
    return: int
    run:
        s\\[0]f()
""", """name s -> structure 0 0
call [0]f: -> method 0 0 0 formals
"""),
    # a constant occurrence beyond the ones there are names no member, B2 (the bracket contract, section 10: D\\[6]field
    # is absent; the rejections by position: an invalid occurrence number is rejected by the consumer)
    "path_occurrence_missing": ("""probe:
    s:
        f:
            return: int
    return: int
    run:
        return: s\\[3]f
""", "refused B2 0 2 0 2\n"),
    # an occurrence written as an expression of records alone, s\\[1 + 1]f, is the number it evaluates to (P4e3): Extent
    # reads it, with the one grouper and Static, from the records; a number not defined is E18, and one that names no
    # member is B2
    "path_occurrence_sum": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
        f:
            return: int
    return: int
    run:
        return: s\\[1 + 1]f
""", """name s -> structure 0 0
name [1 + 1]f -> structure 0 0 2
"""),
    "path_occurrence_product_call": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
        f:
            return: int
    return: int
    run:
        s\\[2 * 1]f()
""", """name s -> structure 0 0
call [2 * 1]f: -> method 0 0 2 formals
"""),
    "path_occurrence_group": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
        f:
            return: int
    return: int
    run:
        return: s\\[(3 - 2)]f
""", """name s -> structure 0 0
name [(3 - 2)]f -> structure 0 0 1
"""),
    "path_occurrence_beyond": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
        f:
            return: int
    return: int
    run:
        return: s\\[1 + 2]f
""", "refused B2 0 2 0 2\n"),
    "path_occurrence_not_defined": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
        f:
            return: int
    return: int
    run:
        return: s\\[1 / 0]f
""", "refused E18 0 2 0 2\n"),
    # a constant that is no nonnegative integer, -1 and 1.5, names no member of the owner either (K50, the decision on
    # the six answers: the quiet acceptance of the former step without a result is abolished)
    "refuse_negative": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
        f:
            return: int
    return: int
    run:
        return: s\\[0 - 1]f
""", "refused B2 0 2 0 2\n"),
    "refuse_floating": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
        f:
            return: int
    return: int
    run:
        return: s\\[1.5]f
""", "refused B2 0 2 0 2\n"),
    # an occurrence whose number is an expression binds: the result names the member word, the count of the same-named
    # members and the run-time selection, which no consumer reads as a statically selected member (K50); the first
    # same-named member stands in the target until the selection of S5b lowers it. The body of the square is read as the
    # list it is, so the word of the number is bound as any word is, after the square that carries it
    "path_occurrence_word": ("""probe:
    s:
        f:
            return: int
        f:
            return: int
    int: k 1
    return: int
    run:
        return: s\\[k]f
""", """declaration int: k 1 -> variable input 0 1
name s -> structure 0 0
name [k]f -> structure 0 0 0 name f among 2 selected at run time
name k -> variable input 0 1
"""),
    # the structure of the acceptance of the bracket contract, section 10, read as a binding case: the fields named field
    # among the other members of D, and a constant beyond them, refused by the consumer (B2)
    "path_occurrence_structure_beyond": ("""probe:
    D:
        int: field 10
        int: a 100
        int: field 20
        int: field 30
        int: b 200
        int: field 40
        int: field 50
        int: field 60
    return: int
    run:
        return: D\\[6]field
""", "refused B2 0 2 0 2\n"),
    # a member written with the name of a keyword is a member
    "path_keyword": ("""probe:
    inner:
        end:
            return: int
    return: int
    run:
        return: inner\\end
""", """name inner -> structure 0 0
name end -> structure 0 0 0
"""),
    # a step glued to a square names a member, and what is taken of it is for the operator that reads the square
    "path_index": ("""layout:
    Pages:
        @uintptr_t: keys
probe:
    @Pages: pages
    return: int
    run:
        return: pages\\keys[0]
""", """declaration @Pages: -> variable input 1 0
name pages -> variable input 1 0
"""),
    "path_index_missing": ("""layout:
    Pages:
        @uintptr_t: keys
probe:
    @Pages: pages
    return: int
    run:
        return: pages\\nokeys[0]
""", "refused B2 1 2 0 2\n"),
    # what the language, the platform or an expression tells is not checked: sys is a root of the language, an os receiver holds
    # the members of the platforms it names, and what stands after a call or a group is a value
    "path_unchecked": ("""probe:
    plat:
        os:
            win:
                ms:
                    return: int
            default:
                ms:
                    return: int
    int: v 1
    return: int
    run:
        sys\\changeParent(v v)
        plat\\ms()
        return: (v)\\anything
""", """declaration int: v 1 -> variable input 0 1
name sys -> system
name v -> variable input 0 1
name v -> variable input 0 1
name plat -> structure 0 0
name v -> variable input 0 1
"""),
    # a program that holds the module sys (sys.lm2) has that Structure: its method is called as the method of any Structure is, and what the module does not hold is a
    # receiver as before (the TYPE argument of sys\alignof is a TYPE)
    "sys_module_method": ("""sys:
    @lmx: operand
    return: @lmx
    fromLmx:
        return: operand
probe:
    @lmx: text
    return: @lmx
    run:
        return: sys\\fromLmx(text)
""", """declaration @lmx: text -> variable input 1 0
name sys -> structure 0
call fromLmx: -> method 0 2 formals operand returns
name text -> variable input 1 0
"""),
    "sys_receiver_with_module": ("""sys:
    @lmx: operand
    return: @lmx
probe:
    return: int
    run:
        sys\\alignof(int)
        return: 0
""", """name sys -> structure 0
name int -> type
"""),
    # the head of a call is a word of its own: the Structure it names is the target, and the call is bound to it, as a method
    "call_head": ("""probe:
    f:
        int: x
        return: int
    return: int
    run:
        f(1)
        f: 2
""", """call f: -> method 0 0 formals returns
call f: -> method 0 0 formals returns
"""),
    # by a path, whose steps are members of the Structures before them, the last one being the target
    "call_path": ("""probe:
    g:
        h:
            return: int
    return: int
    run:
        int: x 0
        g\\h(1)
        x := g\\h()
""", """declaration int: x 0 -> variable local 0 2 0
name g -> structure 0 0
call h: -> method 0 0 0 formals
name x -> variable local 0 2 0
name g -> structure 0 0
call h: -> method 0 0 0 formals
"""),
    # a pointer to a Structure is called as what it points to, and so is a pointer to nothing
    "call_pointer": ("""probe:
    @lmx: link
    return: int
    run:
        link(1)
""", """declaration @lmx: link -> variable input 0 0
call link: -> variable input 0 0
"""),
    # the doors and the forms of the language are called as they are
    "call_door_system": ("""probe:
    return: int
    run:
        c.puts("x")
        sizeof(int)
""", """call c.puts: -> door
call sizeof: -> system
name int -> type
"""),
    # the head of a call is seen like any word: nowhere, B1
    "call_unknown": ("""probe:
    return: int
    run:
        nothere(1)
""", "refused B1 0 1 0\n"),
    # a number cannot be called, B6, nor a record of the layout, nor a TYPE alias, a named signature being no implementation
    "call_number": ("""probe:
    int: v 5
    return: int
    run:
        v(1)
""", "refused B6 0 2 0\n"),
    "call_record": ("""layout:
    Rec:
        int: a
probe:
    return: int
    run:
        Rec(1)
""", "refused B6 1 1 0\n"),
    "call_alias": ("""probe:
    Pair :: (int int)
    return: int
    run:
        Pair(1 2)
""", "refused B6 0 4 0\n"),
    # a step is called as its owner's member, and a member that is a number cannot be: B6
    "call_step": ("""layout:
    Rec:
        int: left
        @lmx: link
probe:
    @Rec: p
    return: int
    run:
        p\\link(1)
""", """declaration @Rec: -> variable input 1 0
name p -> variable input 1 0
call link: -> variable field 0 0 1
"""),
    "call_step_number": ("""layout:
    Rec:
        int: left
probe:
    @Rec: p
    return: int
    run:
        p\\left(1)
""", "refused B6 1 2 2\n"),
    # a TYPE has no members and is no value: the steps after the group that holds it are the path of what it is applied to, as C
    # reads (T)*p, and the TYPE stands as its own field. Where the group holds a value, they are steps of the value
    "type_then_path": ("""layout:
    Rec:
        @lmx: entries
probe:
    @Rec: fields
    return: int
    run:
        @lmx: held (cast: (@lmx) \\fields\\entries)
""", """declaration @Rec: -> variable input 1 0
declaration @lmx: -> variable local 1 2 0
call cast: -> system
name @lmx -> type
name fields -> variable input 1 0
name entries -> variable field 0 0 0
"""),
    "type_then_unknown": ("""probe:
    return: int
    run:
        @lmx: held (cast: (@lmx) \\nothere\\entries)
""", "refused B1 0 1 0 1 0 2\n"),
    # the words outside the first build are refused where they are written, as calls, as modifiers and as names; a name that the
    # program declares is its own
    "outside_call": ("""probe:
    return: int
    run:
        for: 1
""", "refused B9 0 1 0\n"),
    "outside_modifier": ("""probe:
    return: int
    run:
        dynamic: int: q 1
""", "refused B9 0 1 0\n"),
    "outside_name": ("""probe:
    return: int
    run:
        return: node
""", "refused B9 0 1 0 0\n"),
    # an os receiver takes the branch named as the target, else default, and the branch stands in the place of the receiver: what it
    # declares is seen after it. The branch the target does not take is read by nothing
    "os_named": ("""probe:
    return: int
    run:
        os:
            win:
                int: z 1
            default:
                int: z 2
        return: z
""", """os -> branch 0 1 0 0
declaration int: z 1 -> variable local 0 1 0 0 0
name z -> variable local 0 1 0 0 0
""", "win"),
    "os_default": ("""probe:
    return: int
    run:
        os:
            win:
                int: z 1
            default:
                int: z 2
        return: z
""", """os -> branch 0 1 0 1
declaration int: z 2 -> variable local 0 1 0 1 0
name z -> variable local 0 1 0 1 0
""", "linux"),
    "os_unread": ("""probe:
    return: int
    run:
        os:
            win:
                int: z 1
            default:
                nothere(1)
        return: z
""", """os -> branch 0 1 0 0
declaration int: z 1 -> variable local 0 1 0 0 0
name z -> variable local 0 1 0 0 0
""", "win"),
    # no branch for the target and no default: the receiver gives nothing, and nothing in it is read
    "os_nothing": ("""probe:
    return: int
    run:
        os:
            win:
                nothere(1)
        return: 5
""", """""", "linux"),
    # a receiver needs the target to be given, B8, and so does a branch that no Structure is, and a branch that is repeated
    "os_no_target": ("""probe:
    return: int
    run:
        os:
            win:
                int: z 1
""", "refused B8 0 1 0\n"),
    "os_repeated": ("""probe:
    return: int
    run:
        os:
            win:
                int: z 1
            win:
                int: z 2
""", "refused B8 0 1 0 1\n", "win"),
    "os_bare_branch": ("""probe:
    return: int
    run:
        os:
            win:
                int: z 1
            default
""", "refused B8 0 1 0 1\n", "win"),
    # the members under the branch the target takes are members of the Structure the receiver stands in
    "os_member": ("""probe:
    plat:
        os:
            win:
                ms:
                    return: int
            default:
                us:
                    return: int
    return: int
    run:
        plat\\ms()
""", """name plat -> structure 0 0
call ms: -> method 0 0 0 0 0 formals
""", "win"),
    "os_member_missing": ("""probe:
    plat:
        os:
            win:
                ms:
                    return: int
            default:
                us:
                    return: int
    return: int
    run:
        plat\\ms()
""", "refused B2 0 2 2\n", "linux"),
    # a call takes the variables of the DATA of what it calls, in order, those under a modifier and those under the branch of an os
    # receiver that the target takes among them; and gives a result where the DATA has a return
    "formals_group": ("""probe:
    adder:
        int: a
        @lmx: b
        return: int
        add:
            return: a
    return: int
    run:
        adder\\add(1 2)
""", """name adder -> structure 0 0
call add: -> method 0 0 3 formals a b returns
"""),
    "formals_modifier": ("""probe:
    adder:
        const: int: a 1
        int: b
        add:
            return: a
    return: int
    run:
        adder\\add()
""", """name adder -> structure 0 0
call add: -> method 0 0 2 formals a b
"""),
    "formals_win": ("""probe:
    adder:
        os:
            win:
                int: w
            default:
                int: d
        add:
            return: 0
    return: int
    run:
        adder\\add()
""", """name adder -> structure 0 0
call add: -> method 0 0 1 formals w
""", "win"),
    "formals_default": ("""probe:
    adder:
        os:
            win:
                int: w
            default:
                int: d
        add:
            return: 0
    return: int
    run:
        adder\\add()
""", """name adder -> structure 0 0
call add: -> method 0 0 1 formals d
""", "linux"),
    # the right side of a named signature is one description of DATA: the address of a template, a group, or TYPEs joined by ->;
    # a value, a call and an operation of values are not, B7
    "signature_forms": ("""probe:
    SumData:
        int: a
        return: int
    Sum :: @SumData
    Sig :: (int: a; int: b; return: int)
    Fun :: int -> (int int)
    Pair :: (int int)
    return: int
    run:
        return: 0
""", """alias Sum -> type 0 1
alias Sig -> type 0 4
alias Fun -> type 0 7
alias Pair -> type 0 12
"""),
    # the Structure itself and its lexical ancestors are seen by name from inside, wherever they stand in their level, and a path
    # through \\ reaches a field that comes later
    "self_in_data": ("""probe:
    int: v probe\\w
    int: w 2
    return: int
    run:
        return: 0
""", """declaration int: -> variable input 0 0
name probe -> structure 0
name w -> variable field 0 1
declaration int: w 2 -> variable input 0 1
"""),
    # the words of a description are looked up as every word is, back and up: a template that comes later is B1, and is reached by a
    # path through \ from a lexical ancestor (the author, 29 Nov)
    "signature_forward": ("""probe:
    Sum :: @SumData
    SumData:
        int: a
    return: int
    run:
        return: 0
""", "refused B1 0 2\n"),
    "signature_path": ("""probe:
    Sum :: @probe\\SumData
    SumData:
        int: a
    return: int
    run:
        return: 0
""", """alias Sum -> type 0 0
"""),
    "signature_value": ("""probe:
    Sum :: 5
    return: int
    run:
        return: 0
""", "refused B7 0 2\n"),
    "signature_call": ("""probe:
    Sum :: f()
    return: int
    run:
        return: 0
""", "refused B7 0 2\n"),
    "signature_operation": ("""probe:
    Sum :: int + int
    return: int
    run:
        return: 0
""", "refused B7 0 3\n"),
    # a Structure used as the TYPE of a variable is looked up as every word is, back and up from the declaration, and is what a step
    # through the variable selects from; a pointer to a named signature is called with the DATA that the signature describes
    "model_step": ("""probe:
    Api:
        int: count
    @Api: api
    return: int
    run:
        return: api\\count
""", """declaration @Api: -> variable input 0 1
name api -> variable input 0 1
name count -> variable field 0 0 0
"""),
    "model_missing": ("""probe:
    Api:
        int: count
    @Api: api
    return: int
    run:
        return: api\\nothere
""", "refused B2 0 3 0 2\n"),
    "signature_template_formals": ("""probe:
    Adder:
        int: a
        int: b
        return: int
    Add :: @probe\\Adder
    API:
        @Add: add
    @API: api
    return: int
    run:
        api\\add(1 2)
""", """alias Add -> type 0 1
declaration @API: -> variable input 0 7
name api -> variable input 0 7
call add: -> variable field 0 6 0 formals a b returns
"""),
    "signature_group_formals": ("""probe:
    Add :: (int: a; int: b; return: int)
    API:
        @Add: add
    @API: api
    return: int
    run:
        api\\add(1 2)
""", """alias Add -> type 0 0
declaration @API: -> variable input 0 4
name api -> variable input 0 4
call add: -> variable field 0 3 0 formals a b returns
"""),
    # the word an index starts with is bound as a word is, and the head of a Frame in a square is bound as a method where it names a
    # Structure (it may be a value, a slice starts with)
    "index_base": ("""probe:
    return: int
    run:
        int: a 0
        return: a[1]
""", """declaration int: a 0 -> variable local 0 1 0
index a[] -> variable local 0 1 0
"""),
    "index_unknown": ("""probe:
    return: int
    run:
        return: nothere[1]
""", "refused B1 0 1 0 0\n"),
    # the squares of a composite head are lists of their own (the book, 12.1.2: written extents are full VALUE expressions, obtained in the
    # original context): the words in them are bound as everywhere, back and up from the Frame, and a refusal in one is told at the Frame.
    # A square is read as any square is, so that a call in it is a Frame in a square (`frame`, as in frame_head)
    "head_square_word": ("""probe:
    int: k 3
    return: int
    run:
        [k]int: z
""", """declaration int: k 3 -> variable input 0 0
name k -> variable input 0 0
declaration [k]int: -> variable local 0 2 0
"""),
    "head_square_unknown": ("""probe:
    return: int
    run:
        [kk]int: z
""", "refused B1 0 1 0\n"),
    "head_square_own_name": ("""probe:
    return: int
    run:
        [z]int: z
""", "refused B1 0 1 0\n"),
    "head_square_group": ("""probe:
    int: k 3
    return: int
    run:
        [(k + 1)]int: z
""", """declaration int: k 3 -> variable input 0 0
name k -> variable input 0 0
declaration [(k + 1)]int: -> variable local 0 2 0
"""),
    "head_square_two_axes": ("""probe:
    int: k 3
    return: int
    run:
        [k][2]int: z
""", """declaration int: k 3 -> variable input 0 0
name k -> variable input 0 0
declaration [k][2]int: -> variable local 0 2 0
"""),
    "head_square_empty": ("""probe:
    return: int
    run:
        []int: z
""", """declaration []int: z -> variable local 0 1 0
"""),
    "head_square_call": ("""probe:
    lo:
        return: int
    return: int
    run:
        [lo()]int: z
""", """frame lo: -> method 0 0
declaration [lo()]int: -> variable local 0 2 0
"""),
    "head_square_in_data": ("""probe:
    int: k 3
    [k]int: arr
    return: int
    run:
        return: 0
""", """declaration int: k 3 -> variable input 0 0
name k -> variable input 0 0
declaration [k]int: -> variable input 0 1
"""),
    "head_square_forward": ("""probe:
    [k]int: arr
    int: k 3
    return: int
    run:
        return: 0
""", "refused B1 0 0\n"),
    "frame_head": ("""probe:
    lo:
        return: int
    return: int
    run:
        int: v 0
        return: v[lo(): 2]
""", """declaration int: v 0 -> variable local 0 2 0
index v[] -> variable local 0 2 0
frame lo: -> method 0 0
"""),
    "frame_unknown": ("""probe:
    return: int
    run:
        int: v 0
        return: v[nothere(): 2]
""", "refused B1 0 1 1 0 0\n"),
    # a Frame in a square whose head is a value starts a slice, and the rest of the square goes on in its body (grammar 5.7)
    "frame_value_head": ("""probe:
    int: a 1
    int: b 2
    int: v 3
    return: int
    run:
        return: v[a:b]
""", """declaration int: a 1 -> variable input 0 0
declaration int: b 2 -> variable input 0 1
declaration int: v 3 -> variable input 0 2
index v[] -> variable input 0 2
frame a: -> variable input 0 0
name b -> variable input 0 1
"""),
    # a free square names an operation by a sign alone, by a Frame headed by a sign, by a sign and the group that ends it: the sign is bound
    # to nothing, and the words of its arguments are references, their labels are not
    "square_operation_sign_frame": ("""probe:
    int: a 1
    int: b 2
    return: int
    run:
        return: a [*: 1:0] b
""", """declaration int: a 1 -> variable input 0 0
declaration int: b 2 -> variable input 0 1
name a -> variable input 0 0
name b -> variable input 0 1
"""),
    "square_operation_settings": ("""probe:
    int: a 1
    int: b 2
    int: min 3
    return: int
    run:
        return: a [+: 1:0; reduce := min] b
""", """declaration int: a 1 -> variable input 0 0
declaration int: b 2 -> variable input 0 1
declaration int: min 3 -> variable input 0 2
name a -> variable input 0 0
name min -> variable input 0 2
name b -> variable input 0 1
"""),
    "square_operation_group": ("""probe:
    int: a 1
    int: b 2
    return: int
    run:
        return: a [*(1:0)] b
""", """declaration int: a 1 -> variable input 0 0
declaration int: b 2 -> variable input 0 1
name a -> variable input 0 0
name b -> variable input 0 1
"""),
    # an operation where the extent of a TYPE is written is refused (E14)
    "square_operation_as_extent": ("""probe:
    int: a 1
    return: int
    run:
        [*: 1:0]int: z a
""", "refused E14 0 2 0\n"),
    # a path steps through a group, from a method of a group that holds it (a group of its own beside it) and from a sibling of that group
    "path_through_group_of_own_data": ("""Clock:
    ulong:
        return: int
        now:
            return: 1
    probe:
        return: int
        run:
            return: Clock\\ulong\\now()
""", """name Clock -> structure 0
name ulong -> structure 0 0
call now: -> method 0 0 1 formals returns
"""),
    "path_through_group_from_sibling": ("""Clock:
    ulong:
        return: int
        now:
            return: 1
probe:
    return: int
    run:
        return: Clock\\ulong\\now()
""", """name Clock -> structure 0
name ulong -> structure 0 0
call now: -> method 0 0 1 formals returns
"""),
    # the DATA of a method is executed, and a Structure named by a system TYPE word there is a TYPE without its NAME (B6): a method that
    # stands in a group beside such a Structure has it in its DATA, whatever path it calls (Haiku, 9 Dec); the draft keeps its methods in
    # groups of their own (Clock\\ulong\\now, not a method of Clock)
    "type_named_group_in_data": ("""probe:
    ulong:
        now:
            return: 1
    return: int
    run:
        return: probe\\ulong\\now()
""", "refused B6 0 0 0\n"),
    # a word is the word of an operation where what it names has the template of one in its DATA: left, depth and right (binary),
    # depth and right (prefix), left and depth (suffix); a call of it is a call
    "operator_binary": ("""probe:
    int: left
    int: depth
    int: right
    return: int
    plus:
        return: 1
    run:
        return: 1 plus 2
""", """declaration int: left -> variable input 0 0
declaration int: depth -> variable input 0 1
declaration int: right -> variable input 0 2
name plus -> operator 0 4
"""),
    "operator_prefix": ("""probe:
    int: depth
    int: right
    return: int
    neg:
        return: 1
    run:
        return: neg 2
""", """declaration int: depth -> variable input 0 0
declaration int: right -> variable input 0 1
name neg -> operator 0 3
"""),
    # an operation may be written as a path: the word that ends it names the Structure whose DATA has the template, the steps
    # before it only name where it is (grammar 3.6, Percent\\addPercent)
    "operator_path": ("""Percent:
    int: left
    int: depth
    int: right
    addPercent:
        return: 1
probe:
    return: int
    run:
        return: 1 Percent\\addPercent 2
""", """name Percent -> structure 0
name addPercent -> operator 0 3
"""),
    # a path that goes on after a word of this kind does not end there
    "operator_path_goes_on": ("""Percent:
    int: left
    int: depth
    int: right
    addPercent:
        int: n 1
probe:
    return: int
    run:
        return: Percent\\addPercent\\n
""", """name Percent -> structure 0
name addPercent -> structure 0 3
name n -> variable field 0 3 0
"""),
    "operator_no_depth": ("""probe:
    int: left
    int: right
    return: int
    plus:
        return: 1
    run:
        return: 1 plus 2
""", """declaration int: left -> variable input 0 0
declaration int: right -> variable input 0 1
name plus -> structure 0 3
"""),
    # a declaration leaves no value before its initializer: a \\ after the NAME is the dereference of what follows it, whose word is a
    # reference as any, and not a step through the NAME
    "declaration_initializer_deref": ("""probe:
    int: q 5
    return: int
    run:
        int: z \\q
        return: z
""", """declaration int: q 5 -> variable input 0 0
declaration int: -> variable local 0 2 0
name q -> variable input 0 0
name z -> variable local 0 2 0
"""),
    "outside_declared": ("""probe:
    return: int
    run:
        int: test 1
        return: test
""", """declaration int: test 1 -> variable local 0 1 0
name test -> variable local 0 1 0
"""),
    # a Structure written as a path in the place of a TYPE is the TYPE as a whole, so that the \\ after it is the dereference of what follows,
    # whose words are references (the author's rule for cast, 9 Dec: Structure there is a TYPE)
    "cast_type_path_deref": ("""API:
    int: a
    Host:
        int: b
probe:
    int: v 1
    return: int
    run:
        int: z (cast: (@API\\Host) \\v)
""", """declaration int: v 1 -> variable input 1 0
declaration int: -> variable local 1 2 0
call cast: -> system
name @API -> type 0
name Host -> type 0 1
name v -> variable input 1 0
"""),
    # the receivers' contracts: a TYPE reads the NAME it declares as its first argument, and refuses a Frame with none (B6) or one whose
    # first argument is no word
    "type_no_name": ("""probe:
    return: int
    run:
        int()
""", "refused B6 0 1 0\n"),
    "type_not_name": ("""probe:
    return: int
    run:
        int: 5
""", "refused B6 0 1 0 0\n"),
    # the name a TYPE declares is of the portable form, S9
    "type_not_portable": ("""probe:
    return: int
    run:
        int: ёж 1
""", "refused S9 0 1 0\n"),
    # cast takes a TYPE as its first argument: a Structure there is a TYPE, and is no address that is taken
    "cast_type_role": ("""API:
    int: a
probe:
    return: int
    run:
        @int: p (cast: (@API) 0)
""", """declaration @int: -> variable local 1 1 0
call cast: -> system
name @API -> type 0
"""),
    # if and the other receivers of the language receive their arguments as a call does: their words are references
    "if_args": ("""probe:
    int: a 1
    return: int
    run:
        if: a = 1
            return: a
""", """declaration int: a 1 -> variable input 0 0
name a -> variable input 0 0
name a -> variable input 0 0
"""),
    # in the role of DATA a Structure of the program stays data: what its body names is read where it is called
    "data_member_unread": ("""probe:
    inner:
        return: nothere
    return: int
    run:
        return: 0
""", ""),
    # a word with a dot that names nothing, and a quoted head, name nothing: B1
    "unknown_dotted": ("""probe:
    return: int
    run:
        return: nothing.here
""", "refused B1 0 1 0 0\n"),
    "quoted_head": ("""probe:
    return: int
    run:
        "s": 1
""", "refused B1 0 1 0\n"),
    # a door word that names a record of the layout is a TYPE wherever a TYPE is read: the head of a declaration, the first argument of
    # sys\c\zero, of sys\alignof and of sizeof, and the value of a local that sys\c\zero gives (P3 3.4); the layout is a root of the walk
    "door_type_places": ("""layout:
    timespec:
        foreign: "<time.h>"
        long: tv_sec
probe:
    return: int
    run:
        c.timespec: spec sys\\c\\zero(c.timespec)
        size_t: width sizeof(c.timespec)
        size_t: bound sys\\alignof(c.timespec)
        size_t: value sys\\c\\zero(c.timespec)
        return: 0
""", """declaration c.timespec: -> variable local 1 1 0
name sys -> system
name c.timespec -> type 0 0
declaration size_t: -> variable local 1 1 1
call sizeof: -> system
name c.timespec -> type 0 0
declaration size_t: -> variable local 1 1 2
name sys -> system
name c.timespec -> type 0 0
declaration size_t: -> variable local 1 1 3
name sys -> system
name c.timespec -> type 0 0
"""),
    # the first argument of sys\alignof and of sys\c\zero is a TYPE as that of cast and sizeof is (the one table of the receivers): a
    # system TYPE is one, and a Structure of the program is a TYPE and no address
    "sys_first_argument_is_a_type": ("""Rec:
    int: m 1
probe:
    return: int
    run:
        sys\\alignof(int)
        sys\\alignof(@)
        sys\\alignof(Rec)
        sys\\c\\zero(Rec)
        sizeof(Rec)
        return: 0
""", """name sys -> system
name int -> type
name sys -> system
name @ -> type
name sys -> system
name Rec -> type 0
name sys -> system
name Rec -> type 0
call sizeof: -> system
name Rec -> type 0
"""),
    # the second argument of sys\c\callback is read as it comes
    "sys_callback_second_argument_is_a_value": ("""probe:
    int: v 1
    return: int
    run:
        sys\\c\\callback(v v)
        return: 0
""", """declaration int: v 1 -> variable input 0 0
name sys -> system
name v -> variable input 0 0
name v -> variable input 0 0
"""),
    # a word under sys that the language does not tell is no member of it, B2, where the program holds no module sys, where it holds one, and two steps down
    "sys_unknown_step": ("""probe:
    return: int
    run:
        sys\\typo(1)
        return: 0
""", "refused B2 0 1 2\n"),
    "sys_unknown_member": ("""sys:
    @lmx: operand
    return: @lmx
probe:
    return: int
    run:
        sys\\typo(1)
        return: 0
""", "refused B2 1 1 2\n"),
    "sys_unknown_second_step": ("""probe:
    return: int
    run:
        sys\\c\\typo(1)
        return: 0
""", "refused B2 0 1 4\n"),
    # a TYPE written as a path, @probe\\Add: add, names the alias the first words reach, and a call through the variable is bound with the DATA the alias describes
    "signature_path_place": ("""probe:
    Adder:
        int: a
        int: b
        return: int
    Add :: @probe\\Adder
    API:
        @probe\\Add: add
    @API: api
    return: int
    run:
        api\\add(1 2)
""", """alias Add -> type 0 1
declaration @API: -> variable input 0 7
name api -> variable input 0 7
call add: -> variable field 0 6 2 formals a b returns
"""),
}


def main(argv: list[str]) -> None:
    parts = []
    for name, (source, expected, *target) in CASES.items():
        data, text, platform = source.encode("utf-8"), expected.encode("utf-8"), (target[0] if target else "").encode("utf-8")
        parts.append(f"== {name} {len(data)} {len(text)} {len(platform)}\n".encode("ascii") + data + text + platform)
    pathlib.Path(argv[0]).write_bytes(b"".join(parts))


if __name__ == "__main__":
    main(sys.argv[1:])
