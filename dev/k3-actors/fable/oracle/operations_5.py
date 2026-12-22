# Portion 5 of ORACLE-OPERATIONS: the records helper named on 22 December, skipped until now by the former rule of the
# rewritten records and by the stream modes, that have no case of the same source in reader-own-reference.txt.
# No operations in most of them; they stand here to keep one file. By hand, from the source and the sentences.
import sys; sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
recs = reference()
E = {}; WHY = {}
def put(n, tree, why): E[n] = tree; WHY[n] = why
a, b, c = A("a"), A("b"), A("c")
N = lambda t: A(str(t))
WHOLE = "the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); "
BOUNDED = "a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line)"
for n in (496, 497, 498): put(n, S(F("z", N(0)), F("x", F("f", a, b))), WHOLE + BOUNDED)
for n in (499, 500, 501, 502, 503): put(n, S(F("z", N(0)), F("x", F("f", a, F("g", b, c))), F("y", N(1))), WHOLE + BOUNDED + "; `g(` is opened on its own line, so the line deeper than it gives the fields of `g`; the bracket alone on a line closes `f`")
for n in (721, 722): put(n, REF(34, 1, 4), "«`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027): no operation follows. The code and the place are those of the accepted depth_dot_alone_has_no_operation, the same text without the spaces at its end; spaces at the end of a line are no field")
SEMI = "«On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep)"
TWO = "; the first semicolon ends the segment above it, the second leaves a skipped position, and nothing follows"
THEN = "; the first semicolon ends the segment above it, the second leaves a skipped position, and `c` is the first field of the Structure the deeper line opens, itself a segment"
C1 = S(S(c))
put(1024, S(F("f", S(a, b), SKIP)), SEMI + TWO)
put(1026, S(F("f", S(a, b), SKIP, C1)), SEMI + THEN)
put(1040, S(F("f", S(a), SKIP)), SEMI + TWO)
put(1042, S(F("f", S(a), SKIP, C1)), SEMI + THEN)
put(1056, S(F("g", S(F("f", a)), SKIP)), SEMI + TWO + "; the segment holds the short form `f: a`")
put(1058, S(F("g", S(F("f", a)), SKIP, C1)), SEMI + THEN + "; the first segment holds the short form `f: a`")
put(1072, S(F("x", S(N(5)), SKIP)), SEMI + TWO)
put(1073, S(F("x", S(N(5)), SKIP, C1)), SEMI + THEN)
