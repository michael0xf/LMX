# The bit word of NeedTable is a 64-bit TYPE (for opus; cause in astra-1's `machines/width.md`)

Base: 18faae8e54 (kernel 221). The base's kernel folder is byte for byte the plain join (`build/mac-haiku/join221a/plain`), and its seed is
the same seed (checked).

`apply_width.py KERNEL_DIR` applies nine edits by anchors (each old text must occur exactly once; a second run refuses and writes nothing):

| edit | file | what changes |
| --- | --- | --- |
| E01 | layout.lm2 | `NeedTable`: `masks :@ulonglong, closure :@ulonglong` (were `size_t`) |
| E02 | walk.lm2 | the read of a bit of `closure`: the mask is `(cast: (ulonglong) 1)` |
| E03 | walk.lm2 | allocation of `masks`: `sizeof(ulonglong)` per word (old and room) |
| E04 | walk.lm2 | the pointer of `masks`: `(cast: (@ulonglong) masks)` |
| E05 | walk.lm2 | allocation of `closure`: `sizeof(ulonglong)` per word |
| E06 | walk.lm2 | the pointer of `closure`: `(cast: (@ulonglong) closure)` |
| E07 | walk.lm2 | the bit set in `masks` (the walk of names): `(cast: (ulonglong) 1) << (place_at % 64U)` |
| E08 | walk.lm2 | the bit set in `masks` (every place of a method): `(cast: (ulonglong) 1) << (every % 64U)` |
| E09 | walk.lm2 | `gathered`, the word of the closure gathering: `@ulonglong` words, allocated with `sizeof(ulonglong)` |

Unchanged on purpose: the bit count (64: `count / 64U + 1U`, `place_at / 64U`, `% 64U`), the layout, and the lines that read
`gathered[word] | table\masks[...]` and `table\closure[...] := gathered[out]`: their types now follow from the declarations, so their text does
not change. The C of the kernel changes only in the names of these TYPEs and in the sizes of these allocations.

Row: `rows/wide_33.lm2` is astra-1's `wide/extra/wide.lm2` (33 names, `n0`…`n32`; `Wide\run` returns 0 when `Outer\calc()` is 32). It is
installed as `tests/width_wide_33.lm2`; entry `Wide\run`, expected exit 0 (`ACCEPTANCE-ROWS-WIDTH.tsv`). On 64 bits the row passes on the base as
well: the mend changes nothing on a 64-bit machine; the error is only on i386, where `size_t` has 32 bits.

## What I looked at in walk.lm2 (every shift, and every table of bits)

Shifts: 33 lines with `<<` or `>>`. Groups:

- NeedTable: 10189 (read), 10349 and 10413 (write), 10476 and 10489 (whole words), 10273–10280 (allocation), 10454 (gathered). MENDED (E02–E09).
- own_mask (`ulonglong` already): layout 1275; walk 4415, 4435 (`index > 64U` guard, so `index - 1` ≤ 63), 23961 (`at < 64U` guard, line 23958); unit 2408.
  Checked, no change.
- absent_mask: walk 23782 (declared `size_t`), 23790 (`<< at`, guard `at <= 63U`), 24049 (`<< at`, guard `at > 63U` refuses), print 24068.
  The same class (a size_t word with a 64-bit index). NOT mended here: the print goes through `LowerOut\text_number_to_int\write`, which takes a
  `size_t` (lower_text.lm2:122); a 64-bit decimal writer does not exist in LowerOut (`Printer\state_number\base_ten` takes ulonglong but writes
  into Printer's lines). A new method would change the C beyond names, and the rule says names only. DECISION FOR OPUS.
- wanted_bits: walk 4301 (declared `size_t`), 4318 (read `>> later`), 4329 (`<< index`, guard `index > 63U` continues). Same class: NOT mended.
  A latent defect also on 64 bits: the read at 4318 runs for `later` up to `count - 1` with no guard, so a method with more than 64 inputs
  shifts by 64 or more. Bits above 63 are never set, so the guard `later <= 63U &&` would not change any result. DECISION FOR OPUS.
- Pointer hashes (address arithmetic, not bit words): walk 328, 336, 722, 6394, 7058, 7072, 7098, 11874 (`bits >> 4`, `>> 13`), 14715, 16598.
  Not changed.
- Small flag sets: operand.lm2 `uses` (1, 2, 4); native_thunks.lm2 bits 1, 2, 4; walk 17562–17604 and 8688, 11477, 12824, 14466 (text of operators).
  Not changed.
- Signs by rows: walk 81 `all :int (1 << (rows + 1)) - 1`, where `rows` counts the OS rows of a platform (a handful). int, not a word of
  bits. Not changed.
- arena.lm2:463–466 (`bits :size_t`, halving a size) — arithmetic on a size, not a table. Not changed.

Other kernel files: the grep `<<|>>` over the whole kernel found no further word of bits built the same way (the pointer hashes in
interpreter.lm2 and the others are address arithmetic).

## Proof (status)

1. Generations on the Mac, 64 bits: queued through the window (`build/mac-haiku/width/gen`, log `build/mac-haiku/width/gen.log`). Pending.
2. The C changes only in the TYPE's names and in the sizes: diff of `gen/b/3/lmx.c` against the base's `join221a/plain/gen/b/3/lmx.c`. Pending.
3. The row `width_wide_33` on the product 2: exit 0 on 64 bits. Pending.
4. -m32: the commands in astra-1's `machines/width.md` (helper or opus, on Linux), with G3 = a folder with `lmx`, `lmx.c`, `lmx.lmx`,
   `lmx.build` from the generation 3 of this kernel. Pending.
