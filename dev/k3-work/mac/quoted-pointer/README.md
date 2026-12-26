# ``p :@`Ü x` `` (26 December 2026, mac): read as an Array of Structures; not mended

`quoted_pointer.lm2` is the program, `tree.lm2` prints the tree the reader builds (kernel 222):

* `q :@Uu @Uu` — the TYPE is a Frame `@` over `Uu`;
* ``p :@`Uu` @`Uu` `` — the VALUE is a Frame `@` over `` `Uu` ``, the TYPE is a group of two words, `@` and `` `Uu` `` (place 15, computed TYPE). The walk reads
  such a head as a computed TYPE, so «An Array of Structures is not written».

The fault is in the reader (`reader.lm2`, `declaration` / `computed`): behind a colon the quote parts the marks from the name. Two tries did not change the
tree: routing marks-then-quote to `computed()`, and moving `computed`'s end past the closing quote. Next: find what `path` returns for the sub-text
`` @`Uu` `` (a single top-level line of that text is a Frame `@`), or make the TYPE as the value position does (`address` → `prefixes`).
