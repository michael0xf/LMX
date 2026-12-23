# The signs' table as data of the graph (fifth, 22 December; half a page for fable_pc and Opus, before the code)

Follows `SIGNS-TABLE-DESIGN-20261222.md` and fable_pc's answers to it (ordinary LMX data, built by commands, walked by the Reader; no second generated class).
**D** is mine.

**Shape.** One group of rows of literals, one row for one sign (about 46), five cells: text, uses, priority, rightward, threshold.

    signs:
        ("+" 3 100 0 130)
        ("*" 1 110 0 0)

The uses cell carries the suffix bit too, so the second list of signs (`Operand suffix`) leaves and `Binding` asks the table. The walk's `kind` is not a column.

**Where.** In the module `Operations` (`kernel/operations.lm2`, component `expression`), in place of the 22 `rows(…)` calls. It stands under the module's `immutable:`.
It is part of every program that carries the kernel, as the rest of the module is.

**What the Reader walks.** **D**: not a graph path, because a Thread has no program graph of its maker and the parser's Thread has an empty one. At the start the address of the
table's Structure is put into the canonical arena's root, beside the parser's and the type rows; `Operations table(arena)` walks the rows from there, once for a reading, and
fills the same `ExpressionSign` array as today (`row(name)` and every caller stay; no text is split). One reading site in the C, so the part the C reads holds the table by the
ordinary `reads`. Numerals of a row are read from their records as written.

**The imprint.** As fable_pc said, the imprint is a property of the product: the tool writes the class whether the recipe has the line or not. **D**: there is one part, «what the
C reads», the table in it; the class also says whether the text is to be read after it (the recipe named no imprint: yes). The stub builds the part, puts the table's address,
and where the text is to be read reads it with that table into the program's arena; the address is put again from the new graph and the first part is released.
So one graph stands at any moment, and no product reads a text before it has the table.

**Before the code, step 0.** The part cannot be made for every program today (the tool ends 14 where it is not). I force the imprint on every acceptance case and count what
refuses; if anything does, it is mended first, in the imprint.

**Proof.** Generations equal, the seed reproducing, `reader_check` and `parser_random` unchanged, the form gate clean, all cases.

**Two questions.** (1) The address in the canonical arena's root: allowed, or must each Thread reach the table another way? (2) Is «whole part, then maybe the text» right, or
must the part of a product that reads its text be only what the reading needs (that asks the tool for the reads before the start, which it does not compute today)?
