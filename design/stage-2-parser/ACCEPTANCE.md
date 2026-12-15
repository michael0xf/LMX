# Stage 2 acceptance: bullets against evidence

Draft for Opus's review, revision 6, 8 Dec 2026. Basis: `main` at `77046fa0e`; the last WSL run is `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, 21 of 21). The quotes are copied from `work_plan.md` by a script, not retyped.

**Current boundary, 14 Dec.** A leading `\` denotes the lexical scope, for example `\field`; `@\`
addresses that scope. A complete path is one Structure with head `\`, and its parts adjoin without spaces.
An occurrence is written `S\(i)field` and preserves the full written form and expression. Prefix `@` takes an
address; postfix `@` dereferences. The previous `node\` and `up.` spellings no longer denote lexical scope.
Families are written `sys.*`, `math.*`, `c.*` and `py.*`; a trailing dot alone does not name a family, while
complete service names such as `sys.operators` retain their spelling. The dated evidence below describes its
original snapshots, not acceptance of the current rule. See [the current rules](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md)
and [SIGNS](SIGNS.md#c9-точка).

**Rule applied.** A bullet is *done* only when a run that checks it has passed on the current tree. *Partly done*: some code or checks exist, but a required part has no passing run on the current set. *Open*: no code or no run.

**Hosts** (Opus, 8 Dec). Rows of `lmx-dev/kernel-draft/VERIFICATION.md` with the target `linux`, `lp64` are Opus's WSL runs; their folders are on WSL under `/opt/apps/LMX/build2/kernel-draft/verification-*`. The other rows are Windows runs. The rows `2d1b84fff` and `c2f0737e6` of 8 Dec state WSL in the row itself.

**Result: eleven of the twelve bullets are done.** The WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`, 21 of 21) closes P3, P4, S1, S2, S4, S5, S6 and S7; P2, S3 and P5 are done from earlier runs (P2 and S3 for the parser part). P1 stays partly done and waits for three things: Sonnet's sign list and `][`/`)[` (b46a6380d, on WSL now), his `}[` step, and his literal TYPEs.

| ID | Bullet (short) | Status | What remains (one line) |
| --- | --- | --- | --- |
| P1 | Parser knows no programming language; only `[`; meaning of squares, paths and indexes by semantics; types by the builder pass | partly done | waits for Sonnet's sign list and `][`/`)[` (b46a6380d, on WSL now), his `}[` step, and his literal TYPEs (Opus, 8 Dec) |
| P2 | Bare name: every byte outside the parser's forbidden set | done (parser part) | the narrowing inside compiled methods is stage 3 (COMPILE-REFUSALS) |
| P3 | Spaces that do not change the logic are allowed and give one graph | done | none; WSL run of `77046fa0e` (21 of 21) |
| P4 | Every case where a missing space changes the parse is in the catalogue | done | none; WSL run of `77046fa0e` (21 of 21) |
| P5 | Parser works in its own L3 Thread; `sys\fromLmx` exchanges messages with it | done | none; the run of `988877521` is the evidence |
| S1 | Each parser case's expectation is derived from the grammar | done | none; WSL run of `77046fa0e` (21 of 21) |
| S2 | Graph keeps every Frame and group; print in standard form; `{type value}` records; names to the table; builder checks grammar only | done | none; WSL run of `77046fa0e` (21 of 21) |
| S3 | Bare name (same rule as P2) | done (parser part) | the narrowing inside compiled methods is stage 3 (COMPILE-REFUSALS) |
| S4 | Parser fully separate from the language; spaces allowed; catalogue; work goes on (as P3 and P4) | done | none; WSL run of `77046fa0e` (21 of 21) |
| S5 | Name tables are not searched linearly; a large source is not quadratic | done | none; WSL run of `77046fa0e` (21 of 21) |
| S6 | `sys\toLmx` and `sys\fromLmx` agree: printed graph reads back equal | done | none; WSL run of `77046fa0e` (21 of 21) |
| S7 | `if/else/return` at one level stay neighbours; `end` is ordinary data; multi-level dedent needs no extra markers | done | none; WSL run of `77046fa0e` (21 of 21) |

---

## Top section, points 1 to 5

## P1 — point 1 (parser does not know the language)

> Парсер — разборщик языка описания данных; о языке программирования он не знает. Парсеру нужно только имя `[`; смысл квадратных скобок, путей и индексов определяет семантика компиляции и интерпретации, а типы объявлений данных — проход построителя `sys\fromLmx`. Все правила, которые есть в парсере только для языка программирования, убираются ([опись](design/stage-2-parser/GENERALITY-AUDIT.md)).

**Status:** partly done. Re-checked item by item at `988877521` (Opus's order, 8 Dec, after the reboot). Every item of [GENERALITY-AUDIT.md](design/stage-2-parser/GENERALITY-AUDIT.md) is in the table below: A1 to A12, B1 to B3, C1 to C15, D1 to D3, E1 to E7, F1 to F12, G, the document items H1 to H7, the identifier table I1 to I13, and the open points. Each item is in one state: **done** (the commit that did it), **kept** (still in the code by a decision, with the reason and who decided: the author or Opus), or **open** (still in the code, no decision keeps it; the open groups below name the question for Opus). The table states the code and its commits, not a run. In the table, «grammar» means the author's `html/LMX_grammar.en.md`, and the numbers are its section numbers.

**Corrections to the earlier text of this section.** (1) `14d16466e` and `143e6ede8` are not on `main`; their patches are on `main` as `3ff291b0c` and `90debdab6` (same patch id, checked). The verification row of `8412acec3` names the pre-rebase hashes. (2) `14d16466e` is parser work on `@` and squares, not Thread work. (3) `c2f0737e6` cancels the formatting check; the C9 change is `b0e501956`, and row 75 of `VERIFICATION.md` records that run for `c2f0737e6` with `b0e501956`.

**Earlier runs (kept as evidence, not as the re-check):**
- `9e82efdcd` (with `ce68e6434`, `8df0bec94`, `79c55da4b`, `e84f7aaf4`): the row states that bracket resolution is absent from the builder and that the parser knows no TYPE; run `verification-20261208-184919-569f5ca30d1d`, PASS 20/20 (target linux, lp64: WSL).
- `ff60f99d0`: squares and heads are read by the general parser with no sub-parser; a colon without a head is an atom; a number is never a head; run `verification-20261208-112047-cbca928a6def`, PASS 18/18 (WSL; the set then had 385 records, 9 waiting for rewrite).
- `1f1ba30cb`: bracket resolution in the builder was cancelled by the author the same day; run `verification-20261208-171339-8b08e578168b` records the state before the cancellation, so it is not evidence for the current state.

**Audit items at `988877521`:**

| Item | State | Commit, decision (who), or open place |
| --- | --- | --- |
| A1 graph reads squares with `resolve = 1` | done | `ce68e6434`: squares are read as written; the author, 8 Dec: the square's meaning is read at compilation |
| A2 square resolution in the reader, `call_count` | done | `ce68e6434` |
| A3 Builder places: standalone, extent, suffix, head_suffix, step | done | `ce68e6434`: no Builder call and no `head_suffix` in fields.lm2 |
| A3 prefix role of a square: `squared`, `based`, prefix chain | kept | Opus, 8 Dec (group 1): a grammar form, the composite-head glue (grammar 4.1 to 4.2); `type_base_follows` renamed `base_follows` by Sonnet |
| A4 glued squares: after a word, and after a closing bracket | open: decided, code pending | the author, 8 Dec: a square glued after a word is `word[` (7220d6611); a square glued after a closing bracket belongs to the item before it (842e2652a; `f(a)[i]` gives the Frame `f`, then `)[` with `i`). The claim «a[i] and a [i] are the same» is withdrawn. Code: Sonnet |
| A5 Builder call `document_field_to_int` with an operation | done | `ce68e6434` removed the Builder call. The glue of `arr[` (fields.lm2:517) is kept by the author's square rule (`html/LMX_grammar.en.md:928`); the sign test (309) belongs to C1 |
| A6 a closed part followed by `[`, a backtick, a word or a colon continues the expression | kept | Opus, 8 Dec (group 2): grammar 4.1, «a composite head can also have a bounded base» (`@(N)(Model): q`) |
| A7 head start skips operators and path steps | open: decided, code pending | Opus, 8 Dec (group 3): behaviour kept (grammar 3.2 to 3.3); the sign list `is_depth_operator_byte` goes; Sonnet |
| A8 TYPE shape of arrays and pointers in the parser | done | `79c55da4b`: TYPE heads are read by the builder pass (the author's point 1 of the work plan) |
| A9 extent and integer size of an array | done | `79c55da4b` |
| A10 system TYPE of a head word | done | `79c55da4b` |
| A11 declaration records through Admission | done | `79c55da4b`: parser.lm2 has no Admission call |
| A12 name test of a square head | done for the use; the name `[` kept | `79c55da4b` moved the test; the parser keeps the name `[` (parser.lm2:606), as the author's rule says: the parser needs only the name `[` (`html/LMX_grammar.en.md:928`) |
| B1 `void` spelled in the parser | done | `79c55da4b` (named in its commit message) |
| B2 counting `@` as pointers in a word | done for the count; the reading kept | `79c55da4b` removed `word_to_size_t`; `@` glued to its word is part of that word (square blog, 8 Dec, Opus's note of the author: `@type` and `@ type` differ) |
| B3 `@` run keeps a prefix chain over atoms | kept | Opus, 8 Dec (group 1), with A3: «[] повторяют поведение @ везде» |
| C1 comma part holding a sign becomes a group | kept | the author, 9 Dec: an Expression is a Structure, the comma ends it (grammar 2.3); no line rule (`LMX_blog/2026-12-09-old-parser-is-the-reference.md`) |
| C2 operator-sign test | done | `b0e501956`: one list of signs (`Text\value\is_sign`); `operator_sign` removed |
| C3 depth operator bytes | open: decided, code pending | Opus, 8 Dec (group 3): the list goes; before `(` only a word makes a call head, from the one forbidden set; Sonnet |
| C4 call and colon heads; no call after an operator byte | open: decided, code pending | Opus, 8 Dec (group 3): the colon and call forms kept (grammar 2.1); the exception goes with C3; Sonnet |
| C5 `:=` and `::` tokens | kept | grammar 3.2 (`#operators`): composite symbols are read whole |
| C6 `.:` is an atom | kept | grammar 3.2: `.:` is read whole (same section) |
| C7 `.(E)` depth Frame and dot boundaries | kept | grammar 5.6 (`#operation-depth`): the parser never refuses `.(E)`; Opus, 8 Dec (D050) |
| C8 `.(E)` that attaches to nothing | partly done | the refusal moved to compile time (Opus, 8 Dec, D050; records 268 and 425 are trees); the Frame reading is kept (C7) |
| C9 a dot inside a word | done | `b0e501956`: a byte of the word (grammar 7.3, `#foreign`, the author's rule) |
| C10 stream names `?` and `:` | done | `b0e501956` removed them. Kept: `[`, `#`, `.`, `{` (grammar 2.7, 2.8, 5.6; `[` by the author's rule of 8 Dec) |
| C11 count of open `?` per level | done | `b0e501956`; `pending` (parser.lm2:1102) is the block-text delimiter, not a conditional |
| C12 pairing of `?` and `:` with five faults | done | `b0e501956`; grammar 3.5 (`#conditional-slice-grammar`): «The parser has no rule for this form», from the author's words in `f57f91719` |
| C13 `late_code` for conditional faults | done | `b0e501956` |
| C14 fault 6 after `;` or before a separator | done | `b0e501956` |
| C15 `?` fields counted by name | done | `b0e501956` |
| D1 quoted comparisons with `return`, `end`, `until`, `if`, `else`, `cast`, `sizeof`, `c.`, `py.` | kept (none found) | grep of kernel/*.lm2: none. The author, 6 and 7 Dec: no trailer role; `end` is ordinary data |
| D2 `declared_name` identifier test | done for the set; the backtick kept | `8df0bec94`: the author's decision of 8 Dec, identifiers by the parser's forbidden set; exact backtick tokens kept (grammar 1.2, `#identifiers`) |
| D3 atom word rule | done | `8df0bec94`: a word is a byte outside the forbidden set (the author, 8 Dec) |
| E1 a number is never a head | kept | the author, 8 Dec (comment at scan.lm2:338; grammar 1.3, `#numbers`) |
| E2 spelling: decimal, octal, hex, floating | kept | grammar 1.3 (`#numbers`): ANSI C and C99 spelling |
| E3 C TYPE of a number by suffix and magnitude | done (Astra's re-audit, 9 Dec): the parser keeps the spelling (parser.lm2), the builder pass of sys\fromLmx asks `Literal\arena_literal\typed` (builder.lm2), which reads the suffix and the magnitude (literal.lm2) | Opus, 8 Dec (group 4): the TYPE choice goes to the builder pass of sys\fromLmx; the parser needs no TYPE descriptor; Sonnet writes a design first |
| E4 `wchar_t` units and surrogate pairs | done (Astra's re-audit, 9 Dec): a wide string is the Array of its `wchar_t` units, made by the same builder pass (`Literal\text_count_units\wide`) | Opus, 8 Dec (group 4): the units go to the builder pass with E3; Sonnet's design first |
| E5 quote marks and fences | kept | grammar 1.4 (`#c-strings`) |
| E6 braces inside strings start marks | kept | grammar 2.8 (`#mix`) and 2.8.3 («Marks inside strings») |
| E7 fault inside a string mark gives no tree and no diagnostic | kept | grammar 2.8.3, checked: «A malformed candidate inside a string is ignored as a mark without invalidating the string» |
| F1 raw comment and block fences | kept | grammar 2 (`#source-forms`) and 2.7 (`#comments`) |
| F2 `#` comments and disabled source | kept | grammar 2.7 (`#comments`) |
| F3 `{...}` marks become `{` Structures | kept | grammar 2.8 (`#mix`) |
| F4 headless group after a short form | kept | grammar 2.1 (`#frames`) |
| F5 `;` segments and blank lines | kept | grammar 2.3 (`#separators`) |
| F6 positional skip and absent actuals | kept | grammar 2.3 (`#separators`, missing positions) |
| F7 BOM and spaces after an opening bracket | kept | grammar 2 (`#source-forms`) |
| F8 level dots and indentation errors | kept | grammar 2.4 (`#levels`) |
| F9 Frame with a tail | kept | grammar 2.1 (`#frames`) |
| F10 unmatched closing brackets and bounded forms | kept | grammar 2.5 (`#bounded`) |
| F11 stream constants `step`, `phase`, `event`, `form` | kept | internal names of the stream, not source forms |
| F12 compact pieces | kept | Opus, 8 Dec (group 1): the form (grammar 2.5) and the prefix shape |
| G callers of Builder, Admission and Types for TYPE | done | `79c55da4b` and `ce68e6434`. The parser still calls `Types` for record kinds and `Literal` for literal records (kept as data); E3 and E4 are done in the builder pass |
| H1 header says the meaning is read later | done | `16b4b60e0`: the header cites `#array-rank-and-values` and says the meaning is read at compilation or interpretation |
| H2 `%` comments in fields.lm2 | done | `16b4b60e0`: no `%` comment is left |
| H3 «grammar 5.6» in a comment | done | `16b4b60e0`: anchor `#operation-depth` |
| H4 «grammar 1.2-1.4» in scan.lm2 | done | `16b4b60e0`: anchors |
| H5 «each square resolved» (parser.lm2:43) | done | `ce68e6434` |
| H6 spec section 30 (Dynamic type-prefix counts) and the TYPE meaning | open: decided, docs task | Opus, 8 Dec (group 5): the meaning moves to the semantics book's TYPE section; the grammar keeps the retained form and a link. Part 1 (section 14, line 498) is done |
| H7 bare citations «grammar 2.5» | done | ab62980fc: `fields.lm2:509` and `parser.lm2:522` name `#bounded`; Opus, 8 Dec (group 5). Sonnet's rewrite of the same lines goes on top |
| I1 portable bare identifier (ASCII) | kept | the author, 8 Dec: the parser keeps the forbidden set; the portable form is checked by compilation (stage 3); `html/LMX_grammar.en.md:138` |
| I2 `is_bare_identifier_start` | done | `8df0bec94` |
| I3 `is_bare_identifier_rest` | done | `8df0bec94` |
| I4 bytes 128 and above, and `.`, inside a word | kept | the author, 8 Dec: forbidden set (`8df0bec94`) |
| I5 word start byte | kept | the author, 8 Dec: the same rule |
| I6 `byte_ends_operand` | done | `3ff291b0c` (paths are atom streams) |
| I7 depth operator bytes | open | the same as C3 |
| I8 backtick starts an exact token | kept | grammar 1.2 (`#identifiers`) |
| I9 structural bytes | kept | text.lm2; one list since `b0e501956` |
| I10 translator: Unicode `isalnum` and `isalpha` | kept | Opus, 8 Dec (group 5): no change; the bootstrap is a translator and goes away after B2/B3 |
| I11 translator: C names | kept | Opus, 8 Dec (group 5): no change |
| I12 catalogue path words | kept | Opus, 8 Dec (group 5): no change |
| I13 lexer test checks the identifier classes | done | `8df0bec94` |
| Open point 1 (grammar 14 and 22) | partly done | the same as H6 |
| Open point 2 (bare-word set) | done | decided by the author, 8 Dec (`8df0bec94`); the portable form is stage 3 |
| Open point 3 (dots in words, door names) | done | `b0e501956`; grammar 7.3: the door names are for compilation |
| Open point 4 (grouping and conditionals) | partly done | conditionals done (`b0e501956`); the comma group kept (C1); C3 open; C6 to C8 kept |

**Decisions of Opus, 8 Dec** (recorded with the items in [GENERALITY-AUDIT section 7](design/stage-2-parser/GENERALITY-AUDIT.md)): group 1, prefix roles kept (A3, B3, F12); group 2, A6 kept and A4 rewritten to the author's rule (842e2652a, NS-14); group 3, operator bytes: behaviour kept, the sign list goes (A7, C3, C4, I7); group 4, literals: spelling kept in the parser, the TYPE choice to the builder pass (E3, E4); group 5, the H6 docs task, H7 done (ab62980fc), I10 to I12 kept. The code changes for groups 2 to 4 are Sonnet's.

**Remains:** P1 stays partly done. It waits for three things: Sonnet's sign list and `][`/`)[` (b46a6380d, running on WSL now); his `}[` step; and his literal TYPEs (Opus, 8 Dec). The table states the code and its commits, not a run.

## P2 — point 2 (bare name)

> Голое имя — всё, что не входит в набор запрещённых символов самого парсера (структурные символы и знаки грамматики данных); переносимую форму имён внутри дерева компилируемых методов проверяет семантика компиляции.

**Status:** done (parser part). The 801-record run of `988877521` covers the `@` records and record 563; the narrowing inside compiled methods is stage 3.

**Evidence:**
- `8df0bec94`: a bare word is every byte outside the data grammar's own set; `b0e501956`: signs and words by one list each.
- `b0e501956` (C9): signs by the common list; a dot inside a word is a word byte; the parser has no `c.` or `py.` doors and no `?`/`:` pair rule. Run `verification-20261208-193910-aea0cbc15a83`, PASS 20/20 (WSL), recorded for `c2f0737e6` with `b0e501956` (`c2f0737e6` itself cancels the formatting check); reported as WSL 20/20 in commit `e200e4e6e`.
- Run `verification-20261208-184919-569f5ca30d1d` (`9e82efdcd`, WSL): the printer case includes the bare name `ёж$` (`lmx-dev/kernel-draft/tests/printer.lm2`, line 51).

**Remains:** none for the parser part. The narrowing inside compiled methods (portable names, dotted paths) is stage 3, noted in `design/stage-3-translator/COMPILE-REFUSALS.md`.

## P3 — point 3 (spaces allowed, one graph)

> Везде, где пробел не нарушает логику разбора, он разрешён и граф не меняет. Это проверяет набор хитрых тестов: семейства записей, которые отличаются только пробелами и дают один граф.

**Status:** done, from the WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`: 21 of 21).

**Evidence:**
- Families: `09c285fdb` (paths as atom streams, spacing family); `e84f7aaf4` (the 29 spacing families join the set); `c80d51469` (39 records: `spacing5_at`, `spacing5_sq`, `spacing5_path`, `spacing5_cond`, `spacing5_sign`; the same expected tree for each pair that differs only by spaces).
- `e84f7aaf4` is named in the row of `9e82efdcd` (PASS 20/20, WSL), but it is not in the history of `2decd75ea`, the last parser_set run with a stated record count (526).

**Remains:** none; the run is the evidence (Opus, 8 Dec).

## P4 — point 4 (catalogue of no-space cases)

> Все случаи, где отсутствие пробела меняет разбор, собираются в каталог ([NO-SPACE-CASES](design/stage-2-parser/NO-SPACE-CASES.md)) и разбираются с автором позже; сами исполнители их не решают. Каталог самосборку не задерживает: закончив парсер, работа идёт дальше по ядру, не дожидаясь разбора.

**Status:** done, from the WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`: 21 of 21).

**Evidence:**
- `design/stage-2-parser/NO-SPACE-CASES.md`: NS-01 to NS-21 from earlier commits; NS-22 to NS-44 and five rows of the families table in `c80d51469`.

**Remains:** none; the run is the evidence (Opus, 8 Dec).

## P5 — point 5 (parser in its own L3 Thread)

> Парсер работает в своём L3 Thread; `sys\fromLmx` обменивается с ним сообщениями.

**Status:** done, from the WSL run of `988877521` (`verification-20261208-221223-0177ef478730`; VERIFICATION `5317a0c2d`: 21 of 21 checks, the parser in its own Thread, all 801 records). The Thread is started by R0, and `sys\fromLmx` asks it by message (`b5b4aad24`).

**Evidence:**
- Design only: `design/stage-2-parser/PARSER-THREAD.md` (`9ccfb72ec`); its status says no code is written before agreement.
- `lmx-dev/kernel-draft/kernel/parser.lm2` has no reference to a Thread (grep, `988877521`). Sonnet's Thread commit is `b5b4aad24` (pushed, 19 files; not yet run). `14d16466e` is parser work on `@` and squares, not Thread work; its copy on `main` is `3ff291b0c`.

**Remains:** none for this bullet; the run is the evidence (Opus, 8 Dec).

## S1 — expectations derived from the grammar

> Набор разбора автора ([`tests/parser`](tests/parser/README.ru.md)): у каждого случая ожидание выведено из грамматики.

**Status:** done, from the WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`: 21 of 21).

**Evidence:**
- `tests/parser/current/expectations.json`: 801 records; every record has an authority note (none empty); 385 say 'derived' in history or authority; 64 carry a diagnostic.
- Last full parser_set PASS: 526 records, `2decd75ea`, run `verification-20261208-153401-492267ee37ef` (479 s). The row states no target; by Opus's statement the rows without a target are Windows runs, so this one is a Windows run.
- Regenerated set (Sonnet, 8 Dec): all 801 records taken except 35 skipped with reasons: 9 counters of the former tool, 13 graph dumps, 5 Mix scans, 7 open author questions, and record 563 (now rewritten here). 766 cases, exit 0 reported.

**Remains:** none; the run is the evidence (Opus, 8 Dec).

## S2 — the graph keeps what is written

> Граф хранит всё написанное по смыслу: каждый Frame и группу. Способы записи — отступы, ограды, пустые строки, разделители, короткая, блочная и скобочная формы — своей записи не оставляют: `sys\toLmx` печатает стандартное оформление ([автор, 7 декабря](LMX_blog/2026-12-07-forms-in-the-clean-graph.md); грамматика 7.2.1). Конечные объявления примитивов лежат записями `{type value}`, остальное — Structure. Имена уходят в таблицу. Построитель проверяет только грамматику и имён не разрешает.

**Status:** done, from the WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`: 21 of 21).

**Evidence:**
- `ecd52b297` (step 3: levels, fences, blank lines, comments, reading in parts): the `parser_stream` case, 88 sources byte by byte against former P0 trees; PASS 17/17, WSL, `verification-20261208-053948-f5b60651a61b`.
- `e3c634874` (step 4: reading of fields; parser_set of the 392 step-4 records): PASS 18/18, WSL, `verification-20261208-091751-38b094840fc1`.
- `0fcc88cb3` (the record rule: the translator's admission; lists `[...]` are records): PASS 17/17, WSL, `verification-20261208-061913-46fcb95783ce`.
- `9e82efdcd` (printer case): PASS 20/20, WSL, `verification-20261208-184919-569f5ca30d1d`. The printer test checks the TYPE records (`printer.lm2`, lines 3 to 4).
- `d1eb577bb` (names in the table; strings stay data of the graph): PASS 18/18, WSL, `verification-20261208-162351-1434b6cff14c`.

**Remains:** none; the run is the evidence (Opus, 8 Dec).

## S3 — bare name

> Голое имя — всё, что не входит в набор запрещённых символов самого парсера (структурные символы и знаки грамматики данных); списка допустимых символов у парсера нет, переносимую форму имён внутри дерева компилируемых методов проверяет семантика компиляции. Сделать сейчас, до самосборки ([автор, 8 декабря](LMX_blog/2026-12-08-square-meaning-at-compile.md)).

**Status:** done (parser part), as P2; the narrowing inside compiled methods is stage 3.

**Evidence:**
- Same rule as P2; the evidence is the same (`8df0bec94`, `b0e501956`, `c2f0737e6`, and the WSL runs named there).

**Remains:** none for the parser part; the narrowing inside compiled methods is stage 3, as for P2.

## S4 — parser fully separate from the language

> Парсер полностью отделён от языка. Везде, где пробел не нарушает логику разбора, он разрешён и граф не меняет; набор хитрых тестов проверяет каждую такую пару записей. Все случаи, где отсутствие пробела меняет разбор, собраны в каталог для разбора с автором; после этого работа идёт по плану дальше с тем, что есть ([автор, 8 декабря](LMX_blog/2026-12-08-square-meaning-at-compile.md)).

**Status:** done, from the WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`: 21 of 21).

**Evidence:**
- Same as P3 (families) and P4 (catalogue); the evidence is the same.

**Remains:** none; the run is the evidence (Opus, 8 Dec).

## S5 — name tables are not searched linearly

> Таблицы имён ядра (имена, имена слотов, объявления) ищут не линейным просмотром: разбор большого источника в одну арену не квадратичен (Sonnet, 8 декабря: линейные списки сделали одно длинное чтение неподъёмным).

**Status:** done, from the WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`: 21 of 21).

**Evidence:**
- `d1eb577bb`: one bucket index over the rows of spellings, slot names and declarations; 80,000 lines of different names parse in 0.78 s, against more than 120 s for 40,000 before the change (row text). PASS 18/18, WSL, `verification-20261208-162351-1434b6cff14c`.

**Remains:** none; the run is the evidence (Opus, 8 Dec).

## S6 — `sys\toLmx` and `sys\fromLmx` agree

> `sys\toLmx` и `sys\fromLmx` согласованы: напечатанный и снова прочитанный граф равен исходному.

**Status:** done, from the WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`: 21 of 21).

**Evidence:**
- `tests/printer.lm2` (header, lines 3 to 4): every source of the parser sets and of `printer-sources.txt` must read back into an equal graph; the check fails when fewer than 300 cases are equal (lines 111 to 112).
- `9e82efdcd`: PASS 20/20, WSL, `verification-20261208-184919-569f5ca30d1d`. An earlier run on `27ef2996e` (`verification-20261208-181354-4b1d73462144`) gave 19/20: the printer failed on undefined bytes of `2.5L` on Linux; the row lists the padding fix.
- `2d1b84fff` (defined bytes of records: one helper zeroes the alignment): PASS 20/20, WSL, `verification-20261208-190921-93024bce04bb`. Its tree does not contain `c80d51469`, the 39 records.
- `c2f0737e6` (C9): PASS 20/20, WSL, `verification-20261208-193910-aea0cbc15a83`; commit `e200e4e6e` records both as WSL 20/20 each.

**Remains:** none; the run is the evidence (Opus, 8 Dec).

## S7 — neighbours, `end` as data, multi-level dedent

> `if/else/return` одного уровня остаются соседями; аналогичное нейтральное поведение действует для произвольных имён. `end` может быть обычными данными; его явное использование как инструкции проверяет семантика соответствующего контекста. Многоуровневый dedent принимается без дополнительных маркеров.

**Status:** done, from the WSL run of `77046fa0e` (`verification-20261208-223441-9edf06512ac0`, VERIFICATION `a81e1b5d0`: 21 of 21).

**Evidence:**
- The kernel parser needs no marker for a multi-level dedent (Opus, 8 Dec). Records that check it: `group_bracket_two_level_drop_refused.lmx` (55), `group_bracket_end_closes_block.lmx` (56), `group_index_end_closes_block.lmx` (57), `slice_dotted_document.lmx` (281), and `group_two_level_drop_refused.lmx` (54); all exit 0.
- `end` as ordinary data: records 56, 57 and 281 hold `end: Point` as a node at the level of `Point` (exit 0).
- `if/else/return` at one level stay neighbours: `value_return_one_level_after_block.lmx` (exit 0; `finally:` then `return:` at the same level).
- Not a contradiction (Opus, 8 Dec). The `---` in `lmx-dev/kernel-draft/kernel/conversion_table.lm2` (before `row:` in `9e0cae4c0`; before `admits:` and `build:` in `fcd156cb6`) serves the former P0 reference check, which refused the unmarked dedents (Sonnet, 8 Dec), and the coding-style rule.
- Record 54 keeps its stale name `group_two_level_drop_refused`: the name predates the 6 Dec rule, and its history says so; a rename would break the record's history (Opus, 8 Dec).

**Remains:** none; the run is the evidence (Opus, 8 Dec).

---

## Audit items (`design/stage-2-parser/GENERALITY-AUDIT.md`, section H), revision 2

Superseded by the P1 table, checked at `988877521`: D1 to D5 are done (`16b4b60e0`, `ce68e6434`), and D6 is partly done. The proposals below are kept as they were written on 8 Dec. `d3cd5c12f` is not an ancestor of `main` at `988877521`. Citations follow Opus's rule (8 Dec): name the document by anchor, not by a bare number. The author's document is `html/LMX_grammar.en.md`; the audit's numbers come from a different (spec) numbering.

| ID | Location now | Proposed form | Note |
| --- | --- | --- | --- |
| D1 | `fields.lm2:8` | "Every [...] is read alike; its meaning is read at compilation or interpretation (`html/LMX_grammar.en.md#array-rank-and-values`, section 5)." | Sonnet's wording, 8 Dec. |
| D2 | `fields.lm2:36`, `957`, `1137` | `%` becomes `#`; the rule is cited as `html/LMX_grammar.en.md#comments` (section 2.7) | The author's grammar has no `%` at all. |
| D3 | `fields.lm2:854` | "(`html/LMX_grammar.en.md#operation-depth`, section 5.6)" | Not a defect (Sonnet); anchor form only. |
| D4 | `scan.lm2:3-4`, `scan.lm2:337` | "(`html/LMX_grammar.en.md#identifiers`, `#numbers`, `#c-strings`, `#operators`)" | Not a defect (Sonnet); line 337 says "grammar, names" with no number. |
| D5 | `parser.lm2:43` | removed | Already gone (Sonnet). |
| D6 | not a code comment | none | The sentence is in the spec sources: `docs/spec/LMX_grammar.en.md:498` already reads "a written nonempty square after its target; semantic analysis at compilation or interpretation". The audit's sections 14 and 22 are spec numbers. The other claim, `[](3)` as TYPE, needs a check before any edit. |

Anchor facts, checked in `html/LMX_grammar.en.md`: `#paths` is placed before section 4 (Composite heads), not before the path steps; the path steps are section 6.1, under `#field-paths-and-updates`. Section 5.5 (Index suffixes) has no anchor of its own: `#array-slices` precedes 5.5.1. `#bounded` is section 2.5, and `#sized-array-postfix` precedes section 5.2 (square prefixes, with `[](3)int`).

Other numbered citations: at `988877521` two bare citations remain, both «grammar 2.5» (`fields.lm2:509`, `parser.lm2:522`); they are P1 item H7. The count of 18 from revision 2 is superseded.

The audit's open points (section 6): points 2 and 3 appear resolved in code (`8df0bec94`, `b0e501956`), but the audit file is not updated. Point 1 (D6) is open.
