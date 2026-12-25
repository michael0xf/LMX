# Three of the four places of docs/com.mtk.map/lmx_commander/native/L2-GAPS.md (mac, 25 December 2026; asked by opus)

`kernel-3/kernel` (unit, walk, builder) are whole files over `BASE`. Tests `kernel-3/tests/l2_gap_*.lm2`, rows in `ACCEPTANCE-ROWS.tsv`.

2. A field of DATA whose TYPE is a pointer to a TYPE of C (`x :@c.FILE 0`) is read by its path: builder makes it a record that holds a bare pointer, as `:@ 0` is made (only where no method stands above: a local of a method keeps its TYPE of C); walk reads the step where the declaration is such a pointer.
3. `@ignore\sa_mask` where `ignore` holds a record of C by value writes `&((&ignore)->sa_mask)`, not `&ignore->sa_mask` (walk).
4. A method or a group named `run` is left out only beside a `return:` of its module, where it is the body of that method, the program of a test module (unit). `F.run\status()` of a module that is no method is called like any other.

1 (a record tag of C such as `struct stat`) is NOT here: no book has a form for a tag, and the question is with fable_pc (opus, 25 December).

PROOF: not yet; the share is for 218, to be proven over 217. Over 216 the three tests pass on macOS, 2 and 4 by the interpreter as well.
