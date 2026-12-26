# merge of several sources in CODE (examples, 26 December 2026; opus, for 223)

The book, `html/LMX_semantics.en.md`:

- 14.3: «[`merge`] at least two» sources.
- 14.3.2: «The first source of one merge supplies the model layout. A later compatible named field replaces its matching model slot; unmatched fields append in source order. The name is read from the resulting value address, and replacement preserves the field position.»
- 14.3.3: «Merge copies the complete used graph, including required references and lexical chains to a zero parent. One shared map covers all sources and fields, so one source target becomes one copied target and cycles remain cycles.»

So: the result is the copy of the first source, and every source is mapped to it before a cell is copied; a later named field of a name the model has replaces it at its place; the rest append in the order of the sources; a later field of the same name and another TYPE is refused. An empty group supplies nothing, so `merge(@M ())` stays the model alone. The static TYPE of the result is that of the first source, as for one source.

`apply.py KERNELFOLDER` over 18faae8e54: `graph_transfer.lm2` (the copy of a list of sources by one map), `arrays.lm2` (the sources gathered), `walk.lm2` (the translator: `made(put(put(begin(2U), 0U, a), 1U, b))`), `interpreter.lm2`. Probe programs in `programs/`, one per case.

Not yet: a later source that carries code, and a later field of a name that two model fields or two fields of that source bear (the book does not say which replaces which): refused by words; the refusal of another TYPE is at run time in the translated program, not at translation.

Results (kernel 222): the translator answers the eight probes of `programs/` as written (2, 3, 17, 31, 52, 51, 64, the refusal by TYPE); generations 2 and 3 equal. Rows: `ACCEPTANCE-ROWS.tsv` (programs in `lmx-dev/kernel-3/programs/`).

For fifth, apart from this patch: the interpreter does not take `length(x)` of the result of a `copy` held in `x :@` («a length of what is no Array and no pointer to a Structure is not interpreted yet»); `value :@ (copy(@Item)); return: (cast: (int) length(value))` is enough, on main without the patch too.
