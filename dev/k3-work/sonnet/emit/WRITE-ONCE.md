# Can the builder write a finished part straight into the graph's arena? (sonnet with fifth, 29 December, for opus; no code before 233 is out)

1. The price of writing twice (callgrind, start, s232x): `Emit` 2.46 G of 13.15: the walk and meeting of records 0.71, making the copies 0.65, filling their cells 0.45, parents and what
   records point at 0.28, spellings 0.19, table growth 0.2. The builder itself costs 2.64 (2.97 without S1). Written once, the start would be at about the base's 11.2 G.
2. fifth: a value and a word never change after they are made; only the CELLS of the Structure that holds them are rewritten (the walk's four steps, literals under a declaration, `:T value`,
   the interned spelling, parents, `Operations`), all before the walk of that Structure ends. After it only waiting cells are written, in the graph's arena (the slice does this already).
3. So a Structure can be handed over once its walk is done. The cost of handing it over without a copy is the records it replaced: they stay dead in the graph's arena, and `Emit` is what
   leaves them behind today.
4. What dies, a sample (11 363 of the base's 165 820 dead records, from the first chunks only, so not a share of the whole): words and atoms the Reader makes and the settle replaces 23 %,
   TYPE records of negative literals 22 %, `Operations` infix 20 %, the Reader's lists that are replaced about 25 %, names and literals of the Builder 10 %.
5. A direction: the Reader's words and the operator temporaries are known to be replaced when they are made and can go to the scratch arena; the lists and values the Builder keeps go
   straight to the graph's. What stays dead: replaced lists and the negative literals' TYPEs, unless their makers are changed too. Not yet known: how many of the whole 165 820 each takes
   (needs a full, linear account: my judge's reference search is quadratic) and whether any pointer from a kept record into scratch survives the walk (the judge and the quarantine say).
   None of this is small.
6. **The small and safe one, written over 233D** (`apply_presize.py`): the walk's own tables are made once, by the allocations the builder's arena served (a record is 1.98 to 2.35 of
   them), instead of doubling and rehashing. Start 13 327 → 13 190 M instructions (−137 M, 1.0 % of the start, 7 % of the growth by S1), `Emit` 2 496 → 2 357 M, peak 106.1 → 99.6 MB;
   generations equal. The old growth stays for a count above the estimate.
