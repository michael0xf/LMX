# The tables of bare numbers as they stand in the kernel — for fable_pc

The kernel's DESIGNATED one table is `lmx-dev/kernel-3/kernel/numbers.lm2:3–17` (rows 0–7, made on 17
December from the same words of the author; `dev/k3-frames/sonnet/NUMBER-TABLE-1217.md`). The four
tables below are the paths the callers follow TODAY — the builder and the fold do not ask Numbers yet;
that gap is what the work closes, and BARE-SPELLINGS-TABLE.md says which rows change.

Opus, 20 December: the fold does not change before your reading; this is the state of the kernel, with
the disagreements, so the one table can be weighed against the author's words. Every row names the
method that gives it, with file and line in `lmx-dev/kernel-3/`.

## The author's words that govern

- «Никаких привзок ни к какому int!» (22 November) and «просто брать самое большое и точное чтобы
  вычислять» (14 December; LMX_blog/2026-12-14-native-l2-checks-nothing.md:27): a bare number is not
  bound to an int; a group of such numbers is computed exactly, in the largest and most precise view.
- 17 December (LMX_blog/2026-12-17-author-numbers-table-overflow.md), on the rule to write into the
  documents: «выражение при подготовке графа вычисляется тем же группировщиком что и при
  интерпретации, как аналогичное скомпилированное в Си выражение (после трансляции, а не просто
  скопированное -- разумеется). То есть тут нет диллемы выбора типа так как тип определяется
  выражением. Для голых чисел я уже просил записывать правило в документации -- просто используем весь
  ассортимент максимальноточных типов которые есть в языке (там куча либ подключается). Делайте общие
  решения и не сводите все к какому-то одному типу.»
- Follow-up: «это вопрос решается небольшой таблицей и стандартной логикой выражений. Невозможно
  придумать универсальный тип для всех возможных числовых записей -- надо сделать максимально полную
  коллекцию возможных записей голых чисел и группировщик будет те группы, которые вычисляются, считать
  по стандартным правилам приведения соответствующих примитивных типов, в дальнейшем уже при трансляции
  транслятор опять вызовет группировщик и проверит больше -- то есть соответствие с переменными и
  пользовательскими функциями, по правилу "автоматически присвоенный тип автоматически же приводится к
  реально требуемому"».
- The spec carries it (html/LMX_semantics.en.md:181): «A table of bare-number spellings, as complete as
  possible, gives each spelling written without a suffix an automatically assigned type that holds it
  exactly, among the machine integers and floating-point types, `bigint`, `decimal` and `real`. The
  grouper computes the groups that can be computed by the standard conversion rules of these primitive
  types. At translation the translator calls the grouper again and checks more … an automatically
  assigned type is automatically converted to the type actually required.»
- Overflow wraps (17 December: «переполнение используется в алгоритмах везде»); the kernel keeps the low
  bits (Static's `wrapped`, static.lm2:577).

## The four tables as they stand

### T1 — the reader's integer table: `Literal\arena_radix_value_suffix\target` (literal.lm2:259)

The TYPE of an integer numeral from its radix, value and suffix, the first of six ranks whose width
holds the value:

| spelling | TYPE |
| --- | --- |
| decimal, no suffix | int → long → longlong; beyond longlong: **no TYPE** (the record stays a `literal_spelling`) |
| decimal with u/U | uint → ulong → ulonglong |
| decimal with l, ll, lu, llu … | the signed and unsigned ranks from the suffix's rank up |
| hex/octal, no suffix | int → uint → long → ulong → longlong → ulonglong |
| hex/octal with a suffix | as the suffix says, from its rank up |

Who calls it: the builder's settling of a bare numeral that no operation waits for
(`Literal\arena_literal\typed` → `Literal\arena_literal_text_count\integer`, literal.lm2:288; the
builder settles at builder.lm2:60–81, 645, 871) — beyond longlong a decimal numeral keeps no record;
and the fold's `known` for a **suffixed** numeral (fold.lm2:251–253).

### T2 — the reader's floating table: `Literal\arena_literal_text_count\floating` (literal.lm2:298)

| spelling | TYPE |
| --- | --- |
| `f`/`F` | float |
| `l`/`L` | ldouble (16 bytes) |
| none (decimal or hex fraction) | double — the system word `double` names the TYPE `real`, sizeof(double) (types.lm2:21, :344) |

Family decimal; the value is the spelling read by its suffix (`Literal\text_count_value\floating`: a
number with no suffix is read as a double). Who calls it: the same builder settling as T1 — this is
what the numeral `4.0` becomes in a graph: **decimal-family over real, 8 bytes**.

Beside it stands the declared-place read, a rule about places, not about bare spellings:
`Literal\arena_type_text_count_negate\written` (literal.lm2:359). Where the destination TYPE is known
(`x :ldouble 0.1`), suffixless digits are read **at the place's precision** — «no double stands between
the digits and a float or an ldouble» (its comment; precision 0/1/2 by the width); a written suffix
names the TYPE of the literal and the place takes that value. The spec keeps this too (:182–183).

### T3 — the fold's integer carrier: `Static\arena_negative_magnitude_to_ref_lmx\holding` (static.lm2:236)

The first of int → long → longlong → **ulonglong** whose width holds the sign and magnitude, by the
widths of the target, for a value of ANY radix — there is no decimal restriction, and ulonglong
receives every value above the greatest long long. 0 where none holds (a negative below the least long
long). Who calls it: the fold's `computed` (an open operand beside a typed one, fold.lm2:141–143), the
fold's `finished` (an open result, fold.lm2:592–595), the fold's `known` (an old decimal-family record,
fold.lm2:271–272), and Static's `typed` (an open side of an expression under Typing, static.lm2:632–634).

### T4 — the fold's floats: no table (fold.lm2:163–203)

Every operand must be OPEN: a numeral with a suffix or a TYPE is refused (fold.lm2:180,
`first\type != 0` — «an operand with a suffix or a TYPE stay as read»). An operation of open numbers is
computed **exactly** — a sign, a coefficient of at most 64 bits, a decimal exponent (fold.lm2:405–576)
— never in the long double of the host. The result is a record of the decimal family over ldouble
(**16 bytes**), named by its exact decimal (`1.5 + 2.5` → name `4.0`); the record's stored value is
that spelling read at ldouble precision, and a place that consumes it reads the digits of the name at
its own precision (types.lm2:1106, FLOAT-FOLD-1217). The result is OPEN: it carries no chosen TYPE.

## The disagreements, row by row

| # | spelling / value | T1/T2 (the reader) | T3/T4 (the fold) | where it shows |
| --- | --- | --- | --- | --- |
| 1 | bare decimal above longlong, e.g. `18446744073709551615` | **no TYPE** — the numeral keeps no record (literal.lm2:288 returns the spelling) | ulonglong: the exact result of `… - 1` becomes decimal-family over ulonglong, named `18446744073709551614` | the pair's I cell (corpus 1450): «the bare text of its name is a `literal` with no record of the value» |
| 2 | bare hex/octal above longlong | ulonglong (T1 walks the unsigned ranks) | ulonglong (T3) | agree |
| 3 | a bare floating numeral, e.g. `4.0`, `0.1` | **real, 8 bytes** (double), value read as a double | the fold's result over such operands: **ldouble, 16 bytes**, exact | the pair's R cells (corpus 1431, 1432, 1465–1479): `1.5 + 2.5` is decimal→open16 while its canonical name `4.0` reads as decimal→real |
| 4 | a floating operand with a suffix or a TYPE (e.g. `4.0L`) | a decimal-family record of its TYPE (T2) | **refused** as an operand — the operation stays (fold.lm2:180) | `4.0L + 1.0` does not fold at all |
| 5 | a character constant (`'a'`) | the quoted record of `char` (or `wchar_t`), T2's quoted branch | **open** — the fold computes it exactly as an integer of no TYPE (fold.lm2:273–277) | `'a' + 1` folds open, though the record of `'a'` has a TYPE |
| 6 | the exact integer result vs its canonical numeral | `2 + 2` → decimal-over-int named `4`; the numeral `4` reads as decimal-over-int | agree | the pair's settled rule equates them |
| 7 | `1 << 63` | the result: decimal-over-ulonglong (open8) named `9223372036854775808` | the numeral `9223372036854775808`: **no record** (T1, row 1) | the pair's I cell (corpus 1447); `9223372036854775808ULL` (with suffix) reads as ulonglong — «has the TYPE and the value of `1 << 63` and another name» |
| 8 | the least long long: `-9223372036854775807LL - 1` | the fold's result: TYPE open8 (the ulonglong carrier), named `-9223372036854775808LL`; the name's text parses as a negation over a numeral T1 refuses (decimal with LL above longlong) | the TYPE C's own rules give the expression is long long | the pair's S cells (corpus 1444, 1456) |

## What the one rule has to decide (weighed against the author's words, not mine)

1. **The floating branch of the table.** «Холds it exactly» among float/double/ldouble/`bigint`/
   `decimal`/`real`: no machine TYPE holds `0.1` exactly; `decimal` does (as a concept — the kernel has
   the decimal family, not yet a `decimal` TYPE; the fold's exact-decimal result over ldouble is the
   nearest thing in the kernel today). T2 gives every suffixless floating spelling a double — a binding
   the author's «не сводите все к какому-то одному типу» may refuse; T4 keeps the value exact and the
   TYPE open. The 19's disagreement is exactly this row: the result (16, exact) and the numeral read
   from its canonical name (8, double) must become ONE shape by ONE rule.
2. **The integer branch beyond the machine widths.** T1 stops at longlong for a decimal and refuses
   (C99's walk); T3's ulonglong receives everything above the greatest long long. The author's table
   names `bigint` among the types — the kernel has none yet; while it has none, holding's ulonglong is
   the widest exact integer carrier the kernel has.
3. **Whether the walk order of T1/T3 (int → long → longlong) is the table's order at all**, or only a
   special case of «the first TYPE that holds it exactly»: both walks agree on every value the three
   signed ranks hold; they differ only at row 1.
4. **Character constants**: open (the fold's view) or of their record's TYPE (the reader's view).
5. **The declared-place read stays as it is** — it is the rule about places («the initializer is read
   directly at ldouble precision», :182), not the table of bare spellings; T2's floating branch and the
   place rule must not be confused when the table changes.

The tables live in `Literal` (T1, T2), `Static` (T3) and `Fold` (T4). Whichever TYPEs the one table
gives, the fold's result rule stays the author's: compute exactly («самое большое и точное»), the
result TYPE by the standard conversions of the operands' TYPEs, and the numeral of the canonical name
read back into the same shape.
