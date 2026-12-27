# `cast:` and `bigint`, `decimal`, `real` (mac-numbers, 27 December; for 227)

Found by mac-haiku and mac-opus: on release 225 `(cast: (int) x)` of a `bigint` field or pointer path was taken silently (a wrong number: the low byte of an address; with the package, C that does not compile), a `real` local gave C that does not compile, and the interpreter answered 0 for all three TYPEs.

**The rule** (fable_pc, `dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md`, last section; opus: one rule for a program and for a package). The pair of TYPEs decides:

- `bigint` with a pointer TYPE: a machine cast of an address, for everybody (a `bigint` is a reference to its words); the interpreter gives that address too, and takes it back (it gave 0);
- every other pair with `bigint`, `decimal` or `real` on one side and another TYPE on the other: refused, «cast: does not convert a bigint, decimal or real, which are no machine TYPE: give the value to a place of the TYPE you want» (translator 15, interpreter the same words).

The conversions themselves are rows of the actor's conversion table, to be authored by the library (228); `cast:` does not ask the table.

**Proof** (over 225 with the seven parts and lengthcell): generations 2 = 3; 107 rows of number, decimal, real, cast, numeral, longlong names, 107 PASS, the 13 rows of this part among them on both roads. The number package compiles under the rule: it casts pointer↔`bigint` and addresses of `decimal`, never a library value to a C number.

**Seen on the way, not mended here:** a `real` field of a Structure (`BgRec: n :real 37`) is refused «the field is a declaration that is not one record»; the interpreter takes no `:@void` place.
