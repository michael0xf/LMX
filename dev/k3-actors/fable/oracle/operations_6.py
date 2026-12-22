# Portion 6 of ORACLE-OPERATIONS: the 21 records of the set that were «not compared» on main ba073d43e (helper's list
# of 22 December). By hand, from the source and the sentences; the Reader's output in helper's file was not read.
import sys; sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
recs = reference()
E = {}; WHY = {}
def put(n, tree, why): E[n] = tree; WHY[n] = why
def sign(n, s, nth=1, code=207):
    l, c = col(source(recs, n), s, nth); return REF(code, l, c)
a, b, c, i, j, x = (A(t) for t in "abcijx")
N = lambda t: A(str(t)); CO = A(":")
PERCENT = "the sources are of the former spelling of a disabled form; «`%`» is the remainder sign today (semantics :527) and disabling is `#` (grammar :630; the author, 21 December: these fixtures are outdated). A binary sign with no separator on its right is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused. The record no longer tests what its name says"
for n in (857, 858, 859, 860, 861, 862, 863): put(n, sign(n, "%"), PERCENT)
GLUED = "«`a-b` and `x:=5` are errors» (grammar :741); the place is the sign, as in the accepted sign_* records. A refused line refuses its source"
put(880, sign(880, "+"), GLUED + "; the two valid lines after it need a record of their own")
put(881, sign(881, "+"), GLUED)
put(234, S(F("x", F("var[]", F("a[", i), j))), "«Successive suffixes index each result in turn» (grammar :992): the second index is the operation `var[]` over the first indexed item and its own expression (the accepted index_chained_word, `m[i][j]`)")
put(328, S(F("y", F("x[", S(a), CO, b))), "in a slice a colon separates (grammar :1010); only a colon right after a NAME heads a Frame (:1006), so after the closing bracket of the group it is an atom (the lead's ruling of 22 December)")
put(414, S(F("x[", S(F(":=", a, b)), CO, c)), "as record 328; the group has its ordinary context and holds the assignment as an operation (docs/spec/TERNARY_AND_SLICES.en.md :41)")
put(877, S(F("calc", F("value", S(N(3)))), F("end", A("calc"))), "a bounded form goes on over its lines and the line break is a separator of the sign (grammar :730); `1 + 2` is known and folded (docs/spec/CORE.md :355); the group keeps its boundary (grammar :721); `end` is an ordinary field (:510)")
put(899, S(F("calc", A("v"), N(6)), F("end", A("calc"))), "`v` and a group are two fields; in the group `1`, a line `+` and `1` are one addition, 2; the line `* 3` at the level of `v` begins with a binary sign and continues the expression before it (grammar :424, :730), its left operand the group; both operands are known, so the product is folded: «In `f() + (2 + 2)` the remaining addition uses the call result and `4`» (docs/spec/CORE.md :355). D for the fold through the group")
put(900, S(F("call", F("int", a, b), F("ret", A("int"))), A("value"), S(N(2))), "the lines with the level mark give the fields of the bracket opened above them; `int: a b` is a declaration of two names by its TYPE and `ret: int` a short form; a blank line ends the fragment and adds nothing; `value` and the group are two fields, and the group holds `1 + 1` folded")
def parts_tokens(n):
    lines = source(recs, n).split("\n")
    spell = lambda k: lines[k].split(": ", 1)[1]
    return S(F("x", A(spell(0))), F("y", AM(spell(1), (2, [a]))), F("c", AM(spell(2), (3, [A("d")]))), F("d", A(spell(3))),
             F("e", A(spell(4))), F("f", A(spell(5))), F("g", A('"py ( ) [ ] string"')), F("longText", A(spell(7))),
             F("name", A(spell(8))), F("h", S(a, b)))
for n in (429, 430): put(n, parts_tokens(n), "ten short forms. The head of `longText: …` is the whole word (grammar :146, «The parser preserves it whole»): the reference's `long` is no head of this source. An exact name keeps its backticks (:175); a string is one value with its marks kept inside it (2.8.3; the layout of `MIX at N` is that of the accepted string_mark_* records); the triple-quoted string is printed by its value. D for the print of `g`")
MIXWORD = "a Mix mark inside a word is cut out of the word and anchored to a position inside the atom (the author, 20 December; READER-FORMS V9); the base graph is that of the word without it. I wrote no line for the mark: the dump's line for a mark inside a WORD is the test's own and the reference has none. D"
put(973, S(F("\\", a, A("bc"))), MIXWORD + "; a path is one Structure headed `\\` (grammar :1083)")
put(1083, S(F(":=", x, N(12))), MIXWORD + "; the assignment is an operation")
put(1087, S(F("\\", A("Platform"), A("name"), A("environment"))), MIXWORD + "; a path of three steps (the accepted op_path_three)")
put(1089, S(F("@", F("for", x))), "a Mix mark inside a word is cut out of the word (READER-FORMS V9), so the text is `@for: x`. «Attached calls and indices bind before prefix `@`» (grammar :745), and a short form is a call written otherwise (:987): `@` over the Frame `for` with `x`. A head `@T` is a TYPE head only where T is a TYPE, and nothing in this source makes `for` one. Corrected after helper's run of 22 December: I had the fused head `@for`, against my own section 8 of READER-FORMS; the Reader is right")
