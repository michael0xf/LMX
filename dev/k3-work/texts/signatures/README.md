# A call through a pointer to a method, in the interpreter (24 December 2026)

Over f9373e0f9 with ../records: `kernel/interpreter.lm2` holds both; `apply.py KERNELFOLDER` lays this part by words over ../records.

- `less :@S @(G\take)`, then `less(20, 5)`: a place whose TYPE is a signature takes the address of a method with as many inputs, and a call by its name calls the method that it holds now. The labels of a call are those of the signature, by their positions. The TYPEs of the inputs are not compared with those of the signature: the translator does so; here each actual goes into the input of the method by its own TYPE.
- The address of a Structure stands in a place `@KernelLmx`, the header that every Structure has.
- `length(p)` of a pointer to a Structure that the arena holds, by `@KernelLmx` or by its own TYPE.
- Refused by words: another number of inputs, a null pointer, an address that the arena does not hold.

**Not done**: a place of a signature at the root of a program; Arrays of Structures (`xs :[2]Model`; mac-sonnet has them).
