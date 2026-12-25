# import-const: a constant of an imported Structure, read by its bare name (e115)

`apply.py KERNELFOLDER` (walk.lm2), over 222390610. Book, 15.3.2: «Use exposes `limit`, `Settings`, and `Tool`»; import: «exposes their root constant declarations», so only what stands under `const:`.
Checked on macOS with the tool of the second step: the C of main is the same (the writer mark alone differs); e115, e116 and the 89 book programs give their value; no slowdown (e064 translated in 7.1 s with and without).
Not checked: Linux; two sources with one name (refused as ambiguous, no test); the interpreter, which refuses e115.
The row is `block_e115` in `../book-rows/ACCEPTANCE-ROWS.tsv`.
