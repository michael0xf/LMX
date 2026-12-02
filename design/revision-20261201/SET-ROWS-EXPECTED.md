# The set under the revision of 1 December: rows whose expectation the revision changes

Opus, 2 December 2026. The author's revision (`docs/spec/REVISION_2026-12-01_LMX.md`) changes outcomes of some set
programs by rule. This file records those rules before the runs that measure them, the same way as
`design/pointer-forms/POINTER-LEAF-ROWS-EXPECTED.md`. A row is entered with its rule BEFORE the run that shows it;
the runs only check the rows against their rules.

## Rules

1. **No overload choice by argument types** (`LMX_semantics.en.md#declaration-selection`, point 1: "Same-named
   Structures remain distinct and must be selected explicitly by index … Argument types do not choose between them";
   point 5: "An error does not try another target"). A call through a bare name over two or more same-named
   Structures selects no target: it is ambiguous and refused, as every ambiguity is. The program that meant one of
   them writes `S\[N]f(...)`.
2. **Two distinct same-named variable declarations on one level are forbidden** (REVISION §4). A program that writes
   them is refused at the second declaration; the repeated execution of one declaration is not affected.
3. **`copy` is shallow** (REVISION §1): the receiving slots hold the same stored addresses; a write through a shared
   target is visible through both. Where a row expected a deep copy from `copy`, the outcome changes; `merge` keeps the
   deep copy.

## Rows

| row | rule | old expectation | expectation by the rule |
| --- | --- | --- | --- |
| `c6_receiver_result` | 1 | the `int` overload of `f` chosen, `r` 2 | the call `f(length(Made))` over two `f` is refused |
| `c6_no_effect_no_pair` | 1 | no signature admits the actual `tick()` (`f(@: s)`, `f(@: s; @: t)`): refusal 4, `seen` 0 | the call `f(tick())` over two `f` is refused as ambiguous, in all three modes, before any actual is evaluated: `seen` 0. Measured on pf07j: the dump equals the .expected; the interpreter answers 3 (the ambiguity's answer) where the old row said 4; native and forced stop at that call (`R0 was stopped: its turn failed`), which is the same refusal -- only the interpreter's letter changes |

Rows found later are added here with their rule before the run that measures them.
