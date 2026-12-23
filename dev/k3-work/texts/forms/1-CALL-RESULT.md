# 1. `call_result`: the call of a method with `return: T` (texts, 23 December 2026)

Blocks 69, 70, 71, 74. `S` is `html/LMX_semantics.en.md`. **D** is mine, not his. The kernel was read, not run.

## His sentences

- S:422 «T's value describes the type of arg and the result … `return: T` does not mean an `lmx` result.»
- S:607, which input is automatic: «an `lmx` input whose name another input of the same DATA uses as its type, in any type spelling: `left :T`, `T: left right`, `items :[]T`,
  `p :@T`. `return: T` alone does not make it automatic». «Only the arguments that fill inputs of the type `T` determine it». «if no argument fills an input of the type `T`, the
  call names it, `T := type(x)`. The automatic input takes no position in an ordinary call.»
- S:607, its value: «The common type is determined from available operands by the ordinary rules, including contextual literal conversion.»
- S:229 «An argument is converted to the input type before the body executes; the result is converted separately to the receiving place’s type.»
- S:3381 «generated C function signatures are determined by actual calls … Different admissible argument sets may therefore have different native signatures. A known call invokes its C
  function directly». S:1123 «Native variants belong to the selected target».

## What the method takes and gives in C

One C function for each pair (method, T) that the calls reach (D, from S:3381). The inputs of the TYPE T and the result have the C type of T. `T` itself is no formal: it is known in the
whole function. The mask `lm_absent` stands where it stands today.

```c
int    l_Identity_identity__int_<hash>(int arg);        /* got :int Identity\identity(5)            */
double l_Identity_identity__double_<hash>(double arg);  /* x :double 2.5, then Identity\identity(x) */
```

What grows is the number of signatures the calls ask for, not the graph. No rule of his is against it: «Я не вводил ограничение на число генерируемых Си функций из метода LMX»
(`LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:34`).

The name, by `kernel/l1_cname.lm2` (`l_`, the readable part of the path, `_`, the hash of the whole path). **As written by examples (7d7b2508e), in place of what this page said first:** the group stands in the path as `lmw_<TYPE>_<name>`, `lmw_int_Identity`, `lmw_ptr_char_Identity`, `ptr_` for each `@`. The definition is named by the writer of L1
from the path in the unit's own text, where a space cannot stand, so the call and the definition hash one and the same path. The TYPE is the description's system name, not the word of the source, so two spellings of one description give one function. Two pairs never meet: T is a machine TYPE or pointers to one, and no system name begins with another one and `_`.
**When T may be a pointer to a Structure of the source** (15 today), this has to be looked at again: `@A` with the group `B_C` and `@A_B` with the group `C` would both be `lmw_ptr_A_B_C`, and two Structures of one name in two modules would be one. Every other method keeps the
name it has, so what is taken from the kernel by name (`splice.lm2`) does not change.

## What is known at translation

T of each call, from the TYPEs of the actuals that fill inputs of the TYPE T:
1. one TYPE among them: that TYPE (`char` stays `char`, D); 2. different machine TYPEs: C's common type; 3. a bare number takes the TYPE of the typed ones; all bare: the type of the table of
spellings (`numbers.lm2`), for `2, 3, 4` it is `int`; 4. `T := type(x)`: the declared TYPE of `x`.

This is step 1 of fable_pc's OPERATOR-BY-TYPE-20261223.md («the TYPE of the expression»): one method of the kernel answers both, not two.

`return: type(sample)` (71) is no such case: `sample :double` is declared, so its TYPE is known without a call, there is one function, and `sample` is an ordinary FIRST input.

## Where in the kernel

- `walk.lm2`, `state_group_to_ref_lmx\result` sets `stepped` where the head of `return:` is no TYPE it knows; the call then refuses with `call_result` BEFORE its actuals are walked. T needs their
  TYPEs, so the refusal moves behind them.
- `state_slot_origin_to_ref_lmx\head` is where a TYPE word is resolved: there the name of the automatic input gives the T of the function being written, and `type(name)` the declared TYPE.
- The table of reached methods has a row for a method; it needs a row for (method, T), and the body is walked once for each.
- `left = nil` (74): the kernel knows no `nil` yet. It is NOT the bit of `lm_absent`: «omission and an explicit `nil` are different» (S:3522), an omitted side of a registered form «receives `nil` and
  remains unsupplied for `required`» (S:609). So an input has two facts, supplied or not (`lm_absent`, for `required` and the sources of S:3514) and `nil` or not (for `= nil`). An explicit `nil` is supplied
  and `nil`; an input left out that took its declared value is unsupplied and not `nil`; the omitted side of an operator form is unsupplied and `nil`. An input by value that the body compares with `nil`
  needs the second fact beside it. How it is passed is for slice 3 and is not designed here.

## Refused by name

By his sentence, into `errors`: no argument fills an input of the TYPE T and the call does not name T; T given by position (an extra argument).
Not written yet, into `unwritten`: `call_result decimal` (also `real`, `bigint`: no C type), as in `Identity\identity(2.5)`; `call_result structure`, T a Structure by value; `call_result reference`, a call
through a pointer; `call_result run`, T from an `lmx` whose value only the run knows. `required` in CODE (74) keeps its own refusal, `call_method required`.

## Cases

| Block | Call | Value |
| --- | --- | --- |
| 69 | `got :int Identity\identity(5)` | 5 |
| 69 | `x :double 2.5`; `Identity\identity(x)`, in one program with the row above | 2.5; two C functions |
| 69 | `got :int Identity\identity(x)` | 2: the result is converted separately, by the row `double` → `int` of the conversion table (`conversion_table.lm2:200`, «trunc»); without the row a refusal (S:209) |
| 69 | `Identity\identity()` | refused, `errors` |
| 70 | `Arithmetic\calculate(2, 3, 4)` | 10 |
| 70 | `h :double 0.5`; `Arithmetic\calculate(h, 3, 4)` | 5.5: the bare 3 and 4 become `double` |
| 71 | `LikeSample\identity(0.0, 2.5)` | 2.5 |
| 74 | `operators\acceleration(8, 3)` | 16, once `nil` and `required` in CODE are written |

The values are mine from his rules; the book gives none for these calls. **The program `e071` is wrong:** `LikeSample\identity(2.5)` fills `sample`, the first input, and leaves `arg` without a value.

## Slices, in the order of `opus`

1. 71 alone: `type(name)` as a TYPE head; no variants. 2. 69 and 70: T, the pair (method, T), machine TYPEs. 3. 74: `nil`, after `required` in CODE.

## The common type where C has none

Answered by the author on 23 December (`LMX_blog/2026-12-23-common-type-is-lmx-tables-are-ours.md`): it is read from a table of pairs, which is ours to write ([OPERATION-QUESTION.md](OPERATION-QUESTION.md), the table). Rule 2 above
asks the same table; for machine TYPEs its rows are C's.
