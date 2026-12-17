# The text of an open floating number (17 December 2026, sonnet): item 2b

A design note before the code, as FLOAT-FOLD-1217 was. Opus asked for it on 17 December after the fold of floating numbers was run (S78 to S80) and the dump of the tests was made to write what the Printer writes (2a, `e171cc447`). The answers of Opus to the two questions of §6 are in §7.

## 1. The gap

Two kinds of number are open to the operation or the place that takes them (FLOAT-FOLD-1217 §1, 03-KERNEL-3-ARCHITECTURE «Числовой операнд и заполнение места»): a floating number written without a suffix (`0.5`, `1e3`), and a floating result of the fold, a record of the decimal family over `ldouble` named by its exact decimal (`0.3`). The TYPE walk gives each of them its TYPE: `double` beside any operand but an `ldouble`, `ldouble` beside an `ldouble` or alone, the TYPE of a floating place at `:=` (`Walk state_left_right_to_int decide` and `placed`). Two places write them as text and neither does it right yet:

- the kernel Printer (`Printer state_value literal`, which also writes the text of the old Lowerer) writes a record by its TYPE: a fold result is an `ldouble`, so it is written by its `ldouble` value with the suffix `L`, `0.3L`. In toLmx and in the round trip of the Printer that reads back as a typed `ldouble`, not as an open number. The old Builder makes no such record (it folds no floating number, and its `widest` has no name), so the old path is not hit; the fold of the reader is the only source;
- the walk's text (`Walk state_slot_text_to_int spelled`) notes the form `floating_precision` for a spelling without a suffix and writes nothing: they are the seven `P` lines of the shadow, TYPE given and text not.

## 2. The rule

The text of an open number is what makes a C compiler read the number as the walk's TYPE says, and what reads back as an open number in toLmx:

| where | text |
| --- | --- |
| toLmx, the Printer's round trip | the NAME of the record, no suffix: `0.3`, `4.0`, `1e21` |
| C text beside an operand of any TYPE but `ldouble` | the digits read at `double` precision, no suffix (C reads an unsuffixed constant as a `double`) |
| C text beside an `ldouble`, or alone | the digits read at `ldouble` precision, suffix `L` |
| C text at `:=` to a floating place, as an argument or a declared value of one | the digits read at the precision of the place, suffix `f`, none, or `L` |

The digits are read ONCE at the precision that the walk decided (the rule of the physical check of S78: one rounding), from the spelling of the number as written, or from the NAME of a fold result.

## 3. The Printer (toLmx)

`Printer state_value literal` has the floating branch `Printer state_place_type_hex floating`. Before it: a record of the decimal family over `ldouble` that has a name whose last character is a digit (the criterion of `Types arena_type_record_negate digits_to_int` and of the dump of 2a: a typed literal is `double` unless it has a suffix, `L` ends its name in a letter, `widest` has no name) is written as its name, with no suffix. Nothing else of the Printer changes, so the old path (no such record) is byte-equal by construction; the old natives are compared all the same.

## 4. The walk (C text)

The text writer makes no TYPE walk of its own for the nodes below the root ( `typed()` runs once, over the whole node). It needs one only for an operation with an open operand, which is rare, so:

1. a state field `open_type` (a TYPE, 0 where none) says which TYPE an open number below takes; the infix writer sets it before it writes an operand that is open, and restores it after;
2. an operand is open where it is an open number, or a group or a prefix `+ -` over one (`Walk state_slot_to_int open_operand`, new, a cheap look at the node; an open spelling is `open_number`, a fold result is a decimal-family floating record);
3. the TYPE is what the TYPE walk gives it: the infix writer walks the OTHER operand (`Walk state_slot_out_to_int type` into a cell, the same call as in the TYPE infix) and applies `decide` or, at `:=`, `placed`; for a prefix over an open operand the TYPE of the prefix is the TYPE its own operation gives, so the setting passes through it;
4. `Walk state_slot_text_to_int spelled`, where it now notes `floating_precision`: with `open_type` set (or `ldouble` where none is, the number alone) it reads the digits at the precision of that TYPE into a record (`Literal arena_type_text_count_negate written(arena type digits count 0)`, the call that the declaration of `x :float 0.1` makes) and writes it by the Printer, as `Lower arena_slot_to_lmx item` writes a record: `0.5` for a `double`, `0.5f`, `0.5L`. The digits are the spelling for an open spelling, the NAME for a fold result.

The text of a number that is not open does not change. The old Lowerer writes the Builder's typed `double` for `0.5` (`0.5`): equal to the walk beside a non-`ldouble`; beside an `ldouble` the old text is `0.5` where the walk's is `0.5L` (a place that reads `ldouble` digits is exact only so), and that expression is counted as a text the old path writes otherwise, not as a TYPE difference.

## 5. References, checks, window

- `walk-own-reference.txt`: the texts of open numbers (the `P` lines become `W`): `a + 0.5` with `a` an int `a + 0.5`; with a float, `a + 0.5`; with an `ldouble`, `a + 0.5L`; `g := 0.1` with a float place `g = 0.1f`; `0.5` alone `0.5L`; `a + -0.5`; a fold result in each position (`ld + (0.1 + 0.2)` gives `ld + 0.3L`). The record count and expectations are written from §2.
- `printer-sources.txt` and the Printer test: a source with a fold result in an expression and in a declaration, printed and read back (the round trip keeps it open: the name, no suffix).
- Natives: walk_check (texts), walk_shadow and the census with the trace, reader_check (twice), physical, printer, and the old natives binding typing expression static lower_run conversion builder_pair byte-compared with S80 (the Printer changes).

## 6. Questions for Opus

W1. Is the C text of a fold result written by the walk only, so that the Printer never writes the C text of an open number (the old Lowerer never sees one)? W2. toLmx and the Printer's round trip write the name with no suffix?

## 7. Answers of Opus, 17 December

W1 yes: the old Lowerer never sees a fold result, because the old Builder folds no floating number. W2 yes: `Printer literal` writes a named decimal-family floating record as its NAME with no suffix, which is toLmx and the round trip; the walk's C text adds the suffix of the TYPE that its operation or place gives. «Write the note, then the code.»
