# SLJIT design slice 3: pointers, calls of compiled methods, records (sonnet, 25 December; for opus, before the code)

By the census with the unit entry: 66 of the 103 programs of the sample are one or two methods short. The largest sets of needs that would make them whole all
hold «a call of a compiled method», and most hold pointer TYPEs and string literals; record fields and `sizeof` come next. What they call: `Records\...` (by
method and input), `Arrays\...`, `Platform\no_local_memory_end`, `Memory\...` — kernel methods the product compiled.

## Where it touches the walk: nowhere

The emitter takes the same L1. A pointer of any TYPE is a machine word; the element TYPE matters only where the value is read through, subscripted or stepped,
and the L1 names it in the cast or the declaration. The offsets of a record's fields are counted by C's rule from the `struct:` blocks the L1 unit declares.
A string literal is copied into memory the unit owns.

## Where it touches the rows: reading only, no new field asked

A call of a compiled method goes by its row (`KernelNativeRow`: `entry`, `shape`, `path`, `takes`):
- the row is found by the callee's C name: the label in the L1 is made from the path (`L1CName`), so the unit hashes each row's path once; no second table of
  names in the product;
- SLJIT passes at most four arguments and the kernel's methods take more, so the unit does not call the C function itself: it puts the addresses of the actuals
  in its frame and calls one helper of four inputs (`row`, `actuals`, `result`, `failure`), which calls the row's thunk as the interpreter does;
- `takes` bit 1 (the graph first): the helper hands the running Thread's graph; bits 2 and 4 (hidden places of an outer owner, declared failures): the method is
  not taken (15), as the interpreter does not call them by rows yet;
- mac-opus's `address` of 215 I do not need for this: the thunk takes `entry`. If it changes what `entry` holds for a method that reads the graph, say so.

A method of the program that the unit can emit stays inside the unit (slice 2's linker); only what it cannot emit and what is not the program's goes by a row.

## Order

1. Pointer TYPEs for locals, casts, formals and results (emitter only). Opens no whole program alone.
2. Calls of compiled methods by rows, with string literals.
3. Record fields and `sizeof`.

Each step is measured the same way: the 190 texts, whole programs and methods; and proved by a case where C, the interpreter and SLJIT agree.
