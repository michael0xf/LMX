# Portion 3 of ORACLE-OPERATIONS: squares, lines that begin or end with a sign, `.:` glued, the doors,
# the depth modifier in its plain layouts and the longer sources. By hand, from the source and the sentences.
import sys; sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
recs = reference()
E = {}; WHY = {}
def put(n, tree, why): E[n] = tree; WHY[n] = why
def sign(n, s, nth=1, code=207):
    l, c = col(source(recs, n), s, nth); return REF(code, l, c)
a, b, c, x, y, m = (A(t) for t in "abcxym")
N = lambda t: A(str(t))
BIN = "a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705)"
GLUED = "«`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records"
SQUARE = "in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph)"
UNMATCHED = "«Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the Reader's code of the case, at the sign that lacks its part (the lead, 22 December)"
OMIT = "an omitted side of a sign that has a binary form is a skipped position (semantics :3524)"
LINE = "the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730)"
LINESTART = LINE + ". D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it"
DOTCOLON = "«Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2)"
DEPTH = "«`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027); the modified sign keeps the row of its sign (semantics :536); not folded where a modifier stands (READER-FORMS V1)"
DOT = lambda depth, op: F(".", S(depth), op)
PLUS = lambda l, r: F("+", l, r)
N0 = F("int", A("n"), N(0))
PM = F(":=", F("var@", A("p")), m)

# squares
put(274, S(F("r", F("values[", A("::"), N(2)))), SQUARE + "; in an index «`::` supplies two slice separators» (TERNARY :41) and is one atom (grammar :743, the accepted colon_09_slice_double_colon_folded). The reference has this tree already")
put(277, sign(277, "?", 2, 201), SQUARE + ": the question inside the square has no colon in its own region (TERNARY :28, «Nested bounded forms … have their own level»). " + UNMATCHED)
put(278, sign(278, ":", 2, 204), SQUARE + ": the first colon pairs with the question, and the second arm is absent before the next colon. " + UNMATCHED)
put(279, sign(279, "?", 1, 201), SQUARE + ": `::` is one sign there, the slice separators, and no single colon is left for the question. D. " + UNMATCHED)
put(791, sign(791, "?"), SQUARE + ", the spacing rule with them: the question mark is glued")
# the lines decided by the lead
put(255, sign(255, "->"), "«Binary `::` and `->` require spaces» (grammar :762)")
put(807, sign(807, "=="), "«`==` itself is not an LMX operation, and the translator refuses it» (semantics :517); refused at the sign (the lead, 22 December)")
put(415, S(S(a, b, c), F("=", A(":"), F("f"))), "a colon with a space before it has no head and is an atom (grammar :1006); `=` is the comparison of the atom and the call. The record's name says refused; no sentence does")
put(752, S(a, F("+", A("."), b)), "a dot standing alone is an atom (grammar :433); the plus takes one operand on each side (:419)")
# a line that begins or ends with a sign
for n in (740, 742, 743): put(n, S(F("x", PLUS(SKIP, a))), OMIT + "; the line is the first of the body, so nothing stands on the sign's left")
put(741, S(F("x", F("+", a))), "a prefix operation adjoins its operand (grammar :730)")
for n in (744, 746, 747): put(n, S(F("x", PLUS(a, b))), LINE + "; trailing spaces change nothing")
put(745, sign(745, "+"), GLUED)
for n in (748, 749, 750): put(n, S(F("x", PLUS(a, SKIP))), LINESTART + "; nothing follows the sign, " + OMIT)
put(946, S(N(6)), LINESTART + "; `1 + 2 + 3` is known and folded (docs/spec/CORE.md :355)")
put(948, S(PLUS(F("f", a), N(3))), LINESTART)
put(950, S(PLUS(F("f", a), N(3))), LINESTART + "; the line break closes the short form, and the Frame `f` is the left operand")
put(952, S(F("f", a), PLUS(SKIP, N(3))), "a semicolon closes the short form and, as a delimiter, ends the expression (semantics :536, «commas and semicolons follow the grammar rules»); the sign after it has nothing on its left. D. " + OMIT)
put(1097, S(F(":=", x, F("-", F("f", a), y))), LINESTART + "; the subtraction is stronger than the assignment (semantics :527, :534)")
put(1099, S(F(":=", x, F("f", a)), F("-", SKIP, y)), "as record 952: the semicolon ends the expression. D")
put(282, S(F("r", S(F("?:", A("flag"), N(1), N(2))))), "a bounded form goes on over its lines (the accepted bracket_closes_on_deeper_line: the first deeper line gives fields of the group); the colon on it pairs with the question (grammar :779). D")
# `.:` glued
for n in (387, 388, 729, 730, 731, 732, 459, 460, 477): put(n, sign(n, ".:"), DOTCOLON)
# the doors
for n in (466, 467, 480): put(n, OPENCODE, "«One dot between an initial identifier and its first member» (grammar :1091): a dot with a space after it joins nothing, and a dot before a word that no name precedes is no member (READER-FORMS R3). The code and the place are open")
for n in (454, 473): put(n, S(F("x", F("`py.abs`", N(-7))), F("z", F("py", N(1)))), "an exact name keeps its backticks and heads the call (grammar :175, :741); `-7` is a known number (CORE :355)")
# declarations beside the assignment
put(1018, S(x, N0, PM), "a comma ends the expression `x` (grammar :412); then the finished declaration, then `:=` over `var@(p)` and `m`")
put(1100, S(N0, PM, F(":=", A("q"), N(1))), "one trailing separator is allowed (grammar :410); three fields")
# the depth modifier
D2 = DOT(N(2), PLUS(DOT(N(3), PLUS(N(1), N(2))), N(3)))
put(384, S(F("x", D2)), DEPTH + "; additions group from the left (semantics :527)")
put(583, S(F("x", D2)), "as record 384")
put(582, S(F("x", D2)), "as record 384: «the first number in `1.(2)+3` is `1`» (grammar :206), so behind a depth group the glued sign is the author's own spelling")
put(419, S(F("x", DOT(N(0), PLUS(a, b)), S(c))), DEPTH + "; the deeper line is a separate Structure field (grammar :347)")
put(418, S(F("x", DOT(N(2), PLUS(a, b)))), DEPTH + "; the depth expression `1 + 1` goes on over the line (" + LINE + ") and is folded to 2. D")
for n in (491, 492, 510, 511): put(n, S(F("int", A("f"), N(0)), S(DOT(N(3), PLUS(a, N(2)))), F("return", A("f"))), DEPTH + "; the deeper line gives fields of the group (the accepted bracket_closes_on_deeper_line) and continues its expression. D")
# longer sources
put(33, S(S(N(4)), S(A("f")), S(), F("return", N(0))), "three groups and a return; a line of the group's level gives its fields; `2 + 2` is folded (CORE :355)")
put(53, S(F("D", S(F("Loop", F("int", x, N(4))), F("until", F(">", A("n"), N(3))), F("int", A("z"), N(3))))), BIN + "; `until` stays at its written level (grammar :593); the group is the one field of `D`")
put(266, sign(266, ".:", 2), "line 1 is valid (`.:` spaced, grammar :743, :1146); line 2 glues the sign. " + DOTCOLON + ". A source with a refused line is refused whole; the valid forms beside it need records of their own")
put(269, sign(269, "?"), "the first line glues the conditional: «A separate colon divides the alternatives» (grammar :779). Refused at the question mark; the seven valid lines after it need records of their own")
put(295, S(F("items", A(":"), C(SQ(N(5)), A("T"))),
           F("r", F("T[", N(5))),
           F("r", F("\\", A("S"), C(S(N(5)), A("name")))),
           F("T[5]", A("args")),
           F(":=", F("T[", N(5)), A("value"))),
    "five lines: a declaration kept as written with a glued TYPE as one value (READER-FORMS 7; no `T` is declared); an index; the occurrence selector as one step (grammar :1095, V7); an indexed head before a colon (:343, :345, V5); `:=` over the index and the word")
