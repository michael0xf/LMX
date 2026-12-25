# import-const: a constant of an imported Structure, read by its bare name (e115)

`apply.py KERNELFOLDER` (walk.lm2), written over 222390610. Book, 15.3.2: «Use exposes `limit`, `Settings`, and `Tool`»; import: «exposes their root constant declarations», so only what stands under `const:`.
Cost, by calls and not by the clock: +0.26 to 0.30 % in a translation of the kernel (213: about 2465 to 2473 million, `examples/calls_mac.sh`, a tool of the second step with and without the part); what is left is mostly the look at each level's index for its `import` cells. The first form read every cell of a level that has an import and cost 7.8 % (opus).
Checked on macOS over 6487dcdc4: the C of main is the same (the writer mark alone differs); e115 and the 89 book programs give their value. Applies on 94b9d978d, not run there.
Not checked: Linux; two sources with one name (refused as ambiguous, no test); the interpreter, which refuses e115.
The row is `block_e115` in `../book-rows/ACCEPTANCE-ROWS.tsv`.
