# The one question about an operation: sign, form, operand TYPEs → T, implementation, result TYPE (texts, 23 December 2026)

Slice 1 of `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md`. **Accepted by fable_pc and `opus`** the same day. `S` is `html/LMX_semantics.en.md`, `K` is `lmx-dev/kernel-3/kernel/`. **D** is mine.
The kernel was read, not run; the C values were asked of the C compiler of this Mac (LP64, `-fwrapv`).

**What the author did not name:** the record of the answer. The table of common TYPEs he has named: «Таблицы подобных таблице конвретации вы можете создавать сколько надо». The mark «as written» on an operand is his «автоматически присвоенный тип» as a fact about it. No new table: the kind of a sign moves into the row the table has.

## His sentences

- `LMX_blog/2026-12-23-operator-implementation-by-type.md`: «Оператор принимает тип выражения и не привязан возвращаемым типом к чему-то одному».
- S:181 «The builder computes an expression with the same grouper and the same operation rules as the interpreter. Its result is the one that the same expression gives after translation, compiled as C99 … The TYPE of
  a result is therefore the TYPE the expression gives». The table of bare spellings «gives each spelling written without a suffix an automatically assigned type that holds it exactly», and that type «is
  automatically converted to the type actually required».
- S:607 «The common type is determined from available operands by the ordinary rules, including contextual literal conversion.»
- S:2312 «the result keeps the low bits, so with `a :int 2147483647` the sum `a + 1` is `-2147483648`».

- The machine's operation as the base case: «все встроенные математические операторы имеют привелегию которую не имеют кастомные операторы. Построитель графа знает встроенные в ядро операторы»
  (`LMX_blog/2026-12-12-type-counts-template-structure.md:105`). A program's own implementation of a sign the kernel has is meant by him: «все операторы мы будем делать расширяемыми» (`2026-12-08-square-operation-first.md:30`).

## (a) Who decides today

There are two rules, not three. **The fold and the interpreter already ask one method**, `K static.lm2:903` `arena_sign_left_right_result_to_int\applied` (`fold.lm2:134, 151`; `interpreter.lm2:672, 1075`): it chooses
the TYPE and computes the value. **The walk has its own rule**: the kind of a sign by its spelling (`walk.lm2:1772`, written into the rows at `:37`, which the table itself leaves 0, `operations.lm2:199`), `infix`
(`:1948`), `prefixed` and `suffixed` (`:1898`, `:1928`), `conditional` (`:2008`), `promoted` (`:1858`). Both end in the same two helpers, `static.lm2` `promoted` and `arithmetic`.

Beside them, pieces that decide alone: the fold's conditional (`fold.lm2:166`), the interpreter's pointers (`interpreter.lm2:511`) and its short `&&`, `||` (`:645-656`).

**A third copy is dead:** `static.lm2` `binary` (`:612`), `typed` (`:629`), `unary` (`:524`), the conditional (`:484`) and the cast are called by no file of the kernel, only by `tests/static_rules.lm2`, which therefore proves a rule that
nobody uses.

| Signs | The walk | The fold and the interpreter | Agree |
| --- | --- | --- | --- |
| `+ - * / % & ^ \|` of numbers | the usual conversions of the promoted sides; `% & ^ \|` integers only | the same helper | yes, but 1 |
| `<< >>` | the promoted left side, integers only | the same | yes, but 1 |
| `= != < <= > >=` of numbers | `int` | `int`; where both sides are open, open | yes, but 1 |
| `&& \|\| !` | `int` | `int`; open where both sides are open or the left side decides | no: 2 |
| `?:` | one TYPE of both arms: that TYPE; else the usual conversions | the fold: always the usual conversions; the interpreter: refuses | no: 3 |
| `op=` | the TYPE of the place, where `a op b` has one | `a op b`, then stored in the place | yes, as their `op` |
| `++ --`, unary `+ - ~` | the place's TYPE; the promotion | the low bits of the place; the promotion | yes; a `bool` stepped past 1 is refused by the interpreter |
| `+ -` with a pointer | moved, or `ptrdiff_t` | the interpreter: refused | narrower |
| comparison of pointers | all six; any integer as written is an address | the interpreter: `=` and `!=` only, and 0 only | narrower |
| a fraction beside a typed number | takes its floating TYPE, `double` beside an integer | the fold leaves it, the interpreter refuses | narrower |
| `wchar_t` | promoted by rank to `int` | left, refused | narrower |
| `** -> :: .: **=`, `[op]` | no TYPE, refused | none | yes |

«Narrower» gives no wrong value. Three places do:

1. **A bare hexadecimal or octal number loses its row.** The table gives `0xFFFFFFFF` the TYPE `uint` (`numbers.lm2:10`), and the walk takes it. `applied` asks `carrier`, which knows only the decimal row, and gets `long`.
   `0xFFFFFFFF + 1U`: the fold makes 4294967296, C gives 0. `0xFFFFFFFF + a` with `a :int 1`: the interpreter 4294967296, native 0.
2. **The interpreter gives two answers to one expression.** `(a || b) + 2147483647`: with `a` = 1 the left side decides, the 1 is open, and the sum is 2147483648; with `a` = 0, `b` = 1 it is an `int`, and the sum is
   −2147483648. C gives −2147483648 both times.
3. **The conditional of two `char`** is `char` for the walk and `int` in C99 (6.5.15) and in the fold. No place receives another value; it shows where the TYPE itself is asked: `type(c ? x : y)`, and T of `1-CALL-RESULT.md`.

One more, inside the walk: `1.0 / 3.0` is `ldouble` and `1 / 3.0` is `double` (`decide`, `walk.lm2:2055`); C gives `double` to both. I did not follow it into the printed text; it is the author's «самое большое и точное» for open numbers
or a slip. A difference found, kept here so that it is not lost: `1.0 / 3.0` → `ldouble`, `1 / 3.0` → `double`. It is not for this slice.

## (b) The method

It stands in `K operations.lm2`: the question is asked about an operation, and the rows of the signs and their kinds are there. The table fills `kind` itself.

```text
Operations\arena_sign_use_left_right_answer_to_int\typed
    arena  sign :@ExpressionSign  use (infix, prefix, suffix)  left right :@OperandAsked  answer :@OperationAnswer
OperandAsked:     type      the TYPE; for a number as written, that of its ROW of the table, the radix counted
                  written   0 typed, 1 an integer as written, 2 a fraction as written
OperationAnswer:  common    T: the TYPE both sides are converted to, an `lmx` descriptor read from the table of pairs; for a shift the promoted left side; 0 where the sides stay as they are (a pointer moved)
                  method    the implementation: 0 the machine's own operation, else the Structure of the method (always 0 in this slice);
                            later found by the ordered pair of the operand TYPEs first, and by `common` where no branch stands for the pair
                  result    the TYPE of the result
                  rule      the rule in words, for the refusal, as `state\rule` has it today
returns           0 answered; 1 refused by a rule; 2 not written yet; 3 open: both sides as written, computed exactly
```

- It reads no graph, no slot and no value, so the three can ask it alike. «Is the left side a place» stays with the walk.
- `common` is there because a comparison is made in one TYPE and answers another; today `static.lm2` finds it a second time (`wrapped_compared`).
- The conditional asks the same method with the sign `?:`: its two arms are `left` and `right`. For two `char`, `common` is `char` and `result` is `int`: two questions, two answers. So `type(c ? x : y)` is `int`, as the compiled
  expression is, while T of `1-CALL-RESULT.md` for two actuals `x y` of `char` stays `char`: no operation is done there.
- `@` before and after, and the step of a path, are of places, not of values: they stay outside.

## (c) The order

Each step is one commit. The proof of 1-5: the kernel's C, generation 2, byte for byte as before, and the named tests.

1. The table gives each row its kind; the walk's `kind` by spelling goes.
2. `typed` with the walk's rule as it is; the walk's `infix`, `prefixed`, `suffixed`, `conditional` ask it. The walk is first because the printed C hangs on it. Tests: the refusals of operands.
3. `applied` asks it and keeps only the computing: the fold and the interpreter move together. What differs (1, 2) is kept by the caller, in one line each that names it. Tests: `fold`, `fold_random`,
   `interpreter_check`, `interpreter_random_s1-s3`.
4. The fold's conditional and the interpreter's pointers ask it; «narrower» stays a refusal «not interpreted yet».
5. The dead copy goes; the cases of `tests/static_rules.lm2` are asked of `applied`.

Then, each a commit of its own with a case that is red before it: 1 the row's TYPE instead of `carrier` (`opus` sends it to coder at once, before the steps); 2 every comparison and logical sign gives `int`, between two open numbers,
in a short `&&`, `||` and between pointers too; 3 the conditional of two narrow TYPEs is `int`. These may change
a C text, so their proof is the acceptance and a fixed point. No number from 0x80000000 to 0xFFFFFFFF stands in the code of the kernel (a text search), so I expect 1 to leave its C as it is.

**The table of common TYPEs.** The author, 23 December (`LMX_blog/2026-12-23-common-type-is-lmx-tables-are-ours.md`): «Общий тип это lmx -- дескриптор любого общего типа … в конкретных выражениях нам достаточно опираться на имеющиеся типы и на
таблицу конвертации». So `common` comes from a table of pairs of TYPEs, ordinary data beside `conversion_table.lm2`, and no rule of the language decides it for a pair C does not have. Its rows: for two machine TYPEs C99's usual
conversions; for a pair with `decimal`, `real` or `bigint` rows we write, by his hint «если нецелое то наиболее вместительный нецелый». A pair without a row is refused, «no common type in the table for A and B», and a row mends
it. Numbers as written are unchanged.

It is **a step of its own, 6, after the five** (D), not a part of step 2: until then `typed` asks `promoted` and `arithmetic`, whose answers the kernel's C is made of, so steps 1-5 stay a pure move. Step 6 puts the rows for the
machine TYPEs in, and its test asks both, the table and the two helpers, about every ordered pair of the system TYPEs and wants one answer; then the helpers go, and the C is byte for byte as before. Two things for its writer:
- the rows belong to a target: `long` with `uint` is `long` where a `long` has 8 bytes and `ulong` where it has 4, so the table is filled from the widths of the target, as `Types` is, and is proved for each;
- `wchar_t` is a pair like the others, which ends its special case.

**The smallest first step:** 1.

## Decided by fable_pc

A comparison or a logical sign of two open numbers gives `int`: `(1 < 2) + 2147483647` is −2147483648, as in C. The result TYPE is said by the implementation (S:181); «open» is a property of a number as written, and a truth value
is no written number. It changes the fold, so it is a commit after step 5, and it removes place 2 as well.
