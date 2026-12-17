# OPEN-NUMBER-1217: a number without a suffix binds to no TYPE until a role gives it one

Design note for Opus, before any window. Sonnet, 17 December 2026. It repairs the fold of the reader (S72, S73, S75) and the literal typing of the walk, which bind an unsuffixed integer to `int` by C99 6.4.4.1. Nothing is written yet; the code read for it: `fold.lm2`, `static.lm2`, `walk.lm2` (`number`, `literal`, `decide`, `placed`), `literal.lm2` (`arena_family_type_source record`), `printer.lm2` (`literal`).

## 1. The rule and its sources

- The author, 22 November: «Никаких привзок ни к какому int! Делайте нормальный разбор как он в нормальных языках!» (`LMX_blog/2026-11-22.md`; the sentence after it is not his, `LMX_blog/2026-12-17-author-numbers-table-overflow.md`). 14 December, for a number whose TYPE nothing chooses: «просто брать самое большое и точное чтобы вычислять». 17 December: «переполнение используется в алгоритмах везде, какую еще операцию вы запретили?» and, of the record of a number whose TYPE is not chosen, «я надеюсь это не строка?». 30 November: the number as written lies as `{typeDecimal value}` and is not to be confused with `{int value}`: «первое это КАК написано число в тексте, а второе — какой тип переменной объявлен ресивером».
- `html/LMX_semantics.en.md:193`: «While an expression awaits selection of a numeric representation, its numeral remains a typed spelling in the graph.» `docs/spec/LMX_semantics.en.md:647` (`graph.primitive_values`): the builder stores a determined value «in a `{type value}` record with the receiving role's TYPE. This does not mean every numeric atom is turned in advance into a ready machine value». `docs/spec/implementation-notes.ru.md:1609`: «В принимающей позиции литерал не имеет собственного типа: он берёт тип места». Redesign 03 §«Числовой операнд и заполнение места»: the writing and the finished value have separate TYPEs, and `x :int (2 + 2)` fills `{int 4}` named `x`, «для самостоятельного результата имя равно `4`». `docs/spec/LMX_grammar.ru.md:148`: the forms follow C99, and only the forms.
- C99 6.4.4.1 (the first TYPE that holds the value) stays where a TYPE is already there to meet: beside a typed operand.

## 2. Which numbers are open

Open: an integer written without a suffix (decimal, hex, octal); a result of operations whose operands are all open; a group of one of these. Typed: a suffixed number, `sizeof`, a cast, a variable, a call, a result that has a typed operand. A character constant is a number as it is written and is open too (Opus: «`'a' + 1` = open 98»; types.lm2:1139 has the family for how a number or a character is written); a wide one is not read. A floating number without a suffix is open already (`Walk` `open`, `decide`, `placed`); its fold is the next step and is not touched here.

## 3. The value of an open number

Exact, in `Static`'s sign and 64-bit magnitude, which are already there (`StaticValue`). No TYPE enters: an open operation is computed with the `fits` and width tests left out (as far as I read `Static`, no caller makes a known value of TYPE 0 today, so `type = 0` with state known is free to mean open).

- `+ - * / %`: exact; the magnitude of the result must fit 64 bits. `/` and `%` by zero stay.
- `<<`: exact, the count 0..63, the magnitude must fit; `>>`: the floor (a negative left side rounds away from zero, as `shifted` does). A count below 0 or above 63 stays.
- `< <= > >= = !=` and `&& || !`: 0 or 1 (open). The operand of `&&` and `||` that is skipped is still not read (`0 && f()` stays whole, as decided).
- `- +` and `~` (`~x = -x - 1`): exact. `& ^ |`: both operands non-negative; with a negative operand the operation stays as read for now (infinite two's complement is well defined, and nothing in the kernel needs it).
- Anything that does not fit stays as read; «an undefined result cannot be assigned an invented value» (`graph.primitive_values`).

`2147483647 + 1` is 2147483648, `1 << 40` is 1099511627776, `65536 * 65536` is 4294967296, each open.

## 4. The record of an open result

The author's `{typeDecimal value}`, with the value as a NUMBER in its bytes: a record of the decimal family (the family that says how a number is written, `Types arena_to_ref_lmx decimal`, made by `Literal arena_family_type_source record`), over the carrier TYPE `longlong` where the value is in [-2^63, 2^63 - 1] and `ulonglong` above it (`Static arena_value_to_ref_byte record` already holds the plain record of such a value). The target is the carrier of the value, not a chosen TYPE; the family says that it is open. A negative value below -2^63 has no carrier and the operation stays as read. It is NAMED by its canonical digits, a minus where negative, no suffix (`4`, `2147483648`, `-5`). A fold result with a typed operand stays what S75 made it: the plain `{T value}` record named with its suffix (`3U`, `1099511627776LL`). So the two kinds are told apart by the family, and `fold.lm2` already tests the family at one place (a group dissolves only around a fold result). No new descriptor and no record of the TYPE-less number in the table of TYPEs.

## 5. Where the TYPE comes from

- By a role: a declaration `x :T …`, `:=`, an actual argument, `return`. The value is converted by the built-in conversion, which keeps the low bits (`html/LMX_semantics.en.md:207`): `x :uchar 300` is 44, `x :int 2147483648` is -2147483648, `x :llong (2147483647 + 1)` is 2147483648. `Static arena_type_negative_magnitude_to_ulonglong bits` and `arena_type_bits_result_to_int stored` do exactly that. In the walk a role gives its TYPE through `placed` (today only a floating place takes an open floating right side; an open integer takes the TYPE of any numeric place). The text of an open number is its digits (`ULL` above LLONG_MAX, `(-9223372036854775807LL - 1)` for the least value), and C does the conversion; the walk prints no arithmetic of its own.
- Beside a typed operand: the first TYPE of `int`, `long`, `long long` (and `unsigned long long` above LLONG_MAX) that holds its VALUE, by the widths of the target (Opus: not the magnitude; the printer writes the least values as `(-2147483647 - 1)`, so the text and the walk agree and the quirk of C that `-2147483648` is a long does not enter LMX), then the usual arithmetic conversions. `Static arena_negative_magnitude_to_ref_lmx holding` is that rule, once; the carrier of an open record is the same TYPE.
- Alone (a bare operand of nothing, a condition): the same first-fit TYPE; C types the printed text the same way.

## 6. Typed folds

An operation with a typed operand follows C99 as now, and the result keeps the low bits for every integer TYPE: `1 - 2U` is `4294967295U`; `18446744073709551615ULL + 1ULL` is `0ULL`; a signed overflow wraps too (`-fwrapv` makes it defined in the C that is printed; the docs say «the result keeps the low bits»). I propose it for signed TYPEs as well, so that no case of «stays because C leaves it undefined» remains. Division by zero and a shift by a count not below the width stay.

## 7. What changed (windows 1 and 2, both run and published on main as d1f0d8dc3 (S75) to 5677179e8 (S77 fix))

Window 1 (S76a, the new path; stack tip 7a705146f, then caa1749e5 for one numbers record): `static.lm2` exact and wrapped (`exact`, `exact_arithmetic`, `exact_shift`, `wrapped`, `wrapped_arithmetic`, `wrapped_shift`, `wrapped_compared`), `fold.lm2` (`known` open, `computed` open/mixed/typed, `finished`), the walk reads a result of the fold as an integer as written, the `)@` and `]@` cases of the reader, the dump writes no suffix after the digits of a named decimal result; `reader-numbers-reference.txt` 95 records (19 new).

Window 2 (S77, 15 entries; stack tip 13fe3d199, the code that ran 42f12ca06):

- `types.lm2`: `arena_type_negative_magnitude_to_ref_byte kept` (an integer TYPE holds the low bits, a flag holds 0 and 1), `arena_type_to_int integral` (signed or unsigned class: `char` and `wchar_t` are integer TYPEs, as in C99 and on the JVM).
- `admission.lm2`: an integer into an integer needs no row; a pointer into a number by the rows `@ → int` and `@ → size_t` (`addressed`); an integer written into a pointer keeps its low bytes (S4 gone). The phrase «a character is no integer» is gone from `same`: char and schar stay two TYPEs, they convert by the built-in conversion.
- `conversion_table.lm2`: the rows `@ → size_t`, `size_t → @`, `@ → int` with the bare pointer of the closed set; the header says the converter performs the conversion and checks nothing (K6).
- `static.lm2` (the old path): a record whose bound spelling is an integer without a suffix, or a narrow character constant, is open; two open sides are exact; a typed side by the usual conversions with the low bits; cast and conditional keep the low bits; `arithmetic`, `shifted`, `compared` are removed.
- `walk.lm2`: an integer that no TYPE has chosen (`WalkType bare`) takes the TYPE of its place at `:=`, the size_t of the row for a pointer place.
- Not done on purpose: `Printer literal` (a suffix by the TYPE gives C the same TYPE the open rule gives), `Walk number` first fit by value for hex and octal, the text of an open number in the walk.
- References: `typing-reference.txt` (head sentence; 17 records flip from refused), `static-reference.txt` (20 records change, 1 is new: `[1 << 40]int` is an extent, `[1 << 64]int` keeps the refusal), `walk-own-reference.txt` (+5, 2 changed), `physical.lm2`, `conversion_table.lm2` (the address rows, 32 to 37).

## 8. Results

Window 1 (17 December): reader wrong 0 (numbers 95 of 95), walk 137 of 137 own, kernel_lines 10 refused lines in the same two files, shadow TYPE-different 0, census 2592 lowered, 85 refused, 0 repaired, 0 newly refused. Window 2: binding, expression, lower_run, builder_pair and printer are byte-equal to main's own run in the same window; `lower` fails on main the same way (stage 4 of the translation check; the number of its repeated line «owner packet failed» is timing noise: 59, 61, 58 on main and 57, 59, 58 on the stack); typing PASS, static PASS, physical PASS, conversion exit 0; reader wrong 0, walk 80 equal and 0 different in the typing reference and 142 of 142 in the own one, shadow TYPE-different 0, census 2598 lowered, 85 refused (+6 = 9 new methods − 3 removed), 0 repaired, 0 newly refused. `z :uint8_t 300` holds 44 (the typing output prints `z :uint8_t 44U`), `z :@int -1` holds all ones (`18446744073709551615`); `[2147483647 + 1]int: z` allocates nothing.

## 9. Answers of Opus (17 December)

Q1 yes (decimal family, carrier by value, name without a suffix, the value as a number). Q2 yes (typed signed folds wrap, `-fwrapv`). Q3 NO: a character constant is open, as a digit spelling. Q4 yes (the operation stays, nothing is refused). Q5 yes. Q6 yes. §5 changed to the VALUE. The dump writes no suffix after the digits of a named decimal result (the name says how it is written), so the references are the same on LP64 and LLP64.

## 10. The questions as asked

Q1. The carrier of an open result, `longlong` or `ulonglong` by value, family decimal, name without a suffix: yes?
Q2. Typed signed operations fold with wrap (`-fwrapv`): yes, or stay?
Q3. A character constant is typed (C99 int), not open: yes?
Q4. `& ^ |` with a negative open operand stay as read in this slice: yes?
Q5. The results of comparisons and logical operations are open (0 or 1): yes?
Q6. Before E16 and E18 go I check `p := str`, `p = str` (pointers to two TYPEs) and `z :@byte "abc"` in the documents, as you wrote.
