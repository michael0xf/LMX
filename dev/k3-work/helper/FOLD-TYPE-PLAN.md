# The fold's TYPE selection (opus, 20 December) — the plan

STOPPED before any edit: the author's words decide, not C99's table of literals — the exact computation
stays, a bare spelling gets an AUTOMATIC type from ONE table, and one constructor makes the record both
the Reader and the fold call. The plan below is superseded by opus's ruling; the tables as they stand
are in BARE-NUMBER-TABLES.md, the proposed rows in BARE-SPELLINGS-TABLE.md.

BASE eaab90dd11b658273da5f79e7a319aff1dfb7962. Working copy: `dev/k3-work/helper/kernel-3/kernel/fold.lm2`.
Opus's order: the fold's result TYPE = the TYPE that C's usual arithmetic conversions give for the
operands' TYPEs; a numeral without suffix takes its TYPE by the table of bare spellings first
(html/LMX_semantics.en.md:181); no second table of rules.

## Where the fold picks the TYPE today

1. `Fold\list_values_slot_operand_to_int\computed` (fold.lm2:103) — integers:
   - one operand: open (type 0) → `Static\arena_code_operand_result_to_int\exact`, the result OPEN;
     typed → `Static\arena_type_to_ref_lmx\promoted`.
   - two operands: both open → `Static\arena_code_left_right_result_to_int\exact`, the result OPEN;
     else an open side takes `Fold\arena_value_to_ref_lmx\carrier` = `Static\arena_negative_magnitude_to_ref_lmx\holding`
     (static.lm2:236: int → long → longlong → ulonglong), then UAC `Static\arena_left_right_to_ref_lmx\arithmetic`,
     the promoted left side for a shift, int for a comparison and the logical signs.
2. `Fold\list_values_slot_operand_to_int\real` (fold.lm2:166) — floats:
   every operand must be OPEN (line 180: `first\type != 0` refuses — a suffix or a TYPE stays as read);
   computed exactly as a decimal; the result is a record of the decimal family over ldouble (16 bytes),
   named by its exact decimal. `0.1 + 0.2` folds to exact 0.3, not to what C99 gives.
3. The table of bare spellings the READER uses (the one table the spec names):
   - integers: `Literal\arena_radix_value_suffix\target` (literal.lm2:259) — a decimal without u walks
     int → long → longlong only (C99 6.4.4.1); hex/octal walks the unsigned ranks too;
   - floats: `Literal\arena_literal_text_count\floating` (literal.lm2:298) — f → float, l/L → ldouble,
     no suffix → double. The builder settles a bare numeral by it (`Literal\arena_literal\typed`).
   The two tables DISAGREE at a bare decimal beyond longlong: the reader gives no TYPE (C99), Static
   `holding` gives ulonglong.

## The change (fold.lm2 only; Static, reader, literal, printer untouched)

- `known` (list_slot_value_to_int\known): a bare numeral takes its TYPE from the reader's table
  (`Literal\arena_radix_value_suffix\target` for rows 1–3; the floating branch of
  `Literal\arena_literal_text_count` for rows 4–6 — float/double/ldouble by the suffix). A numeral the
  table gives no TYPE leaves the value not known, so the operation stays as read. A record of the
  decimal family keeps its carrier (`Static\…\holding`) — old graphs still fold. A typed floating
  record becomes known (its value is read from the record; today it is refused).
- `computed`: the open/exact branches go; every operand has a TYPE, so the typed path is the only one
  (UAC / promoted left / int, the wrapped low-bits arithmetic of Static).
- `real` (rewritten): read each operand at the precision of its own TYPE
  (`Literal\text_count_precision_value\floating` — suffixless digits read at 0/1/2; a typed record's
  value from its storage), the operation computed in the UAC result type by C (`+ - * /`, the six
  comparisons, `! && ||`, unary `+ -`); `% << >> & ^ | ~` on a float, a division by zero and a result
  that is not finite (`v != v || v - v != 0`) stay as read. The result is a plain typed record
  (`Records\arena_description_source\write`), named by the printer's canonical spelling — the fewest
  digits that read back as the value (`Memory\buffer_count_precision_value\digits` + the parse-back
  search, Printer\state_place_type_hex\floating's rule), with the suffix of the TYPE (f, L; none for
  double). A comparison and the logical signs give an int.
- The exact-decimal float machinery (`Fold\value_to_int`, `magnitude_count_to_int\scaled`,
  `code_left_right_result_to_int\real`, `arena_value_to_ref_byte\real`, `real_spelled`) loses its
  callers and goes, with the header rewritten to the new rule.

## Consequences I proceed on (opus may overrule)

- `0.1 + 0.2` folds to `0.30000000000000004` of TYPE double (C99), not to `0.3`: the exact-decimal
  value gives another double than `double(0.1) + double(0.2)`. The author's 14 December «брать самое
  большое и точное чтобы вычислять» governed open numbers; after this change no operand of an
  operation is open, and :181 says the result is what the compiled expression gives.
- `1 << 63` stays unfolded: the operands are int and int, the shift's TYPE is the promoted left side
  (int), and the count 63 is not below its width — «a shift by a count that the width does not allow»
  stays as it was read. No low-bits fold is invented for an undefined operation.
- `-9223372036854775807LL - 1` folds to `{longlong -9223372036854775808}` named
  `-9223372036854775808LL` — the TYPE C gives, which today's open8 is not.
- A printed `-0.0` (unary minus over `0.0`) may be named `0.0`: the printer's parse-back compares
  numerically and `-0.0 = 0.0` holds. Printer-level, noted, not fixed here.

## The one fork to opus (sent, waiting)

A bare DECIMAL integer whose value no signed TYPE holds (`18446744073709551615 - 1`): the reader's
table gives no TYPE, so the operation stays unfolded (C99 6.4.4.1); Static `holding` gives ulonglong,
so it folds to `18446744073709551614ULL`. Recommendation: the reader's table — one table, C99; hex
keeps ulonglong either way. Static `holding` then keeps serving only the old decimal-family records.

## Proof

`lmx-dev/kernel-3/tests/fold.lm2` + `fold-reference.txt` (the ExpressionCheck matcher, typed = 2, the
static print): the 19 of coder's pair (kinds R, I, S) and the basic integer folds, the expected TYPE
and name written from C99 by hand; then reader_check, kernel_lines and printer by the bootstrap
(bootstrap-check.json inputs kernel + tests); generations.
