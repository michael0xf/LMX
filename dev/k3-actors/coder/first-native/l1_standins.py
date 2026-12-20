"""A probe, not a gate: STAND-INS for the forms that the walk miswrote or the L1 writers refuse in a copy of the methods of the unit, so
that the flat probe (tests/flat_unit_probe.lm2) goes past them and says what else is refused in the real unit: one translation of the
native, then a run of seconds on each copy. The stand-ins are never run and never touch the kernel.

    sys\\alignof(T)                 -> 8U                     (L1EmitExpr `sys_path`: the sys forms are read by the binding's log,
                                                               and the flat route has none)
    sys\\changeParent(a, b)         -> <the free>(0)
    sys\\compile(arena, entries)    -> 0
    a statement that is a bare number alone (the walk wrote the value of a place of a group of constants in place of a whole call
    whose actual names that place: 16 lines in the unit of the seventh run)  -> <the free>(0)
    a compound assignment `x += e` as a statement (19 in that unit; L1EmitStmt writes `:=` alone)  -> x := x + e
    (no brackets around e: a call in brackets after an operator is refused too, and that refusal would be the probe's own)
    the target of an assignment that is an index after a cast, `((cast: (T) p))[i] := v`  -> p[i] := v
    a local declared or assigned with a literal of char or string type, `closing :char ')'`, `suffix := "ULL"` (23 in that unit;
    L1EmitStmt gives a local's literal value to literal_text, which writes decimal integers alone)  -> 0
    the target of an assignment that is a dereference of an element followed by a step, `(@(state\\jobs[i]))\\at := 1U`
    (L1EmitExpr `deref_step`; the same form as a value is written)  -> <the free>(0)
    an index after a cast as the value of an assignment or of a declaration, `blocks[d] := ((cast: (@size_t) axes[d]))[0]`
    (written after `return:`, refused there)  -> the index goes inside the cast's brackets
    an index of an index as the value of an assignment, `buffer[made] := text[0][i]` (the same form in a condition and as an actual
    of a call is written)  -> 0
    the method Printer\\state_column\\fresh, whose first declaration `at :size_t state\\used` is refused while two other methods of
    the unit are named `fresh` too (under a name of its own it is written)  -> `fresh_x:` for that head alone

The trailing comma of a line STAYS: the walk writes the statements of a block as one list parted by commas on several lines, and a comma
left out changes what the parser reads (a refusal that was the probe's own: 20 December, `sign := ']',` in Reader\\…\\bracketed).

Usage: python l1_standins.py <methods.l1 to change, in place>
"""
from __future__ import annotations

from pathlib import Path
import re
import sys

ALIGNOF = re.compile(r"sys\\alignof\(([^()]*)\)")
CHANGE_PARENT = re.compile(r"^(\s*)sys\\changeParent\(.*\),?\s*$")
COMPILE = re.compile(r"sys\\compile\(([^()]*)\)")
BARE_NUMBER = re.compile(r"^(\s+)([0-9]+)U?,?$")
COMPOUND = re.compile(r"^(\s+)([^:]+?)\s*([+*/%-])=\s*(.+?)(,?)$")
CAST_THEN_INDEX = re.compile(r"\(\(cast: \(([^()]*)\) ([^()]*)\)\)\[")
LOCAL_STRING_DECL = re.compile(r"^(\s+[A-Za-z_][A-Za-z0-9_]*\s+:[^=]*?\s)(\".*\"|'(?:\\.|[^'])*')(\s*,?)$")
LOCAL_STRING_ASSIGN = re.compile(r"^(\s+[A-Za-z_][A-Za-z0-9_]*\s*:=\s*)(\".*\"|'(?:\\.|[^'])*')(\s*,?)$")
# the target of an assignment that is a dereference of an element followed by a step: `(@(state\jobs[i]))\at := 1U`
DEREF_STEP_TARGET = re.compile(r"^(\s*)\(@\(.*\)\)\\[A-Za-z_0-9]+ := (.*)$")
# a dereference of an element followed by two steps, anywhere: `(@(walk\\words[i]))\\bound\\target`
DEREF_TWO_STEPS = re.compile(r"\(@\(([^()]*)\)\)\\[A-Za-z_0-9]+\\[A-Za-z_0-9]+")
# a method calls a method of its own name in another group and passes a local named as a formal of the callee: the one place of
# the unit (Arena\\head_to_size_t\\pages calls Arena\\chunk_to_size_t\\pages with its local `chunk`): the actual takes another name
SAME_NAME_CALL = re.compile(r"(l_Arena_chunk_to_size_t_pages_[0-9a-f]+\()chunk\)")
# a string literal whose last character is a dereference mark, as an actual of a call: `intern(arena, "var@", 4U)`
# (L1EmitExpr `deref_call`: the literal is read as a word that carries the mark; `"var++"` and `"@"` are written)
AT_LITERAL = re.compile(r'"([^"\n]*)@"')
# the method Printer\\state_column\\fresh, told by its head and the declaration that follows it: with that name (two other methods of
# the unit are named `fresh`) its first declaration, a path through a formal as its value, is refused; under a name of its own it is
# written (20 December). The other two keep their names: a name they share is no refusal by itself
FRESH_METHOD = re.compile(r"^(\s+)fresh:$")
# the value of an assignment or of a declaration that is an index of an index, `buffer[made] := text[0][i]` (the same form in a
# condition and as an actual of a call is written)
DOUBLE_INDEX_VALUE = re.compile(r"^(\s+.*?) := [A-Za-z_][A-Za-z_0-9]*(\[[^\]]*\]){2}(\s*,?)$")
FRESH_FIRST = "at :size_t state"
FREE = re.compile(r"\b(l_Memory_address_free_[0-9a-f]+)\(")
MARK = 900000000


def target_without_cast(line: str) -> str:
    """The target of an assignment `((cast: (T) p))[i] := v` loses its cast: `p[i] := v` (the statement printer writes an assignment
    to a name, a path or their index, and the expression printer refuses the `[` after the closed cast). The values are left as they
    are: `((cast: (T) x))[0]` as a value is written."""
    head, sep, tail = line.partition(":=")
    if not sep or "))[" not in head:
        return line
    return CAST_THEN_INDEX.sub(r"\2[", head) + sep + tail


def index_into_cast(line: str) -> str:
    """`((cast: (T) X))[i]` -> `((cast: (T) X)[i])` wherever the form is left: the index goes inside the cast's brackets."""
    if "))[" not in line:
        return line
    out, at = [], 0
    while at < len(line):
        if line.startswith("))[", at):
            out.append(")[")
            depth, look = 1, at + 3
            while look < len(line) and depth:
                depth += line[look] == "["
                depth -= line[look] == "]"
                look += 1
            out.append(line[at + 3:look])
            if depth == 0:
                out.append(")")
            at = look
        else:
            out.append(line[at])
            at += 1
    return "".join(out)


RULES = {"sys": ("sys\\alignof", "sys\\changeParent", "sys\\compile"), "bare": ("a bare number for a call",),
         "compound": ("a compound assignment",), "casttarget": ("the index after a cast in a target",),
         "castvalue": ("an index after a cast as a value",), "doubleindex": ("an index of an index as the value of an assignment",),
         "literal": ("a literal as a local's value",), "deref": ("a dereference and a step as a target",),
         "dereftwo": ("a dereference and two steps",), "fresh": ("Printer\\state_column\\fresh named fresh_x",),
         "samename": ("a call of a same-named method with a local named as its formal",),
         "atliteral": ("a string literal that ends with a dereference mark",)}


def main() -> int:
    path = Path(sys.argv[1])
    # the second argument names the stand-ins to put (short names of RULES, parted by commas); without it every one is put. To read
    # the list of a tree in its order: put the first, run, put the next, run again
    wanted = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else set(RULES)
    on = {key: key in wanted for key in RULES}
    # the sys operations one by one: `alignof`, `changeparent`, `compile` name them apart; `sys` or nothing names all three
    fine = wanted & {"alignof", "changeparent", "compile"}
    parts = fine if fine else ({"sys"} if ("sys" in wanted or len(sys.argv) <= 2) else set())
    on["sys"] = bool(parts)
    # the numbers that stand for the literals of the strings (L1_STRING_MARK in the environment asks for them)
    import os
    marking = bool(os.environ.get("L1_STRING_MARK"))
    marks: list[str] = []
    lines = path.read_text(encoding="utf-8").split("\n")
    free = next((found.group(1) for line in lines for found in [FREE.search(line)] if found), "l_Memory_address_free_a863ee05f93967a4")
    counts: dict[str, int] = {}

    def count(key: str, before: str, after: str) -> None:
        counts[key] = counts.get(key, 0) + (before != after)

    out = []
    for index, line in enumerate(lines):
        changed = line
        if on["sys"]:
            if "alignof" in parts or "sys" in parts:
                before, changed = changed, ALIGNOF.sub("8U", changed)
                count("sys\\alignof", before, changed)
            found = CHANGE_PARENT.match(changed)
            if found and ("changeparent" in parts or "sys" in parts):
                before, changed = changed, "%s%s(0)%s" % (found.group(1), free, "," if changed.rstrip().endswith(",") else "")
                count("sys\\changeParent", before, changed)
            if "compile" in parts or "sys" in parts:
                before, changed = changed, COMPILE.sub("0", changed)
                count("sys\\compile", before, changed)
        if on["bare"]:
            bare = BARE_NUMBER.match(changed)
            if bare:
                before, changed = changed, "%s%s(0)%s" % (bare.group(1), free, "," if changed.rstrip().endswith(",") else "")
                count("a bare number for a call", before, changed)
        if on["compound"]:
            compound = COMPOUND.match(changed)
            if compound:
                before, changed = changed, "%s%s := %s %s %s%s" % (
                    compound.group(1), compound.group(2), compound.group(2), compound.group(3), compound.group(4), compound.group(5))
                count("a compound assignment", before, changed)
        if on["casttarget"]:
            before, changed = changed, target_without_cast(changed)
            count("the index after a cast in a target", before, changed)
        if on["castvalue"]:
            before, changed = changed, index_into_cast(changed)
            count("an index after a cast as a value", before, changed)
        if on["doubleindex"]:
            before, changed = changed, DOUBLE_INDEX_VALUE.sub(r"\1 := 0\3", changed)
            count("an index of an index as the value of an assignment", before, changed)
        if on["literal"]:
            # with the value of the environment L1_STRING_MARK each literal takes a number of its own (900000001, 900000002, …) in the
            # place of 0, and the literal is written beside its number to <the text>.strings: the C then shows where each string
            # belongs (patch_product.py puts the true literal back into the C)
            if marking:
                def marked(match: "re.Match[str]") -> str:
                    marks.append(match.group(2))
                    return "%s%d%s" % (match.group(1), MARK + len(marks), match.group(3))
                before, changed = changed, LOCAL_STRING_DECL.sub(marked, changed)
                before, changed = changed, LOCAL_STRING_ASSIGN.sub(marked, changed)
            else:
                before, changed = changed, LOCAL_STRING_DECL.sub(r"\g<1>0\3", changed)
                before, changed = changed, LOCAL_STRING_ASSIGN.sub(r"\g<1>0\3", changed)
            count("a literal as a local's value", before, changed)
        if on["deref"]:
            deref = DEREF_STEP_TARGET.match(changed)
            if deref:
                before, changed = changed, "%s%s(0)%s" % (deref.group(1), free, "," if changed.rstrip().endswith(",") else "")
                count("a dereference and a step as a target", before, changed)
        if on["dereftwo"]:
            before, changed = changed, DEREF_TWO_STEPS.sub("0", changed)
            count("a dereference and two steps", before, changed)
        if on["samename"]:
            before, changed = changed, SAME_NAME_CALL.sub(r"\1head)", changed)
            count("a call of a same-named method with a local named as its formal", before, changed)
        if on["atliteral"]:
            before, changed = changed, AT_LITERAL.sub(r'"\1"', changed)
            count("a string literal that ends with a dereference mark", before, changed)
        if on["fresh"] and FRESH_METHOD.match(changed) and index + 1 < len(lines) and lines[index + 1].strip().startswith(FRESH_FIRST):
            before, changed = changed, FRESH_METHOD.sub(r"\1fresh_x:", changed)
            count("Printer\\state_column\\fresh named fresh_x", before, changed)
        out.append(changed)
    path.write_text("\n".join(out), encoding="utf-8", newline="\n")
    if marking:
        Path(str(path) + ".strings").write_text(
            "".join("%d\t%s\n" % (MARK + number, literal) for number, literal in enumerate(marks, 1)), encoding="utf-8", newline="\n")
        print("the literals by their numbers: %d, in %s.strings" % (len(marks), path))
    left = sum(line.count("sys\\") for line in out)
    print("stand-ins put (%s): %s; %d `sys\\` left; the free called is %s"
          % (",".join(sorted(wanted)) or "none", ", ".join("%s on %d lines" % (key, value) for key, value in counts.items()), left, free))
    return 0 if left == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
