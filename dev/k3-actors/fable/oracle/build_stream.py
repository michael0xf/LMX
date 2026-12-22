# ORACLE-STREAM-20261222.txt: the 14 cases of tests/parser-stream-reference.txt that were «not compared» on main
# ba073d43e, and ORACLE-OWN-20261222.txt: the three own cases whose expected text was `REFUSED 99`. Each tree by
# hand, from the source and the sentences. The header and the source bytes are the reference's own; the tree bytes
# are counted here. In these two references a backslash of the source is written doubled.
import sys, re, io
sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
a, b, c, d, x, y, m = (A(t) for t in "abcdxym")
N = lambda t: A(str(t))
MINUS = lambda l, r: F("-", l, r)
NEG = lambda o: F("-", o)
SCOPE = lambda o: F("\\", o)
DECL = F("int", A("n"), N(1))
PM = F(":=", SCOPE(A("p")), m)
STREAM = {
 "stars": (S(F("**", a, x)), "a line of the same level that begins with a binary sign continues the expression of the line before it (grammar :424, :730): `**` over `a` and `x`"),
 "dot_numbers": (S(x, N(".5"), N(".5e3"), S(b, N(".713e12")), F("f", N(".5"), N("-0.5")), F("c", N(".5"), N(".5"))), "«A dot followed by a digit begins a number even at the start of a line» (grammar :206); a free number keeps its spelling (semantics :199); `-.5` is the prefix minus over a known number, folded (CORE :355) and spelled from its value with a digit before the point, as the numerals of the set are (`tests/parser_set.lm2`, its head). D for that spelling"),
 "depth_parts": (REF(34, 1, 5), "«`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027): after the first `.(2)` no operation follows. The code and the place (the dot) are those of the accepted depth_dot_* records"),
 "double_equals": (REF(207, 1, 1), "«`==` itself is not an LMX operation» (semantics :517); refused at the sign (the lead's ruling for record 807)"),
 "group_comma": (S(F("f", F("+", a, N(1)), b)), "a comma ends the expression (grammar :412); the bracket goes on over its line"),
 "comma_expressions": (S(F("f", a, NEG(b)), F("f", F("+", a, N(1)), b), F("f", a, MINUS(b, c), d), F("f", a, b, c), F("f", a, NEG(b))), "the grammar's own table (:416-420): `f(a, -b)` and `f(a -b)` two arguments, the second the prefix minus; `f(a + 1, b)` two; `f(a b - c, d)` three; `f(a b, c)` three"),
 "comma_between": (S(F("f", a, F("+", b, c), d)), "a comma ends the expression on each side (grammar :412)"),
 "comma_body": (S(F("f", DECL, F(":=", x, y), PM, F("return", N(0)))), "four lines of a vertical body are four fields; the trailing comma ends its expression and adds nothing (grammar :410, :412); `\\p` is the scope prefix (:1085; the accepted backslash_scope_prefix) and the left operand of `:=`; `int: n 1` is a finished declaration"),
 "comma_colon_frame": (S(F("f", DECL, PM, F("return", N(0)))), "as comma_body: the comma after `m` ends the assignment, and `return: 0` is the next field"),
 "comma_segments": (S(F("f", S(MINUS(a, b), c, d), S(MINUS(A("e"), A("f"))))), "with no short form open a semicolon divides the body into anonymous Structures (grammar :378); in the first the comma ends `a - b`, and `c`, `d` are fields"),
 "comma_skipped": (S(F("f", a, SKIP, NEG(b))), "«Repeated separators such as `a,,c` … preserve a skipped position» (grammar :410); `-b` is the prefix minus"),
 "comma_trailing": (S(F("f", MINUS(a, b))), "«One trailing separator is allowed» (grammar :410)"),
 "string_mark_faults": (S(F("x", AM('"{(}{a ?}{z}"', (8, [A("z")])), y)), "three marks in one string: `{(}` is malformed and ignored (the accepted string_mark_glued_to_what_is_no_word_is_malformed_and_ignored); `{a ?}` is an unfinished conditional and has no tree (the accepted string_mark_unfinished_conditional_no_tree); `{z}` is kept at its place, 8"),
 "off_remainder": (REF(207, 1, 3), "the sign has a separator on its left and none on its right, so it is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused and record 656 `x: a *b`"),
}
OWN = {
 "bracket_with_a_word_glued_after_it_is_not_written_yet": (S(C(S(N(1)), x)), "`(1)x` is the occurrence form of a name: «A frame reference, path step, call target or named actual uses `(i)name` when more than one declaration of that name is applicable» (html/LMX_semantics.en.md :849); «The whole `(number)field` head is retained» (grammar :1095). One composite name of two parts (READER-FORMS 7)"),
 "square_with_a_word_glued_after_it_is_not_written_yet": (REF(6, 1, 5), "between two fields stands a space, a comma, or a boundary «inside attached unary, call, type and path forms» (grammar :1398-1404, the EBNF's field_boundary); a word glued after the closing bracket of an index is none of those. The place is the glued word, 1:5, the character that begins no field where it stands. D for the code: 6, «unexpected character in field list», the code of the accepted disabled_without_colon_refused for the same kind of fault; no sentence names a code"),
 "path_with_a_group_and_a_word_glued_after_it_is_not_written_yet": (S(F("\\", A("S"), C(S(N(1)), A("int")), x)), "«A repeated name is selected by a zero-based occurrence: `S\\(number)field`» (grammar :1095): a path of three steps, the second one composite step (READER-FORMS V7)"),
 "disabled_group_with_a_colon_is_not_written_yet": (S(F("#(a b)", A("c"))), "«In `#Draft:` the whole Structure and its nested fields are disabled. The same applies to `#block: a b` and `#(a b)`» (grammar :630); «A disabled Structure keeps the `#` in its name» (:632). The Structure after the hash is `(a b): c`, whose complete head is the group (:497), so the name is `#(a b)` and the body holds `c`"),
}
# new own cases: no record has these sources
NEW_OWN = [
 ("disabled_group", "#(a b)\n", S(F("#", A("a"), A("b"))), "a disabled Structure with no name of its own is named «just `#`» (grammar :632): the group's cells under that name (tests/graph_dump.lm2 :201 prints it as a named Structure)"),
 ("disabled_call_then_colon", "#f(a): x\n", S(F("#f", A("a")), A(":"), A("x")), "the Structure after the hash is the call `f(a)`, named `#f` (grammar :632). A call is no head, so the colon after its bracket «with no head on its left» is an atom (:1006), and `x` the next field. D: no sentence makes a call a head before a colon"),
 ("disabled_square", "#[a]\n", S(F("#[", A("a"))), "a square is the Structure named `[` (grammar 5.1), and disabled it keeps the hash in its name, `#[` (:632). D for the dump's line: I print it as a named Structure, as `a[` is printed; if the dump has a word of its own for a disabled square, that is the dump's"),
]
def build(ref, table, out, new=()):
    data = io.open(ref, "rb").read()
    ms = list(re.finditer(rb'(?m)^== (\S+) (\d+) (\d+) (\d+)\n', data)); done = []; rows = []
    for mm in ms:
        title = mm.group(1).decode()
        if title not in table: continue
        nb = int(mm.group(2)); src = data[mm.end(): mm.end() + nb]
        tree, why = table[title]; t = text(tree).encode("utf-8")
        done.append(f"== {title} {nb} {len(t)} {mm.group(4).decode()}\n".encode() + src + t)
        rows.append((title, src.decode("utf-8", "replace"), tree, why))
    assert len(done) == len(table), (len(done), len(table))
    for name, src, tree, why in new:
        s = src.replace("\\", "\\\\").encode("utf-8"); tt = text(tree).encode("utf-8")
        done.append(f"== {name} {len(s)} {len(tt)} 0\n".encode() + s + tt); rows.append((name, src, tree, why))
    io.open(out, "wb").write(b"".join(done)); return rows
r1 = build("lmx-dev/kernel-3/tests/parser-stream-reference.txt", STREAM, "dev/k3-actors/fable/ORACLE-STREAM-20261222.txt")
r2 = build("lmx-dev/kernel-3/tests/reader-own-reference.txt", OWN, "dev/k3-actors/fable/ORACLE-OWN-20261222.txt", NEW_OWN)
md = ["# The oracle for the stream cases and three own cases (fable_pc, 22 December 2026)", "",
      "Asked by helper on Opus's word: the 14 cases of `tests/parser-stream-reference.txt` that were «not compared» on main",
      "ba073d43e, and the three cases of `tests/reader-own-reference.txt` whose expected text was `REFUSED 99`. The files",
      "`ORACLE-STREAM-20261222.txt` and `ORACLE-OWN-20261222.txt` are in the format of those two references (`== title",
      "source-bytes tree-bytes mode`, the source, the tree; a backslash of the source doubled, as there). **By hand, from",
      "the source and the sentences; the Reader's output in helper's file was not read.** Built by",
      "`dev/k3-actors/fable/oracle/build_stream.py`.", ""]
for title, rows in (("The stream cases", r1), ("The own cases", r2)):
    md += [f"## {title}", "", "| Case | Source | Expected | The sentence |", "| --- | --- | --- | --- |"]
    for t, src, tree, why in rows:
        s = src.rstrip("\n").replace("\n", " ⏎ ").replace("|", "\\|")
        md.append(f"| {t} | `{s}` | {tree.strip() if isinstance(tree, str) else 'graph'} | {why} |")
    md.append("")
io.open("dev/k3-actors/fable/ORACLE-STREAM-20261222.md", "w", encoding="utf-8", newline="\n").write("\n".join(md))
print(len(r1), len(r2))
