# Stage 2 acceptance: bullets against evidence

Draft for Opus's review, 8 Dec 2026. Basis: `origin/main` at `c80d51469`. The quotes are copied from `work_plan.md` by a script, not retyped.

**Rule applied.** A bullet is *done* only when a run that checks it has passed on the current tree. *Partly done*: some code or checks exist, but a required part has no passing run on the current set. *Open*: no code or no run.

**Runs.** The run IDs are the `verification-…` rows of `lmx-dev/kernel-draft/VERIFICATION.md`. The rows give the target (`linux`, `lp64`) but not the host. I did not find these run folders in the Windows `build2/kernel-draft/` tree (the listing was empty), so the host of these runs is unconfirmed here.

**Result: no bullet is done.** Eleven are partly done, one is open (P5). The regenerated parser reference (755 cases, Sonnet's run in progress) has not been run yet, so every "partly done" waits on it.

| ID | Bullet (short) | Status | What remains (one line) |
| --- | --- | --- | --- |
| P1 | Parser knows no programming language; only `[`; meaning of squares, paths and indexes by semantics; types by the builder pass | partly done | Language-specific rules in `fields.lm2`, `parser.lm2`, `scan.lm2` (GENERALITY-AUDIT) not re-checked against the current parser |
| P2 | Bare name: every byte outside the parser's forbidden set | partly done | The `@` records of `c80d51469` have not been run |
| P3 | Spaces that do not change the logic are allowed and give one graph | partly done | Set run of the regenerated reference (755 cases) |
| P4 | Every case where a missing space changes the parse is in the catalogue | partly done | No run checks completeness; NS-14 and chained squares wait for the author |
| P5 | Parser works in its own L3 Thread; `sys\fromLmx` exchanges messages with it | open | No code; the Thread is a design note only |
| S1 | Each parser case's expectation is derived from the grammar | partly done | Run of the regenerated set; explain 801 manifest records against 755 cases |
| S2 | Graph keeps every Frame and group; print in standard form; `{type value}` records; names to the table; builder checks grammar only | partly done | No run checks that the builder resolves no names |
| S3 | Bare name (same rule as P2) | partly done | As P2 |
| S4 | Parser fully separate from the language; spaces allowed; catalogue; work goes on (as P3 and P4) | partly done | As P3 and P4 |
| S5 | Name tables are not searched linearly; a large source is not quadratic | partly done | One timing at one size; no scaling check in the suite |
| S6 | `sys\toLmx` and `sys\fromLmx` agree: printed graph reads back equal | partly done | Printer check predates the 39 new records; re-run pending |
| S7 | `if/else/return` at one level stay neighbours; `end` is ordinary data; multi-level dedent needs no extra markers | partly done, with a conflict | The former P0 reference refused unmarked dedents; a decision is needed |

---

## Top section, points 1 to 5

## P1 — point 1 (parser does not know the language)

> Парсер — разборщик языка описания данных; о языке программирования он не знает. Парсеру нужно только имя `[`; смысл квадратных скобок, путей и индексов определяет семантика компиляции и интерпретации, а типы объявлений данных — проход построителя `sys\fromLmx`. Все правила, которые есть в парсере только для языка программирования, убираются ([опись](design/stage-2-parser/GENERALITY-AUDIT.md)).

**Status:** partly done

**Evidence:**
- `9e82efdcd` (with `ce68e6434`, `8df0bec94`, `79c55da4b`, `e84f7aaf4`): the row states that bracket resolution is absent from the builder and that the parser knows no TYPE; run `verification-20261208-184919-569f5ca30d1d`, PASS 20/20 (target linux, lp64).
- `79c55da4b`: the kernel parser knows no TYPE; value or tree is a pass of `sys\fromLmx`.
- `ff60f99d0`: squares and heads are read by the general parser with no sub-parser; a colon without a head is an atom; a number is never a head; run `verification-20261208-112047-cbca928a6def`, PASS 18/18 (the set then had 385 records, 9 waiting for rewrite).
- `1f1ba30cb`: bracket resolution in the builder was cancelled by the author the same day; run `verification-20261208-171339-8b08e578168b` records the state before the cancellation, so it is not evidence for the current state.

**Remains:** `design/stage-2-parser/GENERALITY-AUDIT.md` still lists language-specific rules in `fields.lm2`, `parser.lm2` and `scan.lm2` (sections A to G). I have not checked which of them remain after `8df0bec94` and `b0e501956`. Its comment items D1 to D6 are checked in the note at the end.

## P2 — point 2 (bare name)

> Голое имя — всё, что не входит в набор запрещённых символов самого парсера (структурные символы и знаки грамматики данных); переносимую форму имён внутри дерева компилируемых методов проверяет семантика компиляции.

**Status:** partly done

**Evidence:**
- `8df0bec94`: a bare word is every byte outside the data grammar's own set; `b0e501956`: signs and words by one list each.
- Run `verification-20261208-184919-569f5ca30d1d` (`9e82efdcd`): the printer case includes the bare name `ёж$` (`lmx-dev/kernel-draft/tests/printer.lm2`, line 51).

**Remains:** The `@` records added by `c80d51469` (`spacing5_at_1` to `spacing5_at_7`) have not been run. The compile-side check of portable names belongs to semantics (stage 3), not to this stage, and is not checked here.

## P3 — point 3 (spaces allowed, one graph)

> Везде, где пробел не нарушает логику разбора, он разрешён и граф не меняет. Это проверяет набор хитрых тестов: семейства записей, которые отличаются только пробелами и дают один граф.

**Status:** partly done

**Evidence:**
- Families: `09c285fdb` (paths as atom streams, spacing family); `e84f7aaf4` (the 29 spacing families join the set); `c80d51469` (39 records: `spacing5_at`, `spacing5_sq`, `spacing5_path`, `spacing5_cond`, `spacing5_sign`, the same expected tree for each pair that differs only by spaces).
- `e84f7aaf4` is named in the row of `9e82efdcd` (PASS 20/20), but it is not in the history of `2decd75ea`, the last parser_set run with a stated record count (526).

**Remains:** The 39 records of `c80d51469` are not in any run. The pairs are checked only when the set run passes on the regenerated reference (755 cases; Sonnet reports the run in progress).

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
- Last full parser_set PASS: 526 records, `2decd75ea`, run `verification-20261208-153401-492267ee37ef` (479 s).
- Sonnet reports a regenerated reference of 755 cases, with 238, 241 and the 39 new records; his parser_set run is in progress (his message, 8 Dec).

**Remains:** Run the regenerated set; explain 801 manifest records against 755 cases; review the 416 records that do not use the word 'derived' for their grammar source (not done here).

## S2 — the graph keeps what is written

> Граф хранит всё написанное по смыслу: каждый Frame и группу. Способы записи — отступы, ограды, пустые строки, разделители, короткая, блочная и скобочная формы — своей записи не оставляют: `sys\toLmx` печатает стандартное оформление ([автор, 7 декабря](LMX_blog/2026-12-07-forms-in-the-clean-graph.md); грамматика 7.2.1). Конечные объявления примитивов лежат записями `{type value}`, остальное — Structure. Имена уходят в таблицу. Построитель проверяет только грамматику и имён не разрешает.

**Status:** partly done

**Evidence:**
- `ecd52b297` (step 3: levels, fences, blank lines, comments, reading in parts): the `parser_stream` case, 88 sources byte by byte against former P0 trees; PASS 17/17, `verification-20261208-053948-f5b60651a61b`.
- `e3c634874` (step 4: reading of fields; parser_set of the 392 step-4 records): PASS 18/18, `verification-20261208-091751-38b094840fc1`.
- `0fcc88cb3` (the record rule: the translator's admission; lists `[...]` are records): PASS 17/17, `verification-20261208-061913-46fcb95783ce`.
- `9e82efdcd` (printer case): PASS 20/20, `verification-20261208-184919-569f5ca30d1d`. The printer test checks the TYPE records (`printer.lm2`, lines 3 to 4).
- `d1eb577bb` (names in the table; strings stay data of the graph): PASS 18/18, `verification-20261208-162351-1434b6cff14c`.

**Remains:** No run checks that the builder resolves no names. The printer check on the regenerated set is pending.

## S3 — bare name

> Голое имя — всё, что не входит в набор запрещённых символов самого парсера (структурные символы и знаки грамматики данных); списка допустимых символов у парсера нет, переносимую форму имён внутри дерева компилируемых методов проверяет семантика компиляции. Сделать сейчас, до самосборки ([автор, 8 декабря](LMX_blog/2026-12-08-square-meaning-at-compile.md)).

**Status:** partly done

**Evidence:**
- Same rule as P2; the evidence is the same.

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
- `d1eb577bb`: one bucket index over the rows of spellings, slot names and declarations; 80,000 lines of different names parse in 0.78 s, against more than 120 s for 40,000 before the change (row text). PASS 18/18, `verification-20261208-162351-1434b6cff14c`. The row does not state the host.

**Remains:** One timing at one size. No check in the suite would fail on quadratic growth. A large source in one arena is not timed as its own check.

## S6 — `sys\toLmx` and `sys\fromLmx` agree

> `sys\toLmx` и `sys\fromLmx` согласованы: напечатанный и снова прочитанный граф равен исходному.

**Status:** partly done

**Evidence:**
- `tests/printer.lm2` (header, lines 3 to 4): every source of the parser sets and of `printer-sources.txt` must read back into an equal graph; the check fails when fewer than 300 cases are equal (lines 111 to 112).
- Run `9e82efdcd`: PASS 20/20, `verification-20261208-184919-569f5ca30d1d`. An earlier run on `27ef2996e` (`verification-20261208-181354-4b1d73462144`) gave 19/20: the printer failed on undefined bytes of `2.5L` on Linux; the row of `9e82efdcd` lists the padding fix.

**Remains:** The run predates the 39 records of `c80d51469` and the regeneration; the printer check must be re-run on the regenerated set.

## S7 — neighbours, `end` as data, multi-level dedent

> `if/else/return` одного уровня остаются соседями; аналогичное нейтральное поведение действует для произвольных имён. `end` может быть обычными данными; его явное использование как инструкции проверяет семантика соответствующего контекста. Многоуровневый dedent принимается без дополнительных маркеров.

**Status:** partly done, with a conflict

**Evidence:**
- Cases that expect acceptance without markers: `group_two_level_drop_refused.lmx` (exit 0; its name says 'refused', which does not match the expectation, so the name is stale), `value_return_two_level_drop.lmx` (exit 0), `blank_16_level_jump_without_blank.lmx` (exit 0), `blank_06c` and `blank_06e` (exit 0).
- Last full set run PASS: 526 records, `2decd75ea` (before the regeneration to 755).
- `AGENTS.md` (project instructions): 'explicit closing markers are optional everywhere'.
- Conflict: `lmx-dev/kernel-draft/kernel/conversion_table.lm2` got `---` before `row:` (`9e0cae4c0`), and before `admits:` and `build:` (`fcd156cb6`), because the former P0 reference refused the unmarked dedents. Sonnet's checks, 8 Dec: 'прежний P0 всё ещё отказывает' after `9e0cae4c0`, and 'прежний P0 принимает' after `fcd156cb6`. The bullet says no extra markers; the reference check needs them.
- Not checked here: a record for `end` used as data.

**Remains:** Decision on the conflict (Opus, with the author): whether the former P0 one-step check still governs the reference port. Rename `group_two_level_drop_refused.lmx` if its exit 0 stays. Run the regenerated set.

---

## Audit items D1 to D6 (`design/stage-2-parser/GENERALITY-AUDIT.md`, section H), checked 8 Dec

Checked by text against the current files and against `html/LMX_grammar.en.md`, the author's grammar. Nothing was edited.

- **D1** `fields.lm2:8`: present; the sentence is superseded (meaning is decided by semantics, 8 Dec).
- **D2** `fields.lm2:36, 957, 1137`: present; holds. The author's grammar has no `%` at all.
- **D3** `fields.lm2:854`, "grammar 5.6": does not hold as a defect. The author's grammar has `### 5.6 The depth modifier`, which is the `.(E)` rule. The audit cited `provenance/grammar.json`, which uses § numbering.
- **D4** `scan.lm2:3-4`, "grammar 1.2-1.4 and 3.2": does not hold as a defect. The author's grammar has 1.2 Names, 1.3 Numbers, 1.4 Text and character values, 3.2 Operator tokens. The "foreign_head" text of `scan.lm2:91` is gone.
- **D5** `parser.lm2:43`, "each square resolved (Builder)": text not found in the current file; probably already removed. To confirm.
- **D6** cites grammar sections 14 and 22, which the author's grammar does not have (it stops at section 8). To re-check against `html/LMX_grammar.en.md` before any edit.

The audit's open points (section 6): points 2 and 3 appear resolved in code (`8df0bec94`, `b0e501956`), but the audit file is not updated. Point 1 (D6) is open.
