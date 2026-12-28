# A call through a field of a method that takes a place of an owner above it and declares failures (for 231, over 230)

One of the four debts under the library of operations: 5 of the 20 methods of `array_expression_ops.lmx` stood on "a call through a field of a method that takes a place of an owner above it". A method with an owner's place alone, and one with `throws` alone, were called through a field already; a method with both was refused, and nearly every method of the library declares failures.

Draft of Astra: none for the kernel's side; the form is the library's own. The contract: dev/k3-actors/fable/CALL-THROUGH-A-FIELD-20261225.md.

**What it does** (`apply.py KERNEL`, walk.lm2 only). The call is written as before: where the field still holds the method of its declaration, the direct call of it; else the call by the address with the inputs. The places of a failure, one for its number and one for each value, are the last actuals of a call: they are now handed behind the inputs on the second way too.
Beside it: `return: S\f()` without actuals went by the table of rows at run even where the declaration writes the method, and such a method "has no machine code" there. It goes by the common way now; only a field whose declaration writes no method is found by its record.

**Rows** (ACCEPTANCE-ROWS.tsv): 37 the owner's place and the failure caught; 78 another method stored into the field, called by its address, its failure caught too; 44 a failure that carries a value; 6 no input at all. The interpreter gives the same four.

**Proven** over 230 with the other parts of mine: generations 2 and 3 equal, C 7f2bcdd6087bb517, 48 prototypes with the graph, pointers clean, 4 of 4 and 214 neighbours of 214. Over the clean 230 (be5e0b91d): generations equal, C 1dc01b939c63b982, 48, pointers clean, 29 of 29 (its four rows and every row of a call through a field or by an address). In the library: laid over mac-numbers' tree it takes the refusal out of `splice`. The whole table and Mix were not run with it.
