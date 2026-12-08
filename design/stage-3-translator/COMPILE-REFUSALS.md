# Stage 3: compile-time refusals moved from the parser (8 Dec 2026)

This is the test list for the translator's semantic analysis (stage 3). Each entry is a refusal that the parser no longer makes: the parser gives a tree (exit 0 in the manifest), and the semantic analysis at compilation or interpretation refuses it by the rule. The moved set is the set of DIAGNOSTICS entries marked '8 декабря: отказ при компиляции / переходит в семантику времени компиляции' whose record now expects a tree, plus record 275 (the square rule).

Numbers are 0-based positions in tests/parser/current/expectations.json, the numbering of DIAGNOSTICS.md and of parser-set-skips.tsv. D-codes are the message codes of the former P0 (DIAGNOSTICS.md, section 'Код 6'). The manifest does not record a D-code per record; a D-code is shown where DIAGNOSTICS states it, and otherwise the message is named by its text. The former refusal is the last commit of the expectations file where the record still refused.

Counts: dotted paths 13, the c. and py. doors 22, depth shorthand without parentheses 11, conditional faults 3, square meanings: slices and conditionals inside a square 5; total 54 records moved.

Anchors: html/LMX_grammar.en.md is the author's grammar; html/LMX_semantics.en.md is the author's semantics. Each anchor is the nearest existing one; where it covers a larger section, the section title is given in words.

## Dotted paths

Rule: A dot inside a word is a byte of the word, and the parser keeps the whole word as one token (html/LMX_grammar.en.md#foreign, "7.3 Dots inside a word"). What a dotted word means is semantics: a dot path is a check of compilation (the author, 8 Dec). The path steps are html/LMX_grammar.en.md#field-paths-and-updates, "6.1 Path steps"; following a path is "13.1 Following a path" in html/LMX_semantics.en.md (section 13 has no anchor).

Thirteen records: 350, 351, 353 to 357, 360, 361, 364 to 366, and 453. Records 358 and 359 (number rule) and 352 (code 18) are not here.

| record | name | minimal source | former refusal (last commit where it refused) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- |
| 350 | `depth_joined_name_refused.lmx` | `x: a.b` | 6@1:5 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 351 | `depth_joined_path_refused.lmx` | `x: a.b.c` | 6@1:5 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 353 | `depth_joined_double_colon_refused.lmx` | `x: a.::` | 6@1:5 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 354 | `depth_joined_group_refused.lmx` | `x: (a b).+` | 6@1:9 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 355 | `depth_joined_call_refused.lmx` | `x: f(a).b` | 6@1:8 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 356 | `depth_joined_index_refused.lmx` | `x: a[1].b` | 6@1:8 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 357 | `depth_joined_call_head_refused.lmx` | `x: a.b(c)` | 6@1:5 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 360 | `depth_joined_left_space_refused.lmx` | `x: a .b` | 6@1:6 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 361 | `depth_joined_lib_path_refused.lmx` | `x: a.Lib\T` | 6@1:5 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 364 | `depth_dotted_head_refused.lmx` | `a.b: x` | 6@1:2 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 365 | `depth_root_joined_refused.lmx` | `a.b` | 6@1:2 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 366 | `depth_mix_mark_dotted_refused.lmx` | `x: {a.b}` | 6@1:6 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 453 | `foreign_ab.lmx` | `x: a.b(1)` | 6@1:5 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |

## The c. and py. doors

Rule: The parser has no `c.`/`py.` doors: `c.` and `py.` are ordinary bytes of the word (C9, 8 Dec) (html/LMX_grammar.en.md#foreign, "7.3 Dots inside a word"). Whether a head reaches an external environment is semantics: html/LMX_semantics.en.md#c-boundary, "16.1 Checks and the C boundary", and html/LMX_semantics.en.md#python-gateway, "16.4 Calling Python".

All of these were the parser's code 6 with a door at the head. The D-code is not recorded: no message of the code 6 list names a door. Records 474 to 480 repeat earlier sources (see the duplicates below); they were added as trees.

| record | name | minimal source | former refusal (last commit where it refused) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- |
| 455 | `foreign_empty_eof_c.lmx` | `x: c.` | 6@1:6 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 456 | `foreign_empty_eof_py.lmx` | `x: py.` | 6@1:7 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 457 | `foreign_empty_group_c.lmx` | `x: (c.; a)` | 6@1:7 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 458 | `foreign_empty_group_py.lmx` | `x: (py.; a)` | 6@1:8 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 459 | `foreign_empty_head_c.lmx` | `c.: x 1 / z: 2` | 6@1:3 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 460 | `foreign_empty_head_py.lmx` | `py.: x 1 / z: 2` | 6@1:4 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 461 | `foreign_empty_index_c.lmx` | `x: c.[1]` | 6@1:6 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 462 | `foreign_empty_index_py.lmx` | `x: py.[1]` | 6@1:7 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 463 | `foreign_empty_paren_c.lmx` | `x: c.(1)` | 6@1:6 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 464 | `foreign_empty_paren_py.lmx` | `x: py.(1)` | 6@1:7 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 465 | `foreign_empty_space_c.lmx` | `x: c. (1)` | 6@1:6 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 466 | `foreign_empty_space_dot_c.lmx` | `x: c. .abs(-7) / y: 2` | 6@1:6 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 467 | `foreign_empty_space_dot_py.lmx` | `x: py. .abs(-7) / y: 2` | 6@1:7 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 468 | `foreign_empty_space_py.lmx` | `x: py. (1)` | 6@1:7 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 470 | `foreign_not_prefix.lmx` | `x: pyx.abs(1)` | 6@1:7 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 474 | `foreign_empty_eof_py.lmx` (same source as 456) | `x: py.` | no refusal in the git history (added as a tree) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 475 | `foreign_empty_eof_py.lmx` (same source as 456) | `x: py.` | no refusal in the git history (added as a tree) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 476 | `foreign_empty_paren_py.lmx` (same source as 464) | `x: py.(1)` | no refusal in the git history (added as a tree) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 477 | `foreign_empty_head_py.lmx` (same source as 460) | `py.: x 1 / z: 2` | no refusal in the git history (added as a tree) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 478 | `foreign_empty_index_c.lmx` (same source as 461) | `x: c.[1]` | no refusal in the git history (added as a tree) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 479 | `foreign_empty_group_py.lmx` (same source as 458) | `x: (py.; a)` | no refusal in the git history (added as a tree) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 480 | `foreign_empty_space_dot_py.lmx` (same source as 467) | `x: py. .abs(-7) / y: 2` | no refusal in the git history (added as a tree) | 8 декабря: отказ при компиляции; запись переписана в дерево |

## Depth shorthand without parentheses

Rule: The modifier `.(E)` is never refused by the parser (html/LMX_grammar.en.md#operation-depth, "5.6 The depth modifier"). A dot before an operation designator without parentheses is written `.(expression)op`, and the meaning of the depth is semantics (html/LMX_semantics.en.md#operation-depth, "6.2.4 Depth modifier"); D049 names the message: "unexpected dot before a designator; write .(expression)op for depth".

D049 is stated by DIAGNOSTICS for 341 to 349. The records 362 and 363 are the same shorthand at a field start and after an indent.

| record | name | minimal source | former refusal (last commit where it refused) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- |
| 341 | `depth_short_plus_refused.lmx` | `a .+ b` | 6@1:3 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 342 | `depth_short_power_refused.lmx` | `a .** b` | 6@1:3 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 343 | `depth_short_power_assign_refused.lmx` | `a .**= b` | 6@1:3 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 344 | `depth_short_double_colon_refused.lmx` | `a .:: b` | 6@1:3 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 345 | `depth_short_path_refused.lmx` | `a .Lib\op b` | 6@1:3 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 346 | `depth_short_path_exact_refused.lmx` | ``a .Lib\`operator with spaces` b`` | 6@1:3 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 347 | `depth_short_equal_refused.lmx` | `a .= b` | 6@1:3 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 348 | `depth_short_equal_glued_refused.lmx` | `a.=(b)` | 6@1:2 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 349 | `depth_short_square_group_refused.lmx` | `x: [a b].+` | 6@1:9 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 362 | `depth_short_field_start_refused.lmx` | `x: .b` | 6@1:4 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 363 | `depth_short_after_indent_refused.lmx` | `y: /     a /     .b` | 6@3:5 (last seen at 70ef59e07) | 8 декабря: отказ при компиляции; запись переписана в дерево |

## Conditional faults

Rule: The conditional is read without pairing (html/LMX_grammar.en.md#conditional-slice-grammar, "3.5 The ? and : form"). A missing colon, an empty arm or a missing condition is a fault of the conditional at compile time (html/LMX_semantics.en.md#assignment-inside-expression, "6.1 Expression grouping and demand", the Conditional row; the example is html/LMX_semantics.en.md#lazy-conditional-example, "10.1 Branches and loops").

D115, D111 and D114 are the messages of these three shapes by their text; DIAGNOSTICS does not state the record-to-code map.

| record | name | minimal source | former refusal (last commit where it refused) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- |
| 270 | `conditional_missing_colon.lmx` | `return: a ? b` | 6@1:11 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 271 | `conditional_missing_then.lmx` | `return: a ? : b` | 6@1:13 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 272 | `conditional_missing_else.lmx` | `return: a ? b :` | 6@1:15 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |

## Square meanings: slices and conditionals inside a square

Rule: A square after a word is the head `word[` with the square as its body (7220d6611). Slices and their separators are read by the common grammar (html/LMX_grammar.en.md#array-slices, "5.5 Index suffixes"); the meaning of an index, a slice and a conditional inside a slice is compile-time (html/LMX_semantics.en.md#array-operations, "6.4 Array operations"; html/LMX_semantics.en.md#whole-indexed-square-operations, "6.4.1 Axis lists in square operations").

275 is not marked in DIAGNOSTICS (D037, a third slice separator, was not marked on 8 Dec); the square rule moved it. 276 to 279 are marked compile-time in DIAGNOSTICS; their D-code is not recorded (by text: D122 for 276, 277, 279; D113 for 278).

| record | name | minimal source | former refusal (last commit where it refused) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- |
| 275 | `slice_too_many_separators.lmx` | `r: values[1:2:3:4]` | 6@1:16 (last seen at f69f23507) | not marked (D037); moved by the square rule of 7220d6611 |
| 276 | `slice_cannot_close_outer_conditional.lmx` | `r: flag ? values[2:6]` | 6@1:9 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 277 | `slice_cannot_close_inner_conditional.lmx` | `r: flag ? values[alt ? 1] : values[2]` | 6@1:22 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 278 | `slice_cannot_supply_conditional_else.lmx` | `r: values[flag ? 1 : : 6]` | 6@1:22 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 279 | `slice_double_separator_cannot_close_conditional.lmx` | `r: values[flag ? 1 :: 2]` | 6@1:16 (last seen at a7bdd7602) | 8 декабря: отказ при компиляции; запись переписана в дерево |

## Not moved: refused before 8 Dec, decided by other rules

These records changed to trees, but the reason is a parser rule or an author's decision, not a compile-time refusal. The translator's test list does not include them unless the rule in the record's authority says so.

| record | name | minimal source | former refusal (last commit where it refused) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- |
| 167 | `double_colon_three_refused.lmx` | `Name ::: A` | 6@1:6 (last seen at db41472b7) | no status in DIAGNOSTICS; the decision is in the record's authority |
| 415 | `assign_colon_space_equal_refused.lmx` | `(a b c) : = f()` | 6@1:9 (last seen at db41472b7) | no status in DIAGNOSTICS; the decision is in the record's authority |
| 358 | `depth_joined_number_tail_refused.lmx` | `x: 1.2.foo` | 6@1:7 (last seen at c9a91a200) | 8 декабря: отказ снят (Opus) |
| 359 | `depth_joined_hex_tail_refused.lmx` | `x: 0x1p2.foo` | 6@1:9 (last seen at c9a91a200) | 8 декабря: отказ снят (Opus) |
| 425 | `depth_line_bracket_group_kept.lmx` | `x: a .(0)[+ -] b` | 6@1:10 (last seen at 4df30b5e7) | no status in DIAGNOSTICS; the decision is in the record's authority |
| 268 | `operand_depth_missing_designator.lmx` | `a .(0)` | 6@1:7 (last seen at 8bcd09f16) | no status in DIAGNOSTICS; the decision is in the record's authority |

- 268: the authority says the modifier `.(E)` is never refused; DIAGNOSTICS marks D050 as a compile-time refusal. The two statements conflict; the decision is the author's.

## Other D-codes marked compile-time or not marked on 8 Dec

| D-code | historical message (DIAGNOSTICS) | status on 8 Dec | records in the manifest |
| --- | --- | --- | --- |
| D036 | surface head without a name after its prefix | moved to the compile-time semantics | none; a minimal source is still needed (candidate `@: x`, to be checked) |
| D037 | a third slice separator in an index | not marked | 275 (moved by the square rule) |
| D049 | unexpected dot before a designator; write .(expression)op for depth | refusal at compile time; 341 to 349 are trees | 341 to 349 |
| D050 | depth decorator without an operation designator | refusal at compile time (DIAGNOSTICS), but see 268 | 268 (conflict) |
| D056 | conditional question without its colon before the separator | moved to the compile-time semantics | none (candidate `x: a ? b; c`, to be checked) |
| D066 | unexpected character in field list | not marked (grammar error, stays with the parser) | none |
| D109 | empty conditional else-arm | moved to the compile-time semantics | none recorded |
| D110 | conditional question without a condition | moved to the compile-time semantics | none (candidate `x: ? b : c`, to be checked) |
| D111 | empty conditional then-arm | moved to the compile-time semantics | 271 (by text) |
| D112 | empty conditional else-arm | moved to the compile-time semantics | none |
| D113 | empty conditional else-arm before a separator | moved to the compile-time semantics | 278 (by text) |
| D114 | conditional colon without an else arm | moved to the compile-time semantics | 272 (by text) |
| D115 | conditional question without its colon | moved to the compile-time semantics | 270 (by text) |
| D121 | slice separator requires its expression projection | not marked | none |
| D122 | conditional operator requires its expression projection | moved to the compile-time semantics | 276, 277, 279 (by text) |
| D123 | bare := requires its Expression projection | not marked | 415 (kept by rule A; by text) |
| D124 | operand depth requires its expression projection | not marked | 268, 425 (kept; by text) |

## Duplicate sources in the list

- `foreign_empty_eof_py.lmx`: records 456, 474, 475
- `foreign_empty_group_py.lmx`: records 458, 479
- `foreign_empty_head_py.lmx`: records 460, 477
- `foreign_empty_index_c.lmx`: records 461, 478
- `foreign_empty_paren_py.lmx`: records 464, 476
- `foreign_empty_space_dot_py.lmx`: records 467, 480

## Open for the author and Opus

1. D050 and record 268: DIAGNOSTICS says compile-time refusal; the authority of 268 says the modifier is never refused. Decide.
2. D036 has no record. The translator needs a minimal source; the candidate `@: x` is not verified.
3. D121, D123 and D124 are not marked on 8 Dec, although their messages are square and projection rules; the records 415, 425 and 268 are kept as trees by other rules.
4. The manifest does not record D-codes per record. A map from each record to its D-code needs a run of the former P0 on each source; Sonnet can produce it.
