# Stage 3: compile-time refusals moved from the parser (8 Dec 2026)

**Current package notation (15 Dec).** Every kernel package uses one dot before its first field and backslashes for later steps: `math.cephes\sqrt`, `sys.c\layout`. Import a package with `import: math.*`. Leading `\` selects lexical scope. The [current rule](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md#repair-paths) supersedes conflicting spellings in the dated records below; their sources and outcomes remain historical evidence.

This is the test list for the translator's semantic analysis (stage 3). Each entry is a refusal that the parser no longer makes: the parser gives a tree (exit 0 in the manifest), and the semantic analysis at compilation or interpretation refuses it by the rule.

**Historical DOT boundary (13 Dec).** The numbered records and quoted rules below retain the old source and results; they are not evidence for DOT. `up.`, `math.` and, where a value is permitted, `sys.` are service bases, with or without a following step: for example `up.var`, `sys.descriptor(up.var)`, `sys.c\layout`, and `copy: math.`. Only the first transition uses the dot. Bare `up`, `math`, `sys` and `node` are ordinary free names; B9 below does not reserve `node`. Service recognition does not turn arbitrary `a.b` into a general path or change `c.*`/`py.*`, numbers or `.(`. A space after a standalone service base separates the next actual. DOT implementation and new refusals require their own tests.

Former refusals and D-codes come from running the former P0 on each source (graph_trans-prod.exe, `0 entry 0 -- p0 <source>`, from its src folder: build2/opus-lw/stage-win-s5-19; invocation from Sonnet, 8 Dec). The stderr line 'P0 parse error N at L:C: message' gives the code and the position; the message text is matched exactly to the message lines of DIAGNOSTICS.md, which give the D-code. The former refusals agree with the git history of the expectations file for all 53 records that refused before (0 mismatches).

Numbers are 0-based positions in tests/parser/current/expectations.json, the numbering of DIAGNOSTICS.md and of parser-set-skips.tsv.

Counts: dotted paths 14, the c. and py. doors 14, depth shorthand without parentheses 11, conditional faults 3, square meanings: slices and conditionals inside a square 5; total 47 records moved.

Anchors: html/LMX_grammar.en.md is the author's grammar; html/LMX_semantics.en.md is the author's semantics. Each anchor is the nearest existing one; where it covers a larger section, the section title is given in words.

## Dotted paths

Historical rule for these records (8 Dec): a dot inside a word was retained as a byte of the word. The current service-base qualification above applies separately; it is not a general dotted-path rule. The path steps are html/LMX_grammar.en.md#field-paths-and-updates, "6.1 Path steps"; following a path is "13.1 Following a path" in html/LMX_semantics.en.md (section 13 has no anchor).

Fourteen records: 350, 351, 353 to 357, 360, 361, 364 to 366, 453, and 470. Record 470 (`pyx.abs(1)`) is a dotted word, not a door: `pyx.` is not a prefix of the parser. Records 358 and 359 (number rule) and 352 (code 18) are not here.

| record | name | minimal source | former refusal (P0 run) | D-code (код прежнего P0, его сообщение) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- | --- |
| 350 | `depth_joined_name_refused.lmx` | `x: a.b` | 6@1:5 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 351 | `depth_joined_path_refused.lmx` | `x: a.b.c` | 6@1:5 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 353 | `depth_joined_double_colon_refused.lmx` | `x: a.::` | 6@1:5 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 354 | `depth_joined_group_refused.lmx` | `x: (a b).+` | 6@1:9 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 355 | `depth_joined_call_refused.lmx` | `x: f(a).b` | 6@1:8 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 356 | `depth_joined_index_refused.lmx` | `x: a[1].b` | 6@1:8 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 357 | `depth_joined_call_head_refused.lmx` | `x: a.b(c)` | 6@1:5 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 360 | `depth_joined_left_space_refused.lmx` | `x: a .b` | 6@1:6 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 361 | `depth_joined_lib_path_refused.lmx` | `x: a.Lib\T` | 6@1:5 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 364 | `depth_dotted_head_refused.lmx` | `a.b: x` | 6@1:2 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 365 | `depth_root_joined_refused.lmx` | `a.b` | 6@1:2 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 366 | `depth_mix_mark_dotted_refused.lmx` | `x: {a.b}` | 6@1:6 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 453 | `foreign_ab.lmx` | `x: a.b(1)` | 6@1:5 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 470 | `foreign_not_prefix.lmx` | `x: pyx.abs(1)` | 6@1:7 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |

## The c. and py. doors

Rule: The parser has no `c.`/`py.` doors: `c.` and `py.` are ordinary bytes of the word (C9, 8 Dec) (html/LMX_grammar.en.md#foreign, "7.3 Dots inside a word"). A door with nothing after its prefix is the surface head of D036; whether a head reaches an external environment is semantics: html/LMX_semantics.en.md#c-boundary, "16.1 Checks and the C boundary", and html/LMX_semantics.en.md#python-gateway, "16.4 Calling Python".

Fourteen records 455 to 468: the empty door forms. The former P0 says D036 for each. The duplicates 474 to 480 are left out: they never refused (Opus, 8 Dec).

| record | name | minimal source | former refusal (P0 run) | D-code (код прежнего P0, его сообщение) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- | --- |
| 455 | `foreign_empty_eof_c.lmx` | `x: c.` | 6@1:6 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 456 | `foreign_empty_eof_py.lmx` | `x: py.` | 6@1:7 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 457 | `foreign_empty_group_c.lmx` | `x: (c.; a)` | 6@1:7 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 458 | `foreign_empty_group_py.lmx` | `x: (py.; a)` | 6@1:8 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 459 | `foreign_empty_head_c.lmx` | `c.: x 1 / z: 2` | 6@1:3 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 460 | `foreign_empty_head_py.lmx` | `py.: x 1 / z: 2` | 6@1:4 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 461 | `foreign_empty_index_c.lmx` | `x: c.[1]` | 6@1:6 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 462 | `foreign_empty_index_py.lmx` | `x: py.[1]` | 6@1:7 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 463 | `foreign_empty_paren_c.lmx` | `x: c.(1)` | 6@1:6 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 464 | `foreign_empty_paren_py.lmx` | `x: py.(1)` | 6@1:7 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 465 | `foreign_empty_space_c.lmx` | `x: c. (1)` | 6@1:6 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 466 | `foreign_empty_space_dot_c.lmx` | `x: c. .abs(-7) / y: 2` | 6@1:6 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 467 | `foreign_empty_space_dot_py.lmx` | `x: py. .abs(-7) / y: 2` | 6@1:7 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 468 | `foreign_empty_space_py.lmx` | `x: py. (1)` | 6@1:7 | D036 | 8 декабря: отказ при компиляции; запись переписана в дерево |

## Depth shorthand without parentheses

Rule: The modifier `.(E)` is never refused by the parser (html/LMX_grammar.en.md#operation-depth, "5.6 The depth modifier"). A dot before an operation designator without parentheses is written `.(expression)op`, and the meaning of the depth is semantics (html/LMX_semantics.en.md#operation-depth, "6.2.4 Depth modifier"); D049 names the message: "unexpected dot before a designator; write .(expression)op for depth".

D049 is stated by DIAGNOSTICS for 341 to 349; the former P0 says D049 for 362 and 363 as well (a shorthand at a field start and after an indent).

| record | name | minimal source | former refusal (P0 run) | D-code (код прежнего P0, его сообщение) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- | --- |
| 341 | `depth_short_plus_refused.lmx` | `a .+ b` | 6@1:3 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 342 | `depth_short_power_refused.lmx` | `a .** b` | 6@1:3 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 343 | `depth_short_power_assign_refused.lmx` | `a .**= b` | 6@1:3 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 344 | `depth_short_double_colon_refused.lmx` | `a .:: b` | 6@1:3 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 345 | `depth_short_path_refused.lmx` | `a .Lib\op b` | 6@1:3 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 346 | `depth_short_path_exact_refused.lmx` | ``a .Lib\`operator with spaces` b`` | 6@1:3 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 347 | `depth_short_equal_refused.lmx` | `a .= b` | 6@1:3 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 348 | `depth_short_equal_glued_refused.lmx` | `a.=(b)` | 6@1:2 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 349 | `depth_short_square_group_refused.lmx` | `x: [a b].+` | 6@1:9 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 362 | `depth_short_field_start_refused.lmx` | `x: .b` | 6@1:4 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 363 | `depth_short_after_indent_refused.lmx` | `y: /     a /     .b` | 6@3:5 | D049 | 8 декабря: отказ при компиляции; запись переписана в дерево |

## Conditional faults

Rule: The conditional is read without pairing (html/LMX_grammar.en.md#conditional-slice-grammar, "3.5 The ? and : form"). A missing colon, an empty arm or a missing condition is a fault of the conditional at compile time (html/LMX_semantics.en.md#assignment-inside-expression, "6.1 Expression grouping and demand", the Conditional row; the example is html/LMX_semantics.en.md#lazy-conditional-example, "10.1 Branches and loops").

The former P0 names the message of each: 270 D115, 271 D111, 272 D114.

| record | name | minimal source | former refusal (P0 run) | D-code (код прежнего P0, его сообщение) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- | --- |
| 270 | `conditional_missing_colon.lmx` | `return: a ? b` | 6@1:11 | D115 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 271 | `conditional_missing_then.lmx` | `return: a ? : b` | 6@1:13 | D111 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 272 | `conditional_missing_else.lmx` | `return: a ? b :` | 6@1:15 | D114 | 8 декабря: отказ при компиляции; запись переписана в дерево |

## Square meanings: slices and conditionals inside a square

Rule: A square after a word is the head `word[` with the square as its body (7220d6611). Slices and their separators are read by the common grammar (html/LMX_grammar.en.md#array-slices, "5.5 Index suffixes"); the meaning of an index, a slice and a conditional inside a slice is compile-time (html/LMX_semantics.en.md#array-operations, "6.4 Array operations"; html/LMX_semantics.en.md#whole-indexed-square-operations, "6.4.1 Axis lists in square operations").

275: the third slice separator, D037 (classified compile-time on 8 Dec). 276, 277 and 279: D115, a conditional question without its colon. 278: D109 and D112, which have the same message text in DIAGNOSTICS.

| record | name | minimal source | former refusal (P0 run) | D-code (код прежнего P0, его сообщение) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- | --- |
| 275 | `slice_too_many_separators.lmx` | `r: values[1:2:3:4]` | 6@1:16 | D037 | not marked in DIAGNOSTICS (D037 classified compile-time on 8 Dec); the square rule moved it |
| 276 | `slice_cannot_close_outer_conditional.lmx` | `r: flag ? values[2:6]` | 6@1:9 | D115 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 277 | `slice_cannot_close_inner_conditional.lmx` | `r: flag ? values[alt ? 1] : values[2]` | 6@1:22 | D115 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 278 | `slice_cannot_supply_conditional_else.lmx` | `r: values[flag ? 1 : : 6]` | 6@1:22 | D109,D112 | 8 декабря: отказ при компиляции; запись переписана в дерево |
| 279 | `slice_double_separator_cannot_close_conditional.lmx` | `r: values[flag ? 1 :: 2]` | 6@1:16 | D115 | 8 декабря: отказ при компиляции; запись переписана в дерево |

## Not moved: refused before 8 Dec, decided by other rules

These records changed to trees, but the reason is a parser rule or an author's decision, not a compile-time refusal of this list. The D050 note applies to 268 and 425.

| record | name | minimal source | former refusal (P0 run) | D-code (код прежнего P0, его сообщение) | DIAGNOSTICS status |
| --- | --- | --- | --- | --- | --- |
| 167 | `double_colon_three_refused.lmx` | `Name ::: A` | 6@1:6 | D066 | rule A (8 Dec): a colon with no head is an atom; the parser reads it, so the tree is the parser's rule |
| 415 | `assign_colon_space_equal_refused.lmx` | `(a b c) : = f()` | 6@1:9 | D066 | rule A (8 Dec): a colon with no head is an atom; the parser reads it, so the tree is the parser's rule |
| 358 | `depth_joined_number_tail_refused.lmx` | `x: 1.2.foo` | 6@1:7 | D049 | grammar 1.3 (3165bb085): one spelling that names no number; refused at compile as S3 |
| 359 | `depth_joined_hex_tail_refused.lmx` | `x: 0x1p2.foo` | 6@1:9 | D049 | grammar 1.3 (3165bb085): one spelling that names no number; refused at compile as S3 |
| 425 | `depth_line_bracket_group_kept.lmx` | `x: a .(0)[+ -] b` | 6@1:10 | D050 | Opus's decision on record 425: `[+ -]` is an ordinary square group; D050 is compile-time (see note) |
| 268 | `operand_depth_missing_designator.lmx` | `a .(0)` | 6@1:7 | D050 | the authority says the parser never refuses `.(E)`; D050 stays compile-time (see note) |

- D050 (268, 425): Opus, 8 Dec: there is no conflict. The authority of 268 is about the parser, which never refuses `.(E)` (grammar 5.6). Whether the compile-time semantics refuses a depth field that attaches to nothing is a separate question; D050 stays a compile-time refusal.

## D-codes of the code 6 list and their status (8 Dec)

| D-code | historical message (DIAGNOSTICS) | status on 8 Dec | records (P0 run) |
| --- | --- | --- | --- |
| D036 | surface head without a name after its prefix | compile-time: the empty door forms (classified 8 Dec with the door records) | 455 to 468 moved; 474 to 480 duplicates, not moved |
| D037 | a third slice separator in an index | compile-time: the meaning of a slice (classified 8 Dec) | 275 moved |
| D049 | unexpected dot before a designator; write .(expression)op for depth | compile-time (DIAGNOSTICS) | 341 to 349, 350, 351, 353 to 357, 360 to 366, 453, 470 moved; 358, 359 not moved (number rule) |
| D050 | depth decorator without an operation designator | compile-time; the parser never refuses `.(E)` (Opus, 8 Dec) | 268, 425 not moved; Opus, 8 Dec: there is no conflict. The authority of 268 is about the parser, which never refuses `.(E)` (grammar 5.6). Whether the compile-time semantics refuses a depth field that attaches to nothing is a separate question; D050 stays a compile-time refusal. |
| D056 | conditional question without its colon before the separator | compile-time | no record yet; stage 3 writes the test |
| D066 | unexpected character in field list | stays with the parser: the data grammar cannot read the character (Opus rule) | 167, 415 are trees by rule A, not by this rule; no source reaches it since 9 Dec (`==` was the last), and the guard stays as the piece reader's progress guard |
| D109 | empty conditional else-arm | compile-time | 278 (same text as D112) |
| D110 | conditional question without a condition | compile-time | no record yet; stage 3 writes the test |
| D111 | empty conditional then-arm | compile-time | 271 |
| D112 | empty conditional else-arm | compile-time | 278 (same text as D109) |
| D113 | empty conditional else-arm before a separator | compile-time | no record yet; stage 3 writes the test |
| D114 | conditional colon without an else arm | compile-time | 272 |
| D115 | conditional question without its colon | compile-time | 270, 276, 277, 279 |
| D121 | slice separator requires its expression projection | compile-time (classified 8 Dec) | no record yet; stage 3 writes the test |
| D122 | conditional operator requires its expression projection | compile-time | no record yet; stage 3 writes the test (the earlier by-text guess for 276, 277, 279 was wrong: the P0 says D115) |
| D123 | bare := requires its Expression projection | compile-time (classified 8 Dec) | no record yet; stage 3 writes the test |
| D124 | operand depth requires its expression projection | compile-time (classified 8 Dec) | no record yet; stage 3 writes the test |

## Duplicates left out of the moved list

- 474 = 456, 475 = 456, 476 = 464, 477 = 460, 478 = 461, 479 = 458, 480 = 467: the same sources. The former P0 refuses them as their twins (D036). They never refused in the manifest (added as trees), so they are not in the moved list (Opus, 8 Dec).

## Rows of 8 Dec: compile-time refusals, a stage-3 rule and gaps against the rules

| row | kind | minimal source | source | status |
| --- | --- | --- | --- | --- |
| S1 | compile-time refusal: a string head inside the tree of compiled methods | a quoted head such as `"s": 1` inside a method that `sys\compile` compiles | `docs/spec/LMX_grammar.en.md:205`: "Ordinary variable and structure names **without backticks** in the tree of compiled methods use the portable form `[A-Za-z_][A-Za-z0-9_]*`… The compiler checks this restriction." (17 December: the sentence quoted here before is no longer in `html/LMX_grammar.en.md`); commit `b2919a586` | no record yet; stage 3 writes the test; the parser and the graph keep the head |
| S2 | stage-3 rule, not a refusal: the index reading of a free square after `)` or `]` | `m[i][j]` (the same graph as `m[i] [j]`), `f(a)[i]` (the same graph as `f(a) [i]`) | the author's words in `LMX_blog/2026-12-08-square-meaning-at-compile.md:19`: «Имя структуры "[" -- ЭТО ВСЕ ЧТО ВАМ НУЖНО В ПАРСЕРЕ, ОСТАЛЬНОЕ -- СЕМАНТИЧЕСКИ _ПРИЧЕМ ДАЖЕ НЕ ПРИ ПОСТРОЕНИИ ГРАФА А ПРИ КОММПИЛЯЦИИ-ИНТЕРПРЕТИРОВАНИИ!!!!_»; and on 17 December (`LMX_blog/2026-12-17-graph-and-expressions-without-translation.md`): «"остальное в трансляторе" подразумевается: постритель чистого графа с разборщиком выражений а потом только транслятор», «граф должен строится и выражения разбираться и без трансляции -- это разные задачи» (the grammar sentence quoted here before is no longer in `html/LMX_grammar.en.md`) | a rule after the parser: the clean-graph builder with its expression parser, which works without translation, then the translator; no refusal row; the graph has no `][` or `)[` |
| S3 | compile-time refusal: the literal fits no TYPE or names no number | `99999999999999999999`, `1e999`, `'\x100'`, `08`, `0x`, `1.2.foo` where a method that `sys\compile` compiles uses them | the builder keeps a literal that no TYPE holds as its spelling, a leaf of the TYPE of a literal spelling (Opus, 8 Dec; `lmx-dev/kernel-draft/kernel/literal.lm2`) | no record yet; stage 3 writes the test; the parser and the graph keep the leaf |
| S4 | compile-time refusal, a translator gap: a negative number as a pointer's address | `@int: p -1` | decision 7 (`design/stage-2-parser/PORT.md`): an address is non-negative; the builder keeps the tree, while the bootstrap translator takes it (Opus, 8 Dec) | stage 3 writes the test |
| S5 | compile-time refusal, a translator gap: an inexact floating literal into an integer TYPE | `int: x 5.5` | R137, the integer contract: an inexact result is refused; the builder keeps the tree, while the bootstrap translator takes it | stage 3 writes the test |
| S6 | translator gap: a string pointer held in place | `@char: s "abc"`, `[]@char: n ["ab" "c"]` | decision 2 (`design/stage-2-parser/PORT.md`, "Общее правило записи"): a string is an ordinary `[3]char` Array with one NUL past it, and the record is a plain `@char` holding the address of its first character; the bootstrap's graph still holds the pointer under a «string of n» description (`lmx-dev/bootstrap/arrays.py`, `string_record_type`) | stage 3 follows the builder |
| S7 | builder gap, closed: a group as the whole Array initializer | `[]int: a (1 2)` | `docs/spec/ARRAY_STORAGE.en.md` 4.3, rule 2: "At rank one, open the initializer's anonymous Structures into one stream in source order"; 4.2: "No square-versus-round flags control unwrapping". The bootstrap admits the group as it admits `[1 2]`, which is right; the builder admitted a record only for `[...]` and kept the tree (`lmx-dev/kernel-draft/kernel/builder.lm2`, `record`) | the builder takes the group too (8 Dec); stage 3 follows 4.3 |
| S8 | builder gap: a computed extent | `[2*3]int: a`, `[sizeof(int)]char: b` | the translator admits a static integer expression as a TYPE size; the builder takes only a literal extent and keeps the tree. The author: «Семантический разбор — один… никакого дублирования», so no second evaluator in the builder (Opus, 8 Dec) | closed in P4e1 (9 Dec): `Builder\arena_square\extent` asks `Extent` ([P4, section 8](P4-EXPRESSIONS.md#8-статические-значения)), which writes the rows of the log for the one grouper from the records and evaluates by `Static`; an extent that is no static `size_t` (a name, a negative number, a floating one) keeps the tree, one that is static and not defined is E18 at the declaration. The author's 12 Dec 2026 rule: the computing at the build stage is the graph builder's — in a type counter and in a declaration value alike (`int: i, 2 * 3` becomes the record `{int 6}`); the declaration value is not built in the draft yet, whose record rule still takes a literal only ([TYPE-TEMPLATE-STRUCTURE, section 2a](TYPE-TEMPLATE-STRUCTURE.md#type-template-general-and-concrete)) |
| S9 | compile-time refusal: a declared variable or Structure whose name is not of the portable form `[A-Za-z_][A-Za-z0-9_]*`, inside the tree of compiled methods | `int: имя 1` and `имя: x` in the DATA or CODE of a method that `sys\compile` compiles | `html/LMX_grammar.en.md:168`: "The language narrows names only inside the tree of compiled methods (the call tree that `sys\compile` compiles): a variable and a Structure there take the portable form above, and the semantic analysis of compilation checks it, not the parser. Access into described data takes any name." (Opus, 9 Dec) | written by P3 as the contract of a declaring receiver (the portable-name cases in `tests/binding-reference.txt`); a name that is only used (a path step, a call) takes any name, and no program declares a door `c.x` or `py.x` |
| S10 | compile-time refusal: `==`, which is not an LMX operation; equality is `=` | `if: a == b` | the author, 9 Dec: «"==" транслятор должен отвергать -- это не сравнение»; `html/LMX_grammar.en.md` 3.2: the parser reads `==` as two `=` atoms, «The translator refuses it, because LMX has no operation `==`: equality is `=`» | P4: two `=` in a row are refused with this message; the bootstrap refuses `==` too |

**Superseding note, 11 Dec 2026.** S2 records the earlier 8 Dec interpretation and is historical evidence only. The author's 11 Dec clarification requires `[` to adjoin the complete left expression when the square is selected as an ordinary index; `m[i] [j]` is diagnosed for missing adjacency, without falling back to Array. The old same-graph and “no `][` or `)[`” claims do not establish the current rule. See [the active square-bracket contract](BRACKET_SUBPARSER.ru.md#1-где-заканчивается-группа-и-что-она-означает) and [P4](P4-EXPRESSIONS.md#5-условная-форма-срезы-и-квадраты); code and native acceptance remain pending.

## Rows of phase P3: binding refusals (9 Dec)

Phase P3 ([P3-BINDING](P3-BINDING.md)) refuses by names: the rows below are its compile-time refusals, each with the rule it applies. A refusal comes from the one that interprets, never from a layer between: binding for an unknown word or a path step, the contract of a receiver for the roles of its arguments, the grouper for the form of an expression. There is no separate sub-parser of the graph (the author, 9 Dec: «Убирайте полностью весь этот подпарсер G !!!!»). The owners of the earlier rows: D036 and D049 (a dotted word that names nothing) and S1 (a quoted head) are B1 of binding; S9 is the contract of a declaring receiver; D050 is E9 of P4; S3 is the admission of P4; D056, D109–D115, D037 are E1–E6 of P4, and E8 (an assignment) is the assignment receiver's contract, not the grouping. A refusal names the rule and the path of the node.

**Author update, 13 Dec.** Repeated declarations of any kind at the same level are allowed. A reference with several
same-named candidates requires an explicit `(i)name` prefix in paths, frames, calls and named arguments. The former B4
and square occurrence examples below record old implementation and receipts, not the current rule; the unresolved
role/selection details are not settled by retaining those rows.

| row | kind | minimal source | source | status |
| --- | --- | --- | --- | --- |
| B1 | compile-time refusal: the first word of a reference is visible nowhere and is no root of the program | `x := absent + 1`, `[absent + 1]int: z` (a word in a square of a head is a reference, bound from where the Frame stands) | `html/LMX_semantics.en.md#reference-atoms` (7.1): "A direct reference atom can resolve backward and upward through the visible lexical tree, including self and ancestors. … An unresolved word does not retroactively become a reference because a matching declaration later appears." | written by P3a (`tests/binding-reference.txt`) |
| B2 | historical occurrence details pending revision for `(i)name`; a path naming no member of its owner; a step written with an occurrence names it with a constant that is beyond the same-named members or that is no nonnegative integer | `Owner\missing`; `s\[3]f` with one `f`, `s\[1 + 2]f` with three; `s\[-1]f`, `s\[1.5]f` (K50, 12 Dec: the constant that is no occurrence refuses too, and the quiet «step without result» is abolished) | `html/LMX_semantics.en.md` 13.1: "`object\field\nested` follows fields of selected graph objects. … Each step is checked under the selected object's ordinary type, bounds, access, and execution-mode rules."; `html/LMX_semantics.en.md` 13.1: "Numbering starts at zero. The index can be any expression returning `size_t`; it is evaluated once."; the bracket contract, [Rejections by position](BRACKET_SUBPARSER.en.md#square-rejections): "A zero slice stride, an invalid occurrence number or an invalid extent is rejected by the consumer." — the constant is judged at compile; `docs/spec/BRACKET_SUBPARSER.en.md#square-acceptance`: "`D\[6]field` is absent even though physical slot 6 exists." | written by P3b (`tests/binding-reference.txt`, cases `path_*`); the occurrence constants by S5a (the cases `path_occurrence_missing`, `path_occurrence_beyond`, `path_occurrence_structure_beyond`, `refuse_negative`, `refuse_floating`) |
| B3 | compile-time refusal: a step through a value that is neither a Structure nor a pointer to one, or through a pointer deeper than one level without an explicit `\` | `i\x` with `int: i`; `pp\x` with `@@Rec: pp` | `docs/spec/L2_L3_CODING_INSTRUCTION.md`: "Ordinary pointers transparently support target field access, indexing, calls and the applicable target-assignment operations."; `html/LMX_semantics.en.md` 11.4: "Pointer levels are not removed merely to fit an argument type." | written by P3b (`tests/binding-reference.txt`, cases `path_*`) |
| B4 | historical refusal of repeated variables at one lexical level; superseded by the 13 Dec rule allowing repeats | the old DATA/CODE duplicate fixtures | old P3a contract; do not treat its old quotation as the current rule | historical implementation and receipts only |
| B5 | ambiguous reference without an explicit occurrence when the relevant set has multiple same-named declarations | a repeated name used without `(i)` | author clarification, 13 Dec; see [P3](P3-BINDING.md#31-видимость-первого-слова) | old P3b tests cover the former square spelling, not the new general rule |
| B6 | compile-time refusal: the head of a call is not callable | `x(1)` with `int: x`; `Rec(1)` with a layout record | `html/LMX_semantics.en.md` 5.4: "A number or null pointer cannot be a call head."; `docs/spec/kernel-implementation.en.md` 3.4: "a bare atom is a `lmx` link, not an implicit call." | written by P3c (`tests/binding-reference.txt`, cases `call_*`) |
| B7 | compile-time refusal: the right side of `Name :: …` is no DATA description (a value, a call), or a call through the signature does not satisfy it | `S :: 5`, `S :: f()` | `docs/spec/LMX_semantics.en.md#fn-signature`: "`::` declares a constant named positional signature. It consumes DATA only: the left occurrence is the declaration identifier, the right occurrence is one description." `SumSignature :: @SumData` supplies the address of a named template, which needs no CODE (Astra's re-audit D1, 9 Dec); kernel-implementation 3.4: "This is one `satisfies` engine, not target overload selection or an evaluator for DATA." | written by P3c (`tests/binding-reference.txt`, cases `signature_*`); the admission of a call by the signature is P4e4's (`tests/typing-reference.txt`, cases `signature_*` and `refuse_signature_*`: an actual that the input of the signature does not take is B7, and E16 stays for the call of a method) |
| B8 | compile-time refusal: an `os:` receiver without an explicit target platform, a branch that names no platform, or a repeated branch | `os:` with `win:` twice | `docs/spec/L2_L3_CODING_INSTRUCTION.md`: "`os:` with `win:` and `default:` branches; only the explicit target's branch is translated."; the bootstrap (`model.select_os`): "os needs an explicit target platform", "duplicate os branch". No branch for the target and no `default` gives nothing, not a refusal | written by P3c (`tests/binding-reference.txt`, cases `os_*`) |
| B9 | historic first-build refusal list (`dynamic`, `required`, `immutable`, `independent`, `uninit`, `node`, `import`, `catch`, `throw`, `finally`, `for`, `switch`, `merge`, `satisfies`, `test`, `private`, `implements`); the old `node` entry is superseded by the DOT boundary above | `dynamic: int: x` | Opus, 9 Dec: an explicit «outside the first build», never a silent translation; the draft uses none of them (counted 9 Dec); `docs/spec/kernel-implementation.en.md` 3.4 describes the words themselves | written by P3c (`tests/binding-reference.txt`, cases `outside_*`), before DOT |

## Rows of phase P4e: refusals of constants (9 Dec)

Phase P4 reads the constants of the program before the grouping of the words that name an operation ([P4, 8](P4-EXPRESSIONS.md#8-статические-значения)). Opus, 9 Dec: a word operation without a static `PRIORITY` is refused and the common row of 100 is gone; a name that is no sign in `sys\priority("name")` is refused as a resolution error and never gets the common row.

| row | kind | minimal source | source | status |
| --- | --- | --- | --- | --- |
| E19 | retired by R2 (15 Dec; `html/LMX_semantics.en.md` line 586: a DATA `operatorPriority` no longer makes a method an operator; `html/LMX_grammar.en.md` 3.6: the highest class; corpus deletion `acd9e7faf`): no priority refusal is raised any more, the code is removed from `kernel/expression.lm2` by the registry slice; a malformed registration is E23 | `200 Percent\addPercent 5` where `Percent` declares `left`, `depth`, `right` and no `PRIORITY`; `const: int: PRIORITY x`; `const: int: PRIORITY 1.5` | `html/LMX_semantics.en.md` 6.2: "The operation has an explicit ready constant `PRIORITY` and a result description."; `docs/spec/L2_spec_en.md#name-priority`: "Unknown or ambiguous operands produce ordinary resolution errors, never an invented priority." (the lead: no common priority is made up) | written by P4e2 (`tests/expression-reference.txt`, cases `refuse_priority_*`, `refuse_no_priority`); the slot is the last word of the path that names the operation; the two cases of this row that expect it (`malformed_second_marker`, `malformed_third_input`) are deleted by the registry slice |
| E20 | compile-time refusal: the extent of an Array written in the head of a declaration is static and below zero, or is a floating number written alone | `[1 - 2]int: z`, `[-1]int: z`, `[2][0 - 3]int: z`, `[1.5]int: z`; zero is an extent: `[0]int: z` | `html/LMX_semantics.en.md` 12.1.2: "A noninteger or negative extent, contradictory rows, violated explicit extent, or nonexact division is invalid."; the same section: "Written extents are full VALUE expressions inside a TYPE requirement", so an extent with a word or a call is not refused: it is obtained when the declaration runs | written by P4 (`tests/static-reference.txt`, cases `s8_*extent*`); the slot is the Frame of the declaration, as E18's |
| E21 | compile-time refusal: the extent of an axis written in the head of a declaration is not one number: a slice (a separator or a part of a slice in the square: an extent is one value, not a slice), or a value of a known TYPE that is no number (a pointer, a string, a Structure of the program); a floating number is the run's to judge | `[a : b]int: z`, `[a :]int: z`, `[:]int: z`, `[a: b]int: z`; `[p]int: z` with `@int: p`, `["abc"]int: z`, `[q]int: z` with `@Rec: q`; `[r]int: z` with `double: r` and `[a ? 1 : 2]int: z` are admitted | `html/LMX_semantics.en.md` 12.1.2: "The TYPE consumer obtains each nonnegative integer once, from left to right in the original context"; the numeric contract chain (6): "Addresses, atoms, and opaque resources have separate contracts." | written by P3f (`tests/typing-reference.txt`, cases `refuse_extent_*`, `extent_of_*`; `tests/expression-reference.txt`, cases `refuse_head_slice_*`, `refuse_head_colon`); the square is read as any square is (one parse with no context, then the check against the place), the slot is the Frame of the declaration, as E18's; a TYPE in the extent is E15, two expressions in a part E17, a fourth part E6 |
| E22 | compile-time refusal: a formal declared `required` in the DATA of a called method is not filled by an actual of the call; a numeric zero counts as present | a call that leaves a `required` formal unfilled, as the rows of `tests/expression-reference.txt` that expect `refused E22` | `lmx-dev/redesign/astra/01-LMX-rules.ru.md` §11: `required` keeps the obligation check of an ordinary call | in the code (`kernel/expression.lm2`, the refusal after the actuals are matched) and in four rows of `tests/expression-reference.txt`; it was missing from this table and is added by the registry slice |
| E23 | compile-time refusal: a record of the operator graph `sys.operators` is malformed: the graph or a record is no structure; the field `operation` is absent or is no pointer; the field `template` is absent or is no structure; `left` or `right` is absent or is no integer, is not 0 or 1, or both are 0; a use whose operation names no method is refused by the same rule | an item with `template @(Forms\zero)` where `Forms\zero` declares `left :int 0` and `right :int 0`; an item whose `operation` is the number 1 | `lmx-dev/redesign/astra/01-LMX-rules.ru.md` §11, «Формат открытой регистрации»: `0/0` is no operator; `html/LMX_grammar.en.md` 3.6 (a user operator) | the registry slice: `kernel/operator_registry.lm2`, `OperatorRegistry\arena_registry_prepare_to_int`, checks the graph once before any walk reads it; `kernel/expression.lm2` refuses a use that names no method; the slot is the record (`items + i`) or 0 for the graph; expectations are pending the first run of `tests/registry_check.lm2` |
| E24 | compile-time refusal: an automatic TYPE that the result of a call names is filled by no argument at its position, and the call does not name it (ruling C: an omitted input gives no type) | `Mixed\m(d := 3.5)` where `Mixed` declares `lmx: Kind`, `Kind: a` and `m` returns `a`: only `d` is given, so the result type `Kind` is undetermined; `Mixed\m(d := 3.5, Kind := int)` is accepted | fable_pc, `RULINGS-1216.md` item 1, ruling C of the author: "If no argument fills an input of the type `T`, the call must name `T`." | in the code (`lmx-dev/kernel-3/kernel/typing.lm2`, the call branch of the common type: `refused(walk "E24" made\slot)`, flag `supplied`) |
| B10 | compile-time refusal: the string of `sys\priority("name")` names no operand (no sign of the language; later also no operation word visible at the call) | `sys\priority("nosuch")` | `docs/spec/L2_spec_en.md#name-priority`: "Unknown or ambiguous operands produce ordinary resolution errors, never an invented priority." and "It uses the same visibility and properties as expression analysis, rather than restricting lookup to fields of sys." | written by P4e2 for signs (`tests/expression-reference.txt` and `tests/static-reference.txt`, cases `refuse_priority_of_an_unknown_name`, `refuse_priority_name_in_code`, `refuse_priority_of_no_sign`); the resolution of the string as a word of the program by visibility is a binding contract, P3 after P4e |

## Rows of the occurrence slice and of P2: draft rule names (12 Dec)

The rows below carry rule names without D/E/B numbers. The `square_*` and `extent_allocation`
rows belong to the occurrence terminal slice S1+S2 (the names live in `kernel/binding.lm2`,
`kernel/builder.lm2`, `kernel/extent.lm2`, `kernel/typing.lm2` and in the references); the
`occurrence_expression`, `member_name` and `member_name_clash` rows belong to the lowering of the
occurrence, the slice S5a-2 of the occurrence provider, and live in `kernel/lower.lm2`; the `l1_control_*` rows
belong to the P2 slice and are reachable only through the internal generated-L1 binding
(`Binding\…\bind_l1`, `walk\l1_controls`), never from ordinary source. The seam refusal
`occurrence_role_unsupported` of S1+S2 is gone: both seams of the step route into `member`
since S5a, and its row was removed.

**Current representation, 14 December 2026.** The terminal-based `square_*` and `member_name` descriptions and
their receipts below describe the earlier implementation. TYPE `[n]field` and occurrence `(n)field` retain their
full written forms and editable expressions; no generated number replaces `n`. A complete path is one Structure
with head `\`, written without spaces. P0 does not choose the semantic role or evaluate the expression.
The old refusal evidence is not proof of this representation or its acceptance. The consumer still reports the
actual failure and source occurrence; no new implementation or replacement refusal is asserted here.

| row | kind | minimal source | source | status |
| --- | --- | --- | --- | --- |
| square_invalid | compile-time refusal: a square of the graph whose tail reads as a malformed `]name` — the last name atom starts with `]` but is no name, or the square admits no valid index view; raised by the Builder `classify` (status 2), the extent read (status 2) and the binding walk | no source spelling produces one; a graph a program built can (`tests/p0_square_terminal.lm2`, the statuses check) | `docs/spec/BRACKET_SUBPARSER.ru.md#square-occurrence-graph`: the terminal is the square's metadata, not part of its index expression | written by S1+S2; the source fixtures never produce the shape (the statuses check builds it by hand) |
| square_base_allocation | compile-time refusal: the terminal's base could not be interned (the Builder `classify` status 3) | needs an allocation injection; no source spelling | the base of the TYPE stands in the terminal of the final square: `docs/spec/BRACKET_SUBPARSER.en.md#square-occurrence-graph` (the final atom `]field`), `html/LMX_grammar.en.md` :1095: "The form `[5]type` in a type position describes an array of size 5", the author's clarification `work_plan.md#coordination-20261211`, :83; a refusal on a failed allocation names its real stage: `docs/spec/LMX_semantics.en.md#edit-api-failures`, :3663: "Diagnostics report the real stage and location, not invented success." | written by S1+S2 in the Builder `classify`; the refusal is not claimed by the source fixtures — the allocation proof stays open (from_sol §6, the last Terra status) |
| extent_allocation | compile-time refusal: the extent read failed to allocate (the extent read status −1) | needs an allocation injection; no source spelling | a refusal on a failed allocation names its real stage: `docs/spec/LMX_semantics.en.md#edit-api-failures`, :3663: "Diagnostics report the real stage and location, not invented success." | written by S1+S2 in `kernel/extent.lm2`; not claimed by the source fixtures — the allocation proof stays open |
| occurrence_expression | compile-time refusal of the lowering (a named lowering refusal, not a binding one): a selected occurrence whose number is written as an expression binds with the run-time-selection mark (K50), and the lowering refuses it until S5b lowers the selection at run time — one evaluation, the bounds check and its refusal, the differing TYPEs of same-named members (K50, decisions 2–4) | `s\[k]f` with `int: k`, inside a method the lowering lowers (`cases/struct_occurrence.lm2` holds the constant acceptance; the expression case is claimed by `tests/lower-reference.txt`, case `refuse_occurrence_expression`, and its binding by `tests/binding-reference.txt`, case `path_occurrence_word`) | `html/LMX_semantics.en.md` 13.1: "The index can be any expression returning `size_t`; it is evaluated once."; the bracket contract, §9: "A named occurrence obtains the owner and index before selecting by name."; the lead's division of the slice: `LMX_blog/q/coder-self-answers-20261212.md#k50-occurrence-provider`, decisions 2–3 | written by S5a-2 in the lowering (`kernel/lower.lm2`, the square branch of the operand, the rule `occurrence_expression`); the mark lives in the binding result (`Binding\selections`), which no consumer reads as a statically selected member — it is no refusal row of its own |
| member_name | compile-time refusal of the lowering: the member word that a selected occurrence names is not in its binding result (needs an allocation injection at the binding; no source spelling) | — | `docs/spec/BRACKET_SUBPARSER.en.md#square-occurrence-graph`: the terminal keeps the name; a refusal on a failed allocation names its real stage: `docs/spec/LMX_semantics.en.md#edit-api-failures`, :3663 | written by S5a-2 in the lowering (`kernel/lower.lm2`, `Lower\job_result_to_int\member`, the rule `member_name`); not claimed by the source fixtures |
| member_name_clash | compile-time refusal of the lowering: the C names of the places of one DATA meet — a name the DATA keeps more than once is written with the number of its occurrence after it (`field_0` beside two `field`), and another member holds just that name; the two would be one place in the C record | `int: field 10`, `int: field 20`, `int: field_0 5` in one DATA (`tests/lower-reference.txt`, case `refuse_member_name_clash`) | K50, decision 3: a name met once keeps its C name, a repeated one carries its number in each occurrence, so that the C of the record and of every access agree — the record has one place per member (`docs/spec/LMX_semantics.en.md#structure-index`: the consumer returns the selected place) | written by S5a-2 in the lowering (`kernel/lower.lm2`, `Lower\binding_data_place_to_int\clashes`, the rule `member_name_clash`); claimed by the `lower` reference |
| l1_control_form | compile-time refusal of the generated-L1 binding: an `l1_label` or `l1_jump` whose form is wrong — no name field, the name not a portable atom, extra fields, or not a plain-class member | no source spelling: reachable only through `bind_l1`; the P2 cases `l1_control_flow`, `l1_binding_jump`, `lower_control_roundtrip` hold the receipts | design/stage-3-translator P2 (the label/jump contract; `kernel/binding.lm2`, `framed`) | written by the P2 slice; the receipts are the P2 publication ones (VERIFICATION, «Срез P2», 11 December) |
| l1_control_context | compile-time refusal of the generated-L1 binding: the visible-name collision walk of a label or jump failed internally | no source spelling: reachable only through `bind_l1` | the same P2 contract | written by the P2 slice |
| l1_control_reserved | compile-time refusal of the generated-L1 binding: the label name collides with a live reserved name | no source spelling: reachable only through `bind_l1` | the same P2 contract | written by the P2 slice |

## Open

1. D050 and the depth field that attaches to nothing: whether the compile-time semantics refuses 268 and 425 is the separate question Opus named; D050 stays a compile-time refusal.
2. The D-codes with no record: D056, D110, D113, D121, D122, D123, D124. Stage 3 writes their tests from the rules.
3. Narrowing inside compiled methods (P2, S3; Opus, 8 Dec): the parser refuses no portable-name form and no dotted path. The refusal of a dotted path (D049, D036) and that of a declared name that is not portable (S9) inside the tree of compiled methods are compile-time checks of stage 3, written by P3 on 9 Dec: the dotted word that names nothing is B1, the non-portable declared name is the contract of a declaring receiver, S9 (`html/LMX_grammar.en.md#foreign`, "7.3 Dots inside a word").
