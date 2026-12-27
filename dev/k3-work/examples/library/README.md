# The library by name (opus, 26 December; plan item 34). `apply.py` over 225 (677f60eed)

A bare call that no declaration has (`hasSeven()`) goes to the connected library: the tool reads the package `lmx_library` from the sources only then, and the walk runs once more over the same graph.

- walk: a call of an undeclared name is looked for among the constants `lmx_library\fun\const` (`name :@ @(Module\method)`, as src/public.lmx writes its face) and goes on as the call through that field; the program's own name wins.
- the walk marks the diagnostic of an undeclared call with the name (`SysDiagnosticFields\missing`), not the words.
- tool: on such a mark, `framed` reads `<sources>/lmx_library/lmx_library.lm2` into the root, moves it before the program's cells (the system side), and calls `compile` again; what is not found then is refused in the same words.

Verified: generations 2 and 3 equal; own probes (lazy bare 7, own name 3, name nowhere refused with the words of 225 letter for letter, explicit `packages:` 7) and the C of the lazy way byte-equal to the C with `packages: lmx_library`; 45 of 47 neighbour rows (`field_call_empty` aborts as wanted and is printed as 134 here; `sljit_named` fails the same on clean 225). Unreached methods of the package cost no C and are not walked, a field of the face included.

Cost of one translation: a program with no library name 34.3e9 instructions (34.4e9 with no library folder); with one name 316.9e9 lazily against 314.9e9 with `packages:` (+0.6%).

Not yet: a library of several files (the real one has 46: framed reads one file named as the folder); a library name as a value (not a call); the interpreter; rows of the whole table (they need the package in lmx-dev/libraries and a preparation that lays it without listing it); `*.lmx` of the package in the preparation.
