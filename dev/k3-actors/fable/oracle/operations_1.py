# Portion 1 of ORACLE-OPERATIONS: one-line sources with `:=`, `::`, the conditional, binary signs and their spacing.
# Every tree is written by hand from the source and the sentences named in ORACLE-OPERATIONS-20261222.md.
import sys; sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
recs = reference()
E = {}; WHY = {}
def put(n, tree, why): E[n] = tree; WHY[n] = why
def sign(n, s, nth=1):
    l, c = col(source(recs, n), s, nth); return REF(207, l, c)
a, b, c, d, x, y, m = (A(t) for t in "abcdxym")
ASG = lambda l, r: F(":=", l, r)
DC = lambda l, r: F("::", l, r)
CALL = lambda h, *k: F(h, *k)
G3 = S(a, b, c)
BIN = "a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705)"
ONE = "a binary sign takes one operand on each side; the neighbours stay fields of their own (grammar :419, `f(a b - c, d)` is three arguments)"
GLUED = "«`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records"
NOPREFIX = GLUED + "; the sign has no prefix form (semantics :525), so it is no unary operation either"
GROUP = "a group is one operand (grammar :743, «A group such as `(a b)` remains one operand»)"
OMIT = "an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side"
SIGNATURE = "«Binary `::` and `->` require spaces. A nested group stays one right operand; the outer stream does not become extra arguments of that operation» (grammar :762)"
DATA3 = S(F("int", a), F("int", b), F("return", A("int")))
COND = "«In the graph it is one Structure with three operands» (grammar :779), headed `?:` (the accepted op_conditional)"
UNMATCHED = "«Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); «the conditional expression is incomplete» (grammar :781). The place is open"

put(162, S(DC(A("Name"), A("A")), A("B")), SIGNATURE + "; " + ONE)
put(163, S(DC(A("Name"), S(A("A"), A("B")))), SIGNATURE)
put(164, S(DC(A("Name"), DATA3)), SIGNATURE + "; in the group each semicolon closes a declaration (the accepted semi_two_declarations), so its three fields are the three declarations")
put(165, S(DC(A("Name"), A("DataTemplate"))), BIN)
put(166, sign(166, "::"), GLUED)
put(167, sign(167, "::"), GLUED + " (the third colon is glued to `::`; no sign `:::` exists, :743 lists the compound signs)")
put(168, S(DC(A("Name"), A("A")), ASG(a, A("5"))), BIN + "; two lines of one level are two fields")
put(242, S(F("x", F("+", A("1"), F("@", y)))), BIN + "; `@y` is the unary Structure (:152)")
put(246, sign(246, ":="), GLUED)
put(262, S(ASG(x, A("5"))), BIN + " (the accepted op_assign)")
put(316, S(F("y", F("+", CALL("f", a), b))), BIN)
put(332, S(F("y", F("?:", a, S(b), c))), COND + "; the same source as the accepted question_is_one_operation")
put(333, S(F("y", F("?:", a, S(b, c), d))), COND + "; " + GROUP)
put(334, S(F("y", F("?:", a, S(S(b)), c))), COND + "; the graph keeps every level of a nested group (grammar :721)")
put(394, S(ASG(G3, CALL("f"))), BIN + "; " + GROUP)
put(395, sign(395, ":="), GLUED)
put(396, S(ASG(S(a, b), S(CALL("copy", A("Pair"))))), BIN + "; " + GROUP)
put(397, S(S(ASG(G3, CALL("f"))), S(CALL("g"))), BIN + "; with no short form open a semicolon delimits anonymous Structures, at the document root too (grammar :404, the accepted `f(a; b)`)")
put(398, S(S(ASG(SKIP, a), b)), OMIT + "; " + ONE)
put(399, S(ASG(SKIP, a)), OMIT)
put(400, S(F("x", ASG(G3, CALL("f")))), BIN + "; " + GROUP)
put(401, S(F("y", ASG(S(a, b), CALL("f")))), BIN + "; " + GROUP)
put(402, S(ASG(G3, SKIP)), OMIT)
put(403, S(ASG(a, b)), BIN)
put(404, sign(404, ":="), GLUED)
put(405, S(F("f", ASG(x, y))), "«The sign `:=` forms an assignment expression» (grammar :408)")
put(406, S(S(ASG(a, b))), BIN + "; the group keeps its boundary (the accepted op_group_keeps_its_boundary)")
put(407, S(F("x[", S(ASG(a, b)))), "«A nested group has its ordinary context» (docs/spec/TERNARY_AND_SLICES.en.md :41): inside the group of the index the assignment is an operation")
put(408, S(a, ASG(b, c)), ONE)
put(409, S(ASG(a, SKIP)), OMIT)
put(411, S(DC(G3, CALL("f"))), BIN + "; " + GROUP)
put(412, sign(412, "::"), GLUED)
put(559, S(F("f", ASG(a, A("1")), ASG(b, A("2")))), "«Both `f(a := 1 b := 2)` and `f(a := 1, b := 2)` pass values for `a` and `b`» (grammar :408)")
put(560, S(F("f", ASG(a, A("1")), ASG(b, A("2")))), "as record 559; a comma ends the expression and a single field stays as it is (grammar :412)")
SEG2 = S(F("f", S(ASG(a, A("1"))), S(ASG(b, A("2")))))
put(561, SEG2, "a semicolon with no short form open delimits anonymous Structures (grammar :404, the accepted `f(a; b)`); each holds one assignment")
put(568, S(F("%", a, b)), BIN)
put(569, S(F("%", x, S(F("+", y, A("1"))))), BIN + "; " + GROUP)
for n in (572, 573, 574): put(n, S(F("f", ASG(a, A("1")), ASG(b, A("2")))), "as record 560: spaces around a comma change nothing")
for n in (575, 576): put(n, SEG2, "as record 561: spaces around a semicolon change nothing")
for n in (577, 578): put(n, S(DC(A("Name"), DATA3)), "as record 164: more spaces are the same separator")
put(579, sign(579, "::"), GLUED)
put(592, sign(592, ":="), NOPREFIX)
put(593, sign(593, ":="), GLUED)
put(594, S(ASG(a, b)), BIN + "; more spaces are the same separator")
put(595, S(ASG(G3, CALL("f"))), "as record 394")
put(596, sign(596, ":="), NOPREFIX)

if __name__ == "__main__":
    import json
    out = b"".join(record(recs, n, E[n]) for n in sorted(E))
    sys.stdout.buffer.write(out) if "--txt" in sys.argv else print(json.dumps({str(n): [source(recs, n), WHY[n]] for n in sorted(E)}, ensure_ascii=False))
