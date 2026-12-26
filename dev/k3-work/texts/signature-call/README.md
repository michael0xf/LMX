# signature-call: a field whose TYPE is a signature written under its alias (mac-opus / texts, 26 December; over 221, 18faae8e54, after ../front-observer)

Asked by examples (guide 5.3): `sumPtr :@SumSignature @(SumContext\sum)` in the ROOT of a file, `sumPtr(b := 3, a := 2)`.

## What was found
- That program works on plain 221 when it is asked as a PROGRAM (`../programs/x.lm2`): 46, by names and by positions. It is refused only as a file of `tests/`, for there it is code of the kernel, and the kernel's code does not see the root. Row root_call stands for it already.
- The same place among the inputs of the method's own group, and as a local: right on plain 221.
- As a FIELD of a Structure that is data, `Holder: f :@SumSignature @(SumContext\sum)`, `Holder\f(b := 3, a := 2)`: refused on 221 («A call of a method reached through a path is not written yet»), because the Builder made no record where the signature has no name of its own. Now it does, and the TYPE is written by the alias. Asked: by the name of the Structure, behind a pointer, after another method is stored into it, by labels and by positions; both roads.

Three rows. Not proven yet: a kernel of one step.

## Open, refused by words
- A signature written as a group (`SumSignature:` over `int: a b`, `return: int`) with a place in the root (zs7) or among the inputs of the method's own group (zs8). As on 221. For the second the function types of the kernel's own aliases are lost from the declarations of the unit: `level(root, "Calls")` finds nothing after that walk; the cause is not found.
- `Holder\f(..)` where Holder holds a method of its own and the signature is written under its alias.
