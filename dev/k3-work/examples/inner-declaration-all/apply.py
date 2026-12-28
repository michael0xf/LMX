#!/usr/bin/env python3
# EVERY TYPE (opus, 28 December, for 231): a declaration inside an expression is the same declaration as at a line of its own, whose value goes on into the expression.
# Before the statement the name is declared by the declaration's own road, whatever its TYPE; in the expression `name := value` stands at its place. No list of TYPEs.
# Over 229 + inner-declaration/apply.py (that is, 230). Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")


def once(old, new, count=1):
    global t
    assert t.count(old) == count, (old[:100], t.count(old))
    t = t.replace(old, new)


# the whole method `declared:` of the lifting
head = "            # the declaration at slot inside an expression, `name :TYPE value`"
assert t.count(head) == 1, t.count(head)
i = t.index(head)
j = t.index("        ---\n", i)
t = t[:i] + '''            # the declaration at slot inside an expression: before the statement the name is declared by the declaration's own road, whatever its TYPE, and in the
            # expression `name := value` stands at its place. A declaration settled into a record holds a literal: the record runs as it is, its text gives the literal
            declared:
                arena :@KernelArena state\\arena
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name = 0 || slot@ = 0 || count@ + 1U >= length(found)
                    return: slot
                value :@ 0
                before :@ 0
                # a record holds a literal: what the statement read is the name, but a `while:` condition is made again at every check and assigns the literal again
                settled :int (cast: (int) (Printer\\arena_place\\field(arena slot) = Printer\\field\\record))
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\record
                    written :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena slot)
                    if: written = 0
                        return: slot
                    bytes :@char (cast: (@char) written\\storage)
                    at :size_t length(name)
                    while: at < length(written) && bytes[at] = ' '
                        at := at + 1U
                    while: at < length(written) && bytes[at] != ' '
                        at := at + 1U
                    while: at < length(written) && bytes[at] = ' '
                        at := at + 1U
                    if: at >= length(written)
                        return: slot
                    literal :@byte Literal\\arena_bytes_count\\literal(arena bytes + at length(written) - at)
                    if: literal = 0 || Names\\arena_address_record\\bind(arena literal Names\\arena_bytes_count\\intern(arena bytes + at length(written) - at)) != 0
                        return: 0
                    value := (cast: (@) literal)
                    before := slot@
                else:
                    node :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(node) != 3U
                        return: slot
                    cells :@@ (cast: (@@) node\\storage)
                    # a declaration inside the value is lifted first, in the order of evaluation
                    inner :@@ Walk\\state_slot_under_to_ref_ref\\rewritten(state cells + 2U 1 found count)
                    if: inner = 0
                        return: 0
                    if: count@ + 1U >= length(found)
                        return: slot
                    bare :@KernelLmx Graph\\arena_parent_count\\create(arena node\\parent 3U)
                    zero :@byte Literal\\arena_bytes_count\\literal(arena "0" 1U)
                    if: bare = 0 || zero = 0 || Names\\arena_address_record\\bind(arena (cast: (@) bare) name) != 0 || Names\\arena_address_record\\bind(arena zero Names\\arena_bytes_count\\intern(arena "0" 1U)) != 0
                        return: 0
                    bare_cells :@@ (cast: (@@) bare\\storage)
                    bare_cells[0] := cells[0]
                    bare_cells[1] := cells[1]
                    bare_cells[2] := (cast: (@) zero)
                    if: under = 3
                        bare_cells[2] := inner@
                    value := inner@
                    before := (cast: (@) bare)
                taken :@@ (cast: (@@) found\\storage)
                taken[count@] := before
                count@ := count@ + 1U
                named :@byte Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\name(arena))
                if: under = 3 || (settled != 0 && state\\lift_repeats = 0)
                    read_carried :@KernelLmx Graph\\arena_parent_count\\create(arena state\\method 1U)
                    if: named = 0 || read_carried = 0 || Names\\arena_address_record\\bind(arena named name) != 0
                        return: 0
                    read_kept :@@ (cast: (@@) read_carried\\storage)
                    read_kept[0] := (cast: (@) named)
                    return: read_kept
                parent :@KernelLmx state\\method
                assign :@KernelLmx Graph\\arena_parent_count\\create(arena parent 2U)
                if: named = 0 || assign = 0 || Names\\arena_address_record\\bind(arena named name) != 0 || Names\\arena_address_record\\bind(arena (cast: (@) assign) Names\\arena_bytes_count\\intern(arena ":=" 2U)) != 0
                    return: 0
                sides :@@ (cast: (@@) assign\\storage)
                sides[0] := (cast: (@) named)
                sides[1] := value
                carried :@KernelLmx Graph\\arena_parent_count\\create(arena parent 1U)
                if: carried = 0
                    return: 0
                kept :@@ (cast: (@@) carried\\storage)
                kept[0] := (cast: (@) assign)
                return: kept
''' + t[j:]

# the lifted declarations are remembered after they are written, so that writing one does not count itself
for indent in ("                    ", "                "):
    line = indent + "Walk\\state_lifted_to_int\\remembered(state found count@)\n"
    while line in t:
        t = t.replace(line, "", 1)
assert "remembered(state found count@)" not in t

# the translator writes each by the ordinary road of a statement
a = t.index("                        # the local is declared by the translator's own line")
b = t.index("                    slot := parts + lifted_count\n", a)
t = t[:a] + '''                        before :int Walk\\state_slot_indent_text_to_int\\statement(state parts + each indent text)
                        if: before != 0
                            return: before
                        each := each + 1U
                    Walk\\state_lifted_to_int\\remembered(state lifted lifted_count)
''' + t[b:]

# WHERE A DECLARATION IS EXECUTED (opus, 28 December): `under` is 0 at the level of a statement, 1 inside an operand (lifted), 2 at an actual of a call, 3 inside an
# operand of an actual: there `name := value` would write the CALLEE's place (:1217), while the declaration belongs to the caller, so the whole declaration is made
# before the statement and the actual reads the name. An actual
# starts afresh: a declaration there is data and a group there is a piece, whose statements are lifted each in its own place when the piece is written; so is the
# operand of a named actual `name := (…)`, where `:=` names the input (7.6.1); a literal Structure `@(…)` holds fields. Every expression position lifts: an operand
# of a sign, the value of `return:`, an initial value, a condition
once("""                if: (field = Printer\\field\\declaration || field = Printer\\field\\record) && under != 0
""", """                if: field = Printer\\field\\group && under = 2
                    return: slot
                if: (field = Printer\\field\\declaration || field = Printer\\field\\record) && (under = 1 || under = 3)
""")
once("""                if: field = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label "\\\\") = 0 && Printer\\arena_name_word\\equals(arena label "return") = 0
                    below := (cast: (int) (Operations\\list_name_to_ref_sign\\row(state\\ops label) != 0))
""", """                if: field = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label "\\\\") = 0
                    below := 2
                    if: Printer\\arena_name_word\\equals(arena label "@") = 0 && (Operations\\list_name_to_ref_sign\\row(state\\ops label) != 0 || Printer\\arena_name_word\\equals(arena label "return") != 0 || Printer\\arena_name_word\\equals(arena label "cast") != 0)
                        below := 1
                        if: under >= 2
                            below := 3
                    if: Printer\\arena_name_word\\equals(arena label ":=") != 0
                        below := 1
                        if: under = 2
                            below := 2
                        if: under = 3
                            below := 3
""")
once("""                    got :@@ Walk\\state_slot_under_to_ref_ref\\rewritten(state cells + at below found count)
""", """                    here :int below
                    if: field = Printer\\field\\declaration && at = 2U && under != 2
                        here := 1
                        if: under = 3
                            here := 3
                    got :@@ Walk\\state_slot_under_to_ref_ref\\rewritten(state cells + at here found count)
""")
once("""                    condition :@@ Walk\\state_slot_under_to_ref_ref\\rewritten(state cells 0 found count)
""", """                    state\\lift_repeats := (cast: (int) (Printer\\arena_name_word\\equals(arena label "while") != 0))
                    condition :@@ Walk\\state_slot_under_to_ref_ref\\rewritten(state cells 1 found count)
                    state\\lift_repeats := 0
""")

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)

q = pathlib.Path(sys.argv[1]) / "layout.lm2"
u = open(q, newline="").read()
line = "            lift_used :size_t"
assert u.count(line) == 1, u.count(line)
end = u.index("\n", u.index(line)) + 1
u = u[:end] + "            lift_repeats :int" + ("\r\n" if "\r\n" in u else "\n") + u[end:]
open(q, "w", newline="").write(u)
