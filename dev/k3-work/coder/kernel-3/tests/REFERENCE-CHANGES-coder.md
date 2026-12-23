# Reference changes of coder (22 December): one writer, the least signed values

## walk-own-reference.txt

- The two records `fold_the_least_int_…` and `fold_the_complement_that_is_the_least_int_…`: the walk's text of the computed number is its numeral `-2147483648`,
  not `(-2147483647 - 1)`. html/LMX_semantics.en.md: «For a standalone number obtained by computation the canonical spelling of the result supplies the name»,
  and the numeral read back builds the same record `{int -2147483648}`. The two names say "by its numeral"; their byte counts are recomputed by script.
- `fold_the_least_long_long_…` is unchanged: `(-9223372036854775807LL - 1)`. The least value of long and of long long is written so on every machine, by
  TYPE: its numeral builds no such record (below), and a text is carried to other machines.

## Facts the rule stands on (measured 22 December on a standalone source line)

- `-2147483648` builds `<int>` (on every target: int is 32 bits on both).
- `2147483648` builds `<long>`; `-9223372036854775808` builds `<long>` — these two are LP64.
- `-9223372036854775808LL` and `…808L` are refused («an operation whose operands only a conversion joins -»), by the former tool too: not mended here.
  `int32_t` / `int64_t` numerals answer «not written in this slice», former tool too.

## A fault found and mended

The former tool wrote into C, for the folded initial values, `long least_long = -9223372036854775808L;` and `long long least_longlong =
-9223372036854775808LL;` (C99 6.4.4 types neither). The writer of C now gives `(-9223372036854775807L - 1)` and `(-9223372036854775807LL - 1)`.

# 23 December: the marks of Mix in the Writer, and one line of the Reader

**The rule.** The text of a line comment ends at its last character that is not a blank, whichever end follows — the
line end or the `}` of its mark (html/LMX_grammar.en.md 2.7; the author, 7 December: formatting is never kept, a
comment is a structure). The Reader dropped the blanks at a line end and kept them before `}`; it drops both now
(kernel/reader.lm2, by the same `trimmed_end`). A raw comment between fences keeps its text as it is (2.7).

**What moved in the references.** Of the sources of tests/parser only `mark_comment_multiline.lmx` has a comment with a
blank before `}`; its tree in parser-set-reference.txt prints no comment text, so no record of the four sets of
reader_check changed, and lexer-reference.txt did not change.

- `printer-known.lmx`: the kind `mix` (89 entries: «a mark of Mix outside a string») is removed by script — the Writer
  writes a mark node now, so none of them is refused.
- `tests/printer.lm2`, the checks `written` and `changed`: the expected texts are the Writer's, a mark's cells one by a
  line (`D` / `{1e2` / `0.50` / `0x10` / `7}`); the facts are the same, and a changed 7 prints 8.
- `tests/pair-refused.lm2`: the kind «a mark of Mix outside a string: the writer refuses it, passed over» (96) is removed: those
  sources are written and read back into an equal graph (all 1761 written texts of the run read back alike, no source is passed
  over for a mark); no other kind and no refusal of the Reader moved. `pair.lm2` no longer knows that refusal.
- `tests/printer-known.lmx`: its one kind «a conditional inside the index of a head before a colon» (`f(x[a ? 1 : 2]: b)`) is removed:
  the Writer writes a composite head by its parts itself (part E of the Printer is gone), and the text reads back. `known:` is empty.

- 23.12: the five tests of the emitter's text (forms case tls_places, l1_emit_fn, l1_emit_header with header-p0-expected.txt, l1_receivers, l1_unit) hold the mark lines of 6fb07d2e7; 12 texts, each equal to the old one byte for byte with its mark lines taken out (moved by marks_refs/move.py, the list in marks_refs/PROOF.txt). The five belong to the named cases of every change of the emitter.

- 23.12: fold-reference.txt, three cases with a numeral of base 16 or 8 (fold_a_hexadecimal_integer, fold_an_octal_integer, static_open_bit_and_unsigned_wide_recomputed): the result has the TYPE C99 6.4.4.1 gives the numeral (4294967295U<uint>, 83<int>, 1U<uint>), no more an open record.
