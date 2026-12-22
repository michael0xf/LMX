# Portion 4 of ORACLE-OPERATIONS: the deeper line that begins with a sign, and the slices with a head before a colon.
# By the lead's rulings of 22 December on the lines I had left out. By hand, from the source and the sentences.
import sys; sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
recs = reference()
E = {}; WHY = {}
def put(n, tree, why): E[n] = tree; WHY[n] = why
a, x = A("a"), A("x")
N = lambda t: A(str(t))
COLON = A(":")
DEEPER = "a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (semantics :3524)"
OPENED = S(F("+", SKIP, N(3)))
put(947, S(N(3), OPENED), "`1 + 2` is known and folded (docs/spec/CORE.md :355). " + DEEPER)
put(949, S(F("f", a), OPENED), DEEPER)
put(951, S(F("f", a, OPENED)), DEEPER + "; under a colon form it is a separate field of the body, after `a` (:347)")
V = lambda *c: F("values[", *c)
COND = lambda q, l, r: F("?:", A(q), l, r)
put(273, S(
    F("omitted", V(A("::"), N(2))),
    F("negative", V(N(5), COLON, N(1), COLON, N(-1))),
    F("emptyGroups", V(S(), COLON, S())),
    F("bound", V(COND("flag", N(1), N(2)), COLON, N(6))),
    F("grouped", V(S(COND("flag", N(1), N(2))), COLON, N(6))),
    F("stop", V(N(1), COLON, COND("flag", N(5), N(6)))),
    F("nested", V(F("a[", A("::"), N(2)), COLON, N(6))),
    F("signature", V(S(F("::", a, A("T"))), COLON)),
    F("outer", COND("flag", V(N(1), COLON, N(3)), V(N(2), COLON, N(6)))),
    F("calls", V(F("f", x), COLON, F("g", A("y")), COLON, F("step", A("z")))),
    F("protected", V(F("`a::b`", A('"c:d"')))),
    F("index", V(N(-1))),
    F("zeroStep", V(A("::"), N(0)))),
    "thirteen lines. In a square the usual expression rules apply (grammar :915). «In a slice, one or two colons separate start, stop and step» (:1010) is the rule there, with one exception: «A colon right after a name heads a Frame; a colon with no head on its left, after a number, after another colon or at the start of the region, is an atom» (:1006). So after a closing bracket the colon is an atom (`():()`, `(flag ? 1 : 2):6`, `a[::2]:6`, `(a :: T):`, `f(x):g(y)`), and after an exact name it heads a Frame. The conditional is one Structure and its colon is paired first (:1022). The lead's ruling of 22 December, which withdrew his first one that I had written here")
put(280, S(
    F("omitted", V(N(1), COLON)),
    F("split", V(N(1), COLON, N(2))),
    F("conditional", V(COND("flag", N(1), N(2)), COLON, N(6)))),
    "a square goes on over its lines (grammar :424, «Fields in a vertical body continue across lines»); a colon after a number is an atom (:1006); the line that begins with the colon continues the conditional of the line before it (:730), and the second colon is the separator")
