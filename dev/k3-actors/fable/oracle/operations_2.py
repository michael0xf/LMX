# Portion 2 of ORACLE-OPERATIONS: the spacing families, the prefix and postfix signs, the `p@ := m` family,
# the conditional's refusals and the dotted abbreviations. By hand, from the source and the sentences.
import sys; sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
recs = reference()
E = {}; WHY = {}
def put(n, tree, why): E[n] = tree; WHY[n] = why
def sign(n, s, nth=1, code=207):
    l, c = col(source(recs, n), s, nth); return REF(code, l, c)
a, b, c, x, y, m, i = (A(t) for t in "abcxymi")
BIN = "a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705)"
GLUED = "«`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records"
NOPREFIX = GLUED + "; the sign has no prefix form (semantics :525), so it is no unary operation either"
PREFIX = "«`1 +2` contains a separate `1` and unary `+2`, not addition» (grammar :741): two fields, the second the prefix operation"
UNMATCHED = "«Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surplus colon); the place is the sign that lacks its part (the lead, 22 December)"
CONDGLUED = "«A separate colon divides the alternatives» (grammar :779), and the question is a sign between two operands (:730): glued, it is refused at the question mark (READER-FORMS R4)"
NOABBR = "«There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1)"
DEREF = "«attached postfix `x@` dereferences» (grammar :152), head `var@` (:743); the assignment takes it as its left operand (the accepted op_dereference_assign)"
N0 = F("int", A("n"), A("0"))
PM = F(":=", F("var@", A("p")), m)

put(645, S(F("x", F("+", a, b))), BIN)
put(646, sign(646, "+"), GLUED)
put(647, sign(647, "+"), GLUED + " (glued on the left; a prefix sign would adjoin its operand, and a space follows)")
put(648, S(F("x", a, F("+", b))), PREFIX)
put(649, S(F("x", F("+", a, b))), BIN + "; more spaces are the same separator")
put(650, S(F("x", F("&&", a, b))), BIN)
put(651, sign(651, "&&"), GLUED)
put(652, sign(652, "&&"), GLUED)
put(653, sign(653, "&&"), NOPREFIX)
put(654, S(F("x", F("*", a, b))), BIN)
put(655, sign(655, "*"), GLUED)
put(656, sign(656, "*"), NOPREFIX)
put(788, sign(788, "?"), CONDGLUED)
put(789, sign(789, "?", 1, 201), "«In `flag ? a: b` the form `a: b` is now a Frame headed by `a`. The question mark has no partner, so the conditional expression is incomplete» (grammar :781). " + UNMATCHED)
put(790, sign(790, "?"), CONDGLUED)
put(792, sign(792, "?"), CONDGLUED)
put(793, sign(793, ":", 3, 205), "a surplus colon. " + UNMATCHED)
put(794, S(A("1"), A("2")), PREFIX + "; the prefix plus over a known number is folded (docs/spec/CORE.md :355) (confirmed by the lead)")
put(795, S(F("-", SKIP, x)), "a minus with a space after it adjoins nothing, so it is the binary sign (grammar :730) with its left side omitted: «A missing side in operator notation receives `nil` afresh» (semantics :3524). Confirmed by the lead for a sign that has a binary form")
put(796, S(F("-", x)), "a prefix operation adjoins its operand (grammar :730), one operand (the accepted op_prefix_minus)")
put(797, S(F("!", a)), "a prefix operation adjoins its operand (grammar :730)")
put(798, S(F("var--", i)), "«`counter++` has head `var++` and one field» (grammar :743): the postfix update takes the name of its form")
put(799, sign(799, "--"), "a postfix sign touches its operand (grammar :1478-1480) and a prefix one adjoins the operand after it (:730); `--` has no binary form (semantics :524-525). Spaced from `i` with nothing after it, it is neither. The place is the sign")
put(800, sign(800, "--"), GLUED + " (whichever of `a--` and `--b` is meant, a word is glued on the other side)")
put(808, sign(808, "="), GLUED + " (whatever `==` is read as, it is glued on both sides)")
put(926, S(N0, PM), DEREF + "; two lines of one level are two fields; the declaration is finished (semantics :692 of docs/spec)")
put(927, S(N0, PM), "as record 926; the semicolon closes the declaration (the accepted semi_two_declarations)")
put(930, S(F("a", N0, PM)), "as record 926, both lines in the body of `a`")
put(932, S(F("a", N0), PM), "as record 926; the second line is at the level of `a`")
put(1095, S(N0, PM), "as record 926, the same source")
put(1096, S(N0, PM), "as record 927, the same source")
put(1098, S(F(":=", x, F("-", F("f", a), y))), BIN + "; the assignment is weaker than the subtraction (semantics :527, :534) and takes it as its right operand")
put(270, sign(270, "?", 1, 201), "a question with no colon. " + UNMATCHED)
put(271, sign(271, ":", 2, 203), "an absent first arm. " + UNMATCHED)
put(272, sign(272, ":", 2, 204), "an absent second arm. " + UNMATCHED)
put(276, sign(276, "?", 1, 201), "the colon inside the square belongs to the square (docs/spec/TERNARY_AND_SLICES.en.md :28, «Nested bounded forms … have their own level»), so the question has no partner. " + UNMATCHED)
for n in (341, 342, 343, 344, 347, 349, 353, 354, 751, 753, 754): put(n, OPENCODE, NOABBR)
put(348, OPENCODE, "«a generic dotted `.=` form is not introduced» (docs/spec/TERNARY_AND_SLICES.en.md :41); " + NOABBR)
put(375, sign(375, "+"), "«the first number in `1.+2` is `1.`» (grammar :206); the plus after it is glued on both sides. " + GLUED)
put(377, sign(377, "="), "the number is `2.` (grammar :206); the sign after it is glued on both sides. " + GLUED)
