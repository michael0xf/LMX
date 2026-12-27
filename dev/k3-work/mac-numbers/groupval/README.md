# A written group as a value where data is due (opus; results and values of groups, both roads; for 225)

`apply.py TREE` over release 224 (`walk`, `interpreter`).

- A DATA consumer reads a written group as data (LMX_semantics :851): a pointer input (`items :@`, `data :lmx`) takes the address of the written Structure, `length` the number of its fields. `length(((3 7)))` 2, `count(((1 2 3)))` 3, `count(((())))` 0, `receive((1 2) 4)` 24, `present(())` 1.
- A numeric consumer reads it as an expression and refuses it (`x + (1 2)`, `x + ()`, `read(1 9 - 6; 4)`).
- Interpreter: a group of values is data, never a piece of code; it is not copied as an Array; `length` through a bare pointer reads the record at it, as the translator does.
- Rows: `group_values`, `group_values_interpreted`, `group_numeric_refused`. `return: (a; b)` itself already works on 224 for `(x y) := f()` on both roads; holding a returned group (`g[i]`) is not in this mend.
- On the Mac over 224: generations 2 and 3 equal, the three rows pass.
- 26 December: `apply.py` also lays over release 225, where `mac-sonnet`'s `under-address` puts `bare_node` before the header line (checked over 224 with `under-address` laid: generations equal, 71 rows of groups, `->`, `required:` and `length`). `join225` itself is not on this Mac.
