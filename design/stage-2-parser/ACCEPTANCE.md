# Stage 2 acceptance: bullets against evidence

Draft for Opus's review, revision 2, 8 Dec 2026. Basis: `main` at `e200e4e6e`, plus the manifest changes of this revision (record 563, and the name note on record 54). The quotes are copied from `work_plan.md` by a script, not retyped.

**Rule applied.** A bullet is *done* only when a run that checks it has passed on the current tree. *Partly done*: some code or checks exist, but a required part has no passing run on the current set. *Open*: no code or no run.

**Hosts** (Opus, 8 Dec). Rows of `lmx-dev/kernel-draft/VERIFICATION.md` with the target `linux`, `lp64` are Opus's WSL runs; their folders are on WSL under `/opt/apps/LMX/build2/kernel-draft/verification-*`. The other rows are Windows runs. The rows `2d1b84fff` and `c2f0737e6` of 8 Dec state WSL in the row itself.

**Result: no bullet is done.** Eleven are partly done; one is open (P5). Sonnet reports a regenerated reference of 766 cases, exit 0, out of 801 manifest records, with 35 records skipped for stated reasons. No WSL row covers that regenerated set yet, so every partly-done bullet waits for a checked run of it. Opus reviews this document after that run.

| ID | Bullet (short) | Status | What remains (one line) |
| --- | --- | --- | --- |
| P1 | Parser knows no programming language; only `[`; meaning of squares, paths and indexes by semantics; types by the builder pass | partly done | Language-specific rules in `fields.lm2`, `parser.lm2`, `scan.lm2` (GENERALITY-AUDIT) not re-checked; comment pass D1 to D6 waits for Sonnet's push |
| P2 | Bare name: every byte outside the parser's forbidden set | partly done | `@` records of `c80d51469` not yet run; record 563 expects refusal `6@1:1` |
| P3 | Spaces that do not change the logic are allowed and give one graph | partly done | Run of the regenerated set, which includes the 39 records of `c80d51469` |
| P4 | Every case where a missing space changes the parse is in the catalogue | partly done | No run checks completeness; NS-14 and chained squares wait for the author |
| P5 | Parser works in its own L3 Thread; `sys\fromLmx` exchanges messages with it | open | No code; the Thread is a design note only |
| S1 | Each parser case's expectation is derived from the grammar | partly done | WSL run of the regenerated set (766 cases) |
| S2 | Graph keeps every Frame and group; print in standard form; `{type value}` records; names to the table; builder checks grammar only | partly done | No run checks that the builder resolves no names |
| S3 | Bare name (same rule as P2) | partly done | As P2 |
| S4 | Parser fully separate from the language; spaces allowed; catalogue; work goes on (as P3 and P4) | partly done | As P3 and P4 |
| S5 | Name tables are not searched linearly; a large source is not quadratic | partly done | One timing at one size; no scaling check in the suite |
| S6 | `sys\toLmx` and `sys\fromLmx` agree: printed graph reads back equal | partly done | Printer round trip on the current tree (with the 39 records) not yet run |
| S7 | `if/else/return` at one level stay neighbours; `end` is ordinary data; multi-level dedent needs no extra markers | partly done | WSL run of the regenerated set; the kernel parser needs no marker (Opus, 8 Dec) |

---

## Top section, points 1 to 5

## P1 — point 1 (parser does not know the language)

> Парсер — разборщик языка описания данных; о языке программирования он не знает. Парсеру нужно только имя `[`; смысл квадратных скобок, путей и индексов определяет семантика компиляции и интерпретации, а типы объявлений данных — проход построителя `sys\fromLmx`. Все правила, которые есть в парсере только для языка программирования, убираются ([опись](design/stage-2-parser/GENERALITY-AUDIT.md)).

**Status:** partly done

**Evidence:**
- `9e82efdcd` (with `ce68e6434`, `8df0bec94`, `79c55da4b`, `e84f7aaf4`): the row states that bracket resolution is absent from the builder and that the parser knows no TYPE; run `verification-20261208-184919-569f5ca30d1d`, PASS 20/20 (target linux, lp64: WSL).
- `79c55da4b`: the kernel parser knows no TYPE; value or tree is a pass of `sys\fromLmx`.
- `ff60f99d0`: squares and heads are read by the general parser with no sub-parser; a colon without a head is an atom; a number is never a head; run `verification-20261208-112047-cbca928a6def`, PASS 18/18 (WSL; the set then had 385 records, 9 waiting for rewrite).
- `1f1ba30cb`: bracket resolution in the builder was cancelled by the author the same day; run `verification-20261208-171339-8b08e578168b` records the state before the cancellation, so it is not evidence for the current state.

**Remains:** `design/stage-2-parser/GENERALITY-AUDIT.md` still lists language-specific rules in `fields.lm2`, `parser.lm2` and `scan.lm2` (sections A to G); I have not checked which remain after `8df0bec94` and `b0e501956`. The comment items D1 to D6 are in the audit note below; their pass waits for Sonnet's push of `14d16466e`.

## P2 — point 2 (bare name)

> Голое имя — всё, что не входит в набор запрещённых символов самого парсера (структурные символы и знаки грамматики данных); переносимую форму имён внутри дерева компилируемых методов проверяет семантика компиляции.

**Status:** partly done

**Evidence:**
- `8df0bec94`: a bare word is every byte outside the data grammar's own set; `b0e501956`: signs and words by one list each.
- `c2f0737e6` (C9, with `b0e501956`): signs by the common list; a dot inside a word is a word byte; the parser has no `c.` or `py.` doors and no `?`/`:` pair rule. Run `verification-20261208-193910-aea0cbc15a83`, PASS 20/20 (WSL); reported as WSL 20/20 in commit `e200e4e6e`.
- Run `verification-20261208-184919-569f5ca30d1d` (`9e82efdcd`, WSL): the printer case includes the bare name `ёж$` (`lmx-dev/kernel-draft/tests/printer.lm2`, line 51).

**Remains:** The `@` records added by `c80d51469` (`spacing5_at_1` to `spacing5_at_7`) have not been run. Record 563 (`#a\b: 1`) now expects refusal `6@1:1` by the path rule (6.1) and the `#` rule (2.7); Sonnet's regenerated set skips it (his list of skips, 8 Dec). The compile-side check of portable names belongs to semantics (stage 3) and is not checked here.

## P3 — point 3 (spaces allowed, one graph)

> Везде, где пробел не нарушает логику разбора, он разрешён и граф не меняет. Это проверяет набор хитрых тестов: семейства записей, которые отличаются только пробелами и дают один граф.

**Status:** partly done

**Evidence:**
- Families: `09c285fdb` (paths as atom streams, spacing family); `e84f7aaf4` (the 29 spacing families join the set); `c80d51469` (39 records: `spacing5_at`, `spacing5_sq`, `spacing5_path`, `spacing5_cond`, `spacing5_sign`; the same expected tree for each pair that differs only by spaces).
- `e84f7aaf4` is named in the row of `9e82efdcd` (PASS 20/20, WSL), but it is not in the history of `2decd75ea`, the last parser_set run with a stated record count (526).

**Remains:** Run of the regenerated set. The 39 records of `c80d51469` are in the manifest and are not among the skip reasons Sonnet gave (8 Dec); the pairs are checked only when that run passes.

## P4 — point 4 (catalogue of no-space cases)

> Все случаи, где отсутствие пробела меняет разбор, собираются в каталог ([NO-SPACE-CASES](design/stage-2-parser/NO-SPACE-CASES.md)) и разбираются с автором позже; сами исполнители их не решают. Каталог самосборку не задерживает: закончив парсер, работа идёт дальше по ядру, не дожидаясь разбора.

**Status:** partly done

**Evidence:**
- `design/stage-2-parser/NO-SPACE-CASES.md`: NS-01 to NS-21 from earlier commits; NS-22 to NS-44 and five rows of the families table in `c80d51469`.

**Remains:** No run checks that the catalogue is complete. NS-14 and chained squares wait for the author. NS-22 to NS-44 are derived by hand and not yet reviewed by the author.

## P5 — point 5 (parser in its own L3 Thread)

> Парсер работает в своём L3 Thread; `sys\fromLmx` обменивается с ним сообщениями.

**Status:** open

**Evidence:**
- Design only: `design/stage-2-parser/PARSER-THREAD.md` (`9ccfb72ec`); its status says no code is written before agreement.
- `lmx-dev/kernel-draft/kernel/parser.lm2` has no reference to a Thread (grep). Sonnet's Thread work (`14d16466e`) is not pushed.

**Remains:** Implementation, and a run of the parser in its own Thread with messages through `sys\fromLmx`.

## S1 — expectations derived from the grammar

> Набор разбора автора ([`tests/parser`](tests/parser/README.ru.md)): у каждого случая ожидание выведено из грамматики.

**Status:** partly done

**Evidence:**
- `tests/parser/current/expectations.json`: 801 records; every record has an authority note (none empty); 385 say 'derived' in history or authority; 64 carry a diagnostic.
- Last full parser_set PASS: 526 records, `2decd75ea`, run `verification-20261208-153401-492267ee37ef` (479 s). The row states no target; by Opus's statement the rows without a target are Windows runs, so this one is a Windows run.
- Regenerated set (Sonnet, 8 Dec): all 801 records taken except 35 skipped with reasons: 9 counters of the former tool, 13 graph dumps, 5 Mix scans, 7 open author questions, and record 563 (now rewritten here). 766 cases, exit 0 reported.

**Remains:** A WSL run of the regenerated set. The 416 records whose notes do not use the word 'derived' are not reviewed here.

## S2 — the graph keeps what is written

> Граф хранит всё написанное по смыслу: каждый Frame и группу. Способы записи — отступы, ограды, пустые строки, разделители, короткая, блочная и скобочная формы — своей записи не оставляют: `sys\toLmx` печатает стандартное оформление ([автор, 7 декабря](LMX_blog/2026-12-07-forms-in-the-clean-graph.md); грамматика 7.2.1). Конечные объявления примитивов лежат записями `{type value}`, остальное — Structure. Имена уходят в таблицу. Построитель проверяет только грамматику и имён не разрешает.

**Status:** partly done

**Evidence:**
- `ecd52b297` (step 3: levels, fences, blank lines, comments, reading in parts): the `parser_stream` case, 88 sources byte by byte against former P0 trees; PASS 17/17, WSL, `verification-20261208-053948-f5b60651a61b`.
- `e3c634874` (step 4: reading of fields; parser_set of the 392 step-4 records): PASS 18/18, WSL, `verification-20261208-091751-38b094840fc1`.
- `0fcc88cb3` (the record rule: the translator's admission; lists `[...]` are records): PASS 17/17, WSL, `verification-20261208-061913-46fcb95783ce`.
- `9e82efdcd` (printer case): PASS 20/20, WSL, `verification-20261208-184919-569f5ca30d1d`. The printer test checks the TYPE records (`printer.lm2`, lines 3 to 4).
- `d1eb577bb` (names in the table; strings stay data of the graph): PASS 18/18, WSL, `verification-20261208-162351-1434b6cff14c`.

**Remains:** No run checks that the builder resolves no names. The printer check on the regenerated set is pending.

## S3 — bare name

> Голое имя — всё, что не входит в набор запрещённых символов самого парсера (структурные символы и знаки грамматики данных); списка допустимых символов у парсера нет, переносимую форму имён внутри дерева компилируемых методов проверяет семантика компиляции. Сделать сейчас, до самосборки ([автор, 8 декабря](LMX_blog/2026-12-08-square-meaning-at-compile.md)).

**Status:** partly done

**Evidence:**
- Same rule as P2; the evidence is the same (`8df0bec94`, `b0e501956`, `c2f0737e6`, and the WSL runs named there).

**Remains:** As P2.

## S4 — parser fully separate from the language

> Парсер полностью отделён от языка. Везде, где пробел не нарушает логику разбора, он разрешён и граф не меняет; набор хитрых тестов проверяет каждую такую пару записей. Все случаи, где отсутствие пробела меняет разбор, собраны в каталог для разбора с автором; после этого работа идёт по плану дальше с тем, что есть ([автор, 8 декабря](LMX_blog/2026-12-08-square-meaning-at-compile.md)).

**Status:** partly done

**Evidence:**
- Same as P3 (families) and P4 (catalogue); the evidence is the same.

**Remains:** As P3 and P4.

## S5 — name tables are not searched linearly

> Таблицы имён ядра (имена, имена слотов, объявления) ищут не линейным просмотром: разбор большого источника в одну арену не квадратичен (Sonnet, 8 декабря: линейные списки сделали одно длинное чтение неподъёмным).

**Status:** partly done

**Evidence:**
- `d1eb577bb`: one bucket index over the rows of spellings, slot names and declarations; 80,000 lines of different names parse in 0.78 s, against more than 120 s for 40,000 before the change (row text). PASS 18/18, WSL, `verification-20261208-162351-1434b6cff14c`.

**Remains:** One timing at one size. No check in the suite would fail on quadratic growth. A large source in one arena is not timed as its own check.

## S6 — `sys\toLmx` and `sys\fromLmx` agree

> `sys\toLmx` и `sys\fromLmx` согласованы: напечатанный и снова прочитанный граф равен исходному.

**Status:** partly done

**Evidence:**
- `tests/printer.lm2` (header, lines 3 to 4): every source of the parser sets and of `printer-sources.txt` must read back into an equal graph; the check fails when fewer than 300 cases are equal (lines 111 to 112).
- `9e82efdcd`: PASS 20/20, WSL, `verification-20261208-184919-569f5ca30d1d`. An earlier run on `27ef2996e` (`verification-20261208-181354-4b1d73462144`) gave 19/20: the printer failed on undefined bytes of `2.5L` on Linux; the row lists the padding fix.
- `2d1b84fff` (defined bytes of records: one helper zeroes the alignment): PASS 20/20, WSL, `verification-20261208-190921-93024bce04bb`. Its tree does not contain `c80d51469`, the 39 records.
- `c2f0737e6` (C9): PASS 20/20, WSL, `verification-20261208-193910-aea0cbc15a83`; commit `e200e4e6e` records both as WSL 20/20 each.

**Remains:** The printer round trip on the current tree, which contains the 39 records of `c80d51469`, has not been run; the regenerated set run is pending.

## S7 — neighbours, `end` as data, multi-level dedent

> `if/else/return` одного уровня остаются соседями; аналогичное нейтральное поведение действует для произвольных имён. `end` может быть обычными данными; его явное использование как инструкции проверяет семантика соответствующего контекста. Многоуровневый dedent принимается без дополнительных маркеров.

**Status:** partly done

**Evidence:**
- The kernel parser needs no marker for a multi-level dedent (Opus, 8 Dec). Records that check it: `group_bracket_two_level_drop_refused.lmx` (55), `group_bracket_end_closes_block.lmx` (56), `group_index_end_closes_block.lmx` (57), `slice_dotted_document.lmx` (281), and `group_two_level_drop_refused.lmx` (54); all exit 0.
- `end` as ordinary data: records 56, 57 and 281 hold `end: Point` as a node at the level of `Point` (exit 0).
- `if/else/return` at one level stay neighbours: `value_return_one_level_after_block.lmx` (exit 0; `finally:` then `return:` at the same level).
- Not a contradiction (Opus, 8 Dec). The `---` in `lmx-dev/kernel-draft/kernel/conversion_table.lm2` (before `row:` in `9e0cae4c0`; before `admits:` and `build:` in `fcd156cb6`) serves the former P0 reference check, which refused the unmarked dedents (Sonnet, 8 Dec), and the coding-style rule.
- Record 54 keeps its stale name `group_two_level_drop_refused`: the name predates the 6 Dec rule, and its history says so; a rename would break the record's history (Opus, 8 Dec).

**Remains:** A WSL run of the regenerated set, which contains these records (Sonnet's report: exit 0).

---

## Audit items (`design/stage-2-parser/GENERALITY-AUDIT.md`, section H), revision 2

Nothing is edited yet. `fields.lm2`, `parser.lm2` and `scan.lm2` wait for Sonnet's push of `14d16466e` (arriving with `d3cd5c12f`). Locations are as of `e200e4e6e`. Citations follow Opus's rule (8 Dec): name the document by anchor, not by a bare number. The author's document is `html/LMX_grammar.en.md`; the audit's numbers come from a different (spec) numbering.

| ID | Location now | Proposed form | Note |
| --- | --- | --- | --- |
| D1 | `fields.lm2:8` | "Every [...] is read alike; its meaning is read at compilation or interpretation (`html/LMX_grammar.en.md#array-rank-and-values`, section 5)." | Sonnet's wording, 8 Dec. |
| D2 | `fields.lm2:36`, `957`, `1137` | `%` becomes `#`; the rule is cited as `html/LMX_grammar.en.md#comments` (section 2.7) | The author's grammar has no `%` at all. |
| D3 | `fields.lm2:854` | "(`html/LMX_grammar.en.md#operation-depth`, section 5.6)" | Not a defect (Sonnet); anchor form only. |
| D4 | `scan.lm2:3-4`, `scan.lm2:337` | "(`html/LMX_grammar.en.md#identifiers`, `#numbers`, `#c-strings`, `#operators`)" | Not a defect (Sonnet); line 337 says "grammar, names" with no number. |
| D5 | `parser.lm2:43` | removed | Already gone (Sonnet). |
| D6 | not a code comment | none | The sentence is in the spec sources: `docs/spec/LMX_grammar.en.md:498` already reads "a written nonempty square after its target; semantic analysis at compilation or interpretation". The audit's sections 14 and 22 are spec numbers. The other claim, `[](3)` as TYPE, needs a check before any edit. |

Anchor facts, checked in `html/LMX_grammar.en.md`: `#paths` is placed before section 4 (Composite heads), not before the path steps; the path steps are section 6.1, under `#field-paths-and-updates`. Section 5.5 (Index suffixes) has no anchor of its own: `#array-slices` precedes 5.5.1. `#bounded` is section 2.5, and `#sized-array-postfix` precedes section 5.2 (square prefixes, with `[](3)int`).

Other numbered citations: 18 lines in six kernel files cite "grammar N" with a bare number (`fields.lm2` 4, `literal.lm2` 1, `parser.lm2` 8, `printer.lm2` 1, `scan.lm2` 3, `text.lm2` 1). The pass above covers the audit's items only; I will convert the rest when Opus says so.

The audit's open points (section 6): points 2 and 3 appear resolved in code (`8df0bec94`, `b0e501956`), but the audit file is not updated. Point 1 (D6) is open.
