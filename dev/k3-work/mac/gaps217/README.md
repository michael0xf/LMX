# Five places of the Commander's port and `f :@S c.dlsym(…)` (mac, 25 December 2026, over 217; asked by opus)

`kernel-3/kernel` (unit, walk, builder) are whole files over `BASE`. Tests in `kernel-3/tests`, rows in `ACCEPTANCE-ROWS.tsv`; `c_signed_call.lm2` REPLACES the test of that name (its row stays). Supersedes ../l2gaps and ../dlsym.

docs/com.mtk.map/lmx_commander/native/L2-GAPS.md:
2. A field of DATA whose TYPE is a pointer to a TYPE of C (`x :@c.FILE 0`) is read by its path: builder makes it a record holding a bare pointer, as `:@ 0` is made (only where no method stands above: a local of a method keeps its TYPE of C); walk reads the step where the declaration is such a pointer.
3. `@ignore\sa_mask` where `ignore` holds a record of C by value writes `&((&ignore)->sa_mask)`, not `&ignore->sa_mask`.
4. A method or group named `run` is left out only beside a `return:` of its module, where it is the body of that method (unit). `F.run\status()` of a module that is no method is called like any other.
- A macro of C as an index (`cc[c.VMIN]`): a number is needed there, so the name is an int and gets the row of its value.
- `sizeof(@char)`, `sizeof(@@char)`: a pointer to a system TYPE is written as it stands (it was written as the kernel's method `character`).

`f :@S c.dlsym(…)`: the value of a call of C went to the thunk under the name of the place's TYPE ("a cast TYPE that is not one system TYPE name"); a pointer to a Structure of the program now takes it as a bare pointer.

NOT here: 1 (a tag of a record of C) and a field of a C record held by value in another — the foreign entry of a layout, fifth's; the address of the first element of an array inside a C record (`sun_path`), next.

PROOF (macOS, 25 December, over 217, 9685b27632): generations equal; the C and text of main by the two tools the same; 326 cases asked, 326 passed; own_judge: own 202, whole 117, own not PASS 0, wrong 0.
