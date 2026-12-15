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
2. **Check declarations when compiling or executing a call** (REVISION §4, clarified 3 December). Two distinct variable declarations of the same name at one level in its DATA or CODE are an error. One source declaration may execute repeatedly. Every occurrence can be stored in the pure graph and read by index. The build refusals recorded below are measurements from 2 December. [Current examples](../../docs/spec/LMX_semantics_guide.en.md#graph-field-occurrences)
3. **`copy` is shallow** (REVISION §1): the receiving slots hold the same stored addresses; a write through a shared
   target is visible through both. Where a row expected a deep copy from `copy`, the outcome changes; `merge` keeps the
   deep copy.
4. **One actual sequence, no second reading** (REVISION §2 and §4; `LMX_semantics.en.md#declaration-selection`,
   points 3 and 5: "An error does not try another target or another interpretation of the same actuals"). An
   anonymous group is an LMX array. A link to data preserves its target as one group. An atomic group can supply its atom when the receiving position requires a value. The old rule that
   a single Structure argument is read both whole and opened, and that two admitted readings make the call ambiguous,
   is removed.

## Rows

| row | rule | old expectation | expectation by the rule |
| --- | --- | --- | --- |
| `c6_receiver_result` | 1 | the `int` overload of `f` chosen, `r` 2 | the call `f(length(Made))` over two `f` is refused |
| `c6_no_effect_no_pair` | 1 | no signature admits the actual `tick()` (`f(@: s)`, `f(@: s; @: t)`): refusal 4, `seen` 0 | the call `f(tick())` over two `f` is refused as ambiguous, in all three modes, before any actual is evaluated: `seen` 0. Measured on pf07j: the dump equals the .expected; the interpreter answers 3 (the ambiguity's answer) where the old row said 4; native and forced stop at that call (`R0 was stopped: its turn failed`), which is the same refusal -- only the interpreter's letter changes |
| `receiving_whole_read` | 4, and rule 5 of `POINTER-LEAF-ROWS-EXPECTED.md` | the group is read whole and opened, both admitted: ambiguous, 3, `calls` 0 | the group `(const: (@: value Model); int: other 1)` is one actual and fills `value`; `other` is not supplied; `take` runs (`calls` 1) and `return: other` reads a place without a value: absence, answer 5. Entered after pf07n's run showed it (the rule was in force from the revision of 1 Dec; the row was not enumerated before) |

Rows found later are added here with their rule before the run that measures them.
