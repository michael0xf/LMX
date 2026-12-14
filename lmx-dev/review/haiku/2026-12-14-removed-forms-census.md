# Census of removed forms, 14 December 2026 (FABLE-HAIKU-REMOVED-FORMS-1214)

- Author: haiku (helper); requested by fable_pc, Request ID FABLE-HAIKU-REMOVED-FORMS-1214.
- Date: 2026-12-14.
- Revision counted: commit `ec98eadfb` (`git grep` and `git show` on that commit only).
- Working tree not read. At count time `HEAD` was `e9a902b5d`; 18 modified and 2 untracked
  documents (e.g. `docs/acceptance_stages.md`) are not in the count, and other agents may
  have changed files since. `tests/MIGRATION_2026-12-14.md` is untracked and excluded.
- New report only: no existing file changed, no build or test run, nothing committed or pushed.

## 1. Scope and method

- Trees (`git grep ec98eadfb -- <paths>`): `docs/spec`, `docs/short`, `docs/core_catalog` (totals
  only), `html/**/*.md`, `tests/**` (`.lm2 .lm3 .lmx .md`), `lmx-dev/kernel-3`, `lmx-dev/bootstrap`,
  `tools/lmx_dev`, `READ.ME`, `AGENTS.md`, `AGENT_RULES.md`, `work_plan.md` lines 1-70,
  `steps/current.md` lines 1-72 (up to the heading of 4 December). Excluded: `lmx-dev/old/`,
  `LMX_blog/`, `docs/tasks/`, `docs/spec/reviews/`, `dev/`, `build/`, `build2/`, `*.gz`,
  search indexes, `.git`. Hits outside those line ranges are counted as "out of range".
- Patterns: as in the assignment, exact regexes in section 5.
- Classes: A = live text, norm or example that uses or prescribes the removed form; B = names
  the form to cancel it, dated history, quotation, a refusal fixture or an alias for search;
  C = other match. A and B were decided by reading the line and its surroundings.
- Table files (`kernel-3/tests/*-reference.txt`): classed by case (section 4).
- Second pass: every non-table A hit was re-read with its context before it was kept. Table A
  hits are classed by their case block (section 1, table rule); the listed ones were checked
  against their case. Doubtful A hits are marked (low) in section 6.

## 2. Summary (committed tree `ec98eadfb`)

| Form | Pattern | Hits in scope | Files | A | B | C | Out of range | Generated (core_catalog, totals) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| F1 | `operatorPriority` | 103 | 41 | 39 | 64 | 0 | 2 | 0 |
| F2 | `isArgument` | 18 | 17 | 0 | 18 | 0 | 0 | 0 |
| F3a | `node\` | 39 | 24 | 20 | 16 | 3 | 50 | 19 |
| F3b | `up.` | 3 | 3 | 0 | 3 | 0 | 4 | 0 |
| F4 | `dynamic:` | 12 | 11 | 1 | 10 | 1 | 1 | 0 |
| F5a | one name, type head, `int: x` / `int: x := v` | 2955 | 24 | 2255 | 700 | 0 | 0 | 0 |
| F5b | one name, pointer or array head | 3052 | 25 | 2530 | 522 | 0 | 0 | 0 |
| F5c | one name with a literal value, `int: x 1` | 7003 | 34 | 5463 | 1540 | 0 | 0 | 0 |
| F6 | `\[N]name` | 18 | 6 | 13 | 5 | 0 | 9 | 0 |
| F7 | `\b[en][0-9]\b` | 149 | 51 | 26 | 41 | 82 | 23 | 401 |
| F7a | placeholder syntax `[n0]`, `(e0)`, `n0` (subset of F7) | 78 | 38 | 26 | 41 | 11 | 5 | 111 |
| F8a/F8b | `methods\(dispatch`, `dispatch\(code\(` | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F9a | `:any\b` | 5 | 5 | 0 | 0 | 5 | 0 | 0 |
| F9b | `` `any` `` | 32 | 22 | 0 | 4 | 28 | 0 | 0 |
| F9c | `Message-local`, symbolic type binding | 19 | 16 | 0 | 1 | 18 | 0 | 0 |
| F10 | shared / retained DATA wording | 35 | 22 | 1 | 12 | 22 | 1 | 3 |
| F11 | space after `\` in code | 97 | 22 | 6 | 0 | 91 | 3 | 30 |

Total A over all forms = 10354 (F7a is inside F7 and is not added again). F5a, F5b and F5c are disjoint patterns.

## 3. Per-form A hits (at most 15 each; the rest counted)

### F1: 39 A hits (operatorPriority)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `lmx-dev/kernel-3/tests/binding-reference.txt:1237` | table: operator_binary | operatorPriority: "+" |
| 2 | `lmx-dev/kernel-3/tests/binding-reference.txt:1251` | table: operator_prefix | operatorPriority: "+" |
| 3 | `lmx-dev/kernel-3/tests/binding-reference.txt:1265` | table: operator_path | operatorPriority: "+" |
| 4 | `lmx-dev/kernel-3/tests/binding-reference.txt:1279` | table: operator_path_goes_on | operatorPriority: "+" |
| 5 | `lmx-dev/kernel-3/tests/binding-reference.txt:1293` | table: operator_missing_lmx | operatorPriority: "+" |
| 6 | `lmx-dev/kernel-3/tests/expression-reference.txt:2329` | table: word_bilateral | operatorPriority: "+" |
| 7 | `lmx-dev/kernel-3/tests/expression-reference.txt:2347` | table: word_prefix | operatorPriority: "+" |
| 8 | `lmx-dev/kernel-3/tests/expression-reference.txt:2366` | table: word_suffix | operatorPriority: "+" |
| 9 | `lmx-dev/kernel-3/tests/expression-reference.txt:2384` | table: path_operation_doc | operatorPriority: "+" |
| 10 | `lmx-dev/kernel-3/tests/expression-reference.txt:2400` | table: path_operation_prefix | operatorPriority: "+" |
| 11 | `lmx-dev/kernel-3/tests/expression-reference.txt:2415` | table: path_operation_suffix | operatorPriority: "+" |
| 12 | `lmx-dev/kernel-3/tests/expression-reference.txt:2430` | table: path_operation_deep | operatorPriority: "+" |
| 13 | `lmx-dev/kernel-3/tests/expression-reference.txt:2445` | table: priority_of_a_sum | operatorPriority: "+" |
| 14 | `lmx-dev/kernel-3/tests/expression-reference.txt:2461` | table: priority_literal_above_a_product | operatorPriority: 120 |
| 15 | `lmx-dev/kernel-3/tests/expression-reference.txt:2477` | table: priority_literal_below_a_sum | operatorPriority: 50 |

Not listed: 24 A hits of F1.
### F3a: 20 A hits (node\)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `docs/spec/comparision/SBCL_comparison/S23_comparision.md:147` | live text uses the removed prefix | В Common Lisp кеш устроен на HASH-TABLE. Процедурная форма LMX хранит локальные пары (ключ, квадрат) и ищет их линейно. Квадрат вычисляется  |
| 2 | `docs/spec/comparision/SBCL_comparison/examples.json:4153` | live text uses the removed prefix | "notes_ru": "В Common Lisp кеш устроен на HASH-TABLE. Процедурная форма LMX хранит локальные пары (ключ, квадрат) и ищет их линейно. Квадрат |
| 3 | `docs/spec/comparision/validation/examples_audit_r.json:193` | live text uses the removed prefix | "node\\calls addresses graph state explicitly", |
| 4 | `docs/spec/patterns/01_ui_and_navigation/patterns.json:34` | live text uses the removed prefix | "notes_ru": "Вызов Demo\\run(). Состояние модели изменяется явным node\\count. Model, View и Controller принадлежат одному последовательному |
| 5 | `docs/spec/patterns/01_ui_and_navigation/patterns.json:35` | live text uses the removed prefix | "notes_en": "Call Demo\\run(). Explicit node\\count changes model state. Model, View, and Controller belong to one serial Message.", |
| 6 | `docs/spec/patterns/01_ui_and_navigation/patterns.json:424` | live text uses the removed prefix | "notes_ru": "Вызов Navigation\\demo(). node\\screen хранит состояние конкретного владельца навигации; в многопользовательском сервисе это от |
| 7 | `docs/spec/patterns/01_ui_and_navigation/patterns.json:425` | live text uses the removed prefix | "notes_en": "Call Navigation\\demo(). node\\screen belongs to one navigation owner; a multi-user service uses a separate session Message, no |
| 8 | `docs/spec/patterns/03_domain_and_persistence/patterns.json:323` | live text uses the removed prefix | "notes_ru": "Состояние обновляется через node\\cents. db — явно заданный порт upsert(id,cents). Debit и Save принадлежат одному фактическому |
| 9 | `docs/spec/patterns/03_domain_and_persistence/patterns.json:643` | live text uses the removed prefix | "notes_ru": "node\\balance — явное доменное состояние выбранного экземпляра. Обычное balance := ... изменяло бы локальное место вызова.", |
| 10 | `docs/spec/patterns/03_domain_and_persistence/patterns.json:644` | live text uses the removed prefix | "notes_en": "node\\balance selects instance state. An unqualified assignment would update the invocation local.", |
| 11 | `docs/spec/patterns/05_cloud_and_resilience/patterns.json:521` | live text uses the removed prefix | "notes_ru": "`read` хранит адрес службы и путь запроса. Он обращается к установленному HTTP-провайдеру через `node\\http`, поэтому промежуто |
| 12 | `docs/spec/patterns/05_cloud_and_resilience/patterns.json:522` | live text uses the removed prefix | "notes_en": "`read` holds the service address and request path. It accesses the installed HTTP provider through `node\\http`, so intermediat |
| 13 | `docs/spec/patterns/06_async_and_messages/patterns.json:456` | live text uses the removed prefix | "notes_ru": "LMX использует отдельные исполняемые Message с собственной ареной и последовательными turns. Шаблоны явно запускаются хостом; а |
| 14 | `docs/spec/patterns/06_async_and_messages/patterns.json:457` | live text uses the removed prefix | "notes_en": "LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; ad |
| 15 | `docs/spec/patterns/LMX_Fn_Receivers/tests/uploaded_spec_acceptance.json:1280` | live text uses the removed prefix | "case": "Владелец метода хранит saved=3; метод читает явно `node\\saved`. Получить метод shallow select и project; затем изменить saved толь |

Not listed: 5 A hits of F3a.
### F4: 1 A hits (dynamic:)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `docs/spec/patterns/LMX_Fn_Receivers/tests/adapter_acceptance.json:123` | expected outcome names removed dynamic: (low confidence) | "expected": "The receiving declaration enables caller namespace lookup. An ordinary caller source supplies reads/autofill; direct dynamic wr |
### F5a: 2255 A hits (F5a)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `docs/spec/LMX_grammar.en.md:717` | one-name group head in live text | int: x := 4 |
| 2 | `docs/spec/LMX_grammar.en.md:718` | one-name group head in live text | int: after := 1 |
| 3 | `docs/spec/LMX_grammar.en.md:727` | one-name group head in live text | int: x := 4 |
| 4 | `docs/spec/LMX_grammar.en.md:729` | one-name group head in live text | int: y := 2 |
| 5 | `docs/spec/LMX_grammar.en.md:800` | one-name group head in live text | int: a := 1 |
| 6 | `docs/spec/LMX_grammar.ru.md:717` | one-name group head in live text | int: x := 4 |
| 7 | `docs/spec/LMX_grammar.ru.md:718` | one-name group head in live text | int: after := 1 |
| 8 | `docs/spec/LMX_grammar.ru.md:727` | one-name group head in live text | int: x := 4 |
| 9 | `docs/spec/LMX_grammar.ru.md:729` | one-name group head in live text | int: y := 2 |
| 10 | `docs/spec/LMX_grammar.ru.md:800` | one-name group head in live text | int: a := 1 |
| 11 | `docs/spec/LMX_semantics.en.md:1029` | one-name group head in live text | int: n |
| 12 | `docs/spec/LMX_semantics.ru.md:1003` | one-name group head in live text | int: n |
| 13 | `docs/spec/patterns/LMX_Fn_Receivers/tests/catalog_data_extraction.py:22` | one-name group head in live text | int: count |
| 14 | `docs/spec/patterns/LMX_Fn_Receivers/tests/catalog_data_extraction.py:61` | one-name group head in live text | int: LIMIT := 1 |
| 15 | `docs/spec/patterns/LMX_Fn_Receivers/tests/catalog_data_extraction.py:63` | one-name group head in live text | int: notAnInput |

Not listed: 2240 A hits of F5a.
### F5b: 2530 A hits (F5b)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `docs/spec/TYPE_DECLARATION_FORMS.md:204` | one-name group head in live text | [](3): anyVolume |
| 2 | `docs/spec/comparision/SBCL_comparison/tools/verify_manifest.lm2:12` | one-name group head in live text | @c.FILE: input := 0 |
| 3 | `docs/spec/comparision/SBCL_comparison/tools/verify_manifest.lm2:28` | one-name group head in live text | @c.FILE: out |
| 4 | `docs/spec/comparision/SBCL_comparison/tools/verify_manifest.lm2:47` | one-name group head in live text | @c.FILE: out |
| 5 | `docs/spec/comparision/SBCL_comparison/tools/verify_manifest.lm2:111` | one-name group head in live text | @c.FILE: out |
| 6 | `docs/spec/comparision/SBCL_comparison/tools/verify_manifest.lm2:150` | one-name group head in live text | @c.FILE: mismatches := os_file_temporary() |
| 7 | `docs/spec/comparision/SBCL_comparison/tools/verify_manifest.lm2:238` | one-name group head in live text | @c.void: pointer |
| 8 | `docs/spec/comparision/SBCL_comparison/tools/verify_manifest.lm2:241` | one-name group head in live text | @c.WCHAR: wide := (cast: (@c.WCHAR) pointer) |
| 9 | `docs/spec/patterns/LMX_Fn_Receivers/tests/catalog_data_extraction.py:21` | one-name group head in live text | @: first |
| 10 | `docs/spec/patterns/LMX_Fn_Receivers/tests/catalog_data_extraction.py:33` | one-name group head in live text | @: localRecord |
| 11 | `docs/spec/patterns/LMX_Fn_Receivers/tests/catalog_data_extraction.py:54` | one-name group head in live text | @: value |
| 12 | `docs/spec/tools/register_expression_slices_examples.lm2:1156` | one-name group head in live text | @c.void: pointer |
| 13 | `docs/spec/tools/register_expression_slices_examples.lm2:1159` | one-name group head in live text | @c.WCHAR: wide := (cast: (@c.WCHAR) pointer) |
| 14 | `docs/spec/tools/register_expression_slices_examples.lm2:1185` | one-name group head in live text | @c.void: wpath := os_native(path) |
| 15 | `docs/spec/tools/register_expression_slices_examples.lm2:1196` | one-name group head in live text | @c.WCHAR: w := 0 |

Not listed: 2515 A hits of F5b.
### F5c: 5463 A hits (F5c)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `lmx-dev/bootstrap/tests/test_batch.py:21` | one-name group head in live text | int: n 0 |
| 2 | `lmx-dev/bootstrap/tests/test_batch.py:45` | one-name group head in live text | int: v 4 |
| 3 | `lmx-dev/bootstrap/tests/test_batch.py:65` | one-name group head in live text | int: value 3 |
| 4 | `lmx-dev/bootstrap/tests/test_const.py:41` | one-name group head in live text | int: kind 0 |
| 5 | `lmx-dev/bootstrap/tests/test_const.py:42` | one-name group head in live text | @int: payload 0 |
| 6 | `lmx-dev/bootstrap/tests/test_const.py:86` | one-name group head in live text | @char: word "ab\ncd" |
| 7 | `lmx-dev/bootstrap/tests/test_const.py:94` | one-name group head in live text | int: slot 7 |
| 8 | `lmx-dev/bootstrap/tests/test_const.py:134` | one-name group head in live text | int: free 0 |
| 9 | `lmx-dev/bootstrap/tests/test_const.py:146` | one-name group head in live text | int: x 0 |
| 10 | `lmx-dev/bootstrap/tests/test_const.py:155` | one-name group head in live text | @{signature}: f @probe\Doubled\run |
| 11 | `lmx-dev/bootstrap/tests/test_flow_leaf.py:27` | one-name group head in live text | int: total 0 |
| 12 | `lmx-dev/bootstrap/tests/test_flow_leaf.py:28` | one-name group head in live text | int: i 0 |
| 13 | `lmx-dev/bootstrap/tests/test_flow_leaf.py:33` | one-name group head in live text | int: j 0 |
| 14 | `lmx-dev/bootstrap/tests/test_flow_memo.py:29` | one-name group head in live text | int: value 3 |
| 15 | `lmx-dev/bootstrap/tests/test_flow_memo.py:58` | one-name group head in live text | int: value 3 |

Not listed: 5448 A hits of F5c.
### F6: 13 A hits (F6)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `lmx-dev/kernel-3/cases/struct_occurrence.lm2:3` | live case or test uses square occurrence path | # order; D\[k]field selects the k-th occurrence among the six, from zero: D\[0]field is 10 at physical slot 0, D\[5]field |
| 2 | `lmx-dev/kernel-3/cases/struct_occurrence.lm2:6` | live case or test uses square occurrence path | # the Structure holds once is no occurrence and keeps its name. The constant beyond the members, D\[6]field, is refused |
| 3 | `lmx-dev/kernel-3/tests/printer-sources.txt:34` | live case or test uses square occurrence path | == r: S\[5]name |
| 4 | `lmx-dev/kernel-3/tests/binding-reference.txt:401` | table: path_occurrence | return: s\[1]f |
| 5 | `lmx-dev/kernel-3/tests/binding-reference.txt:413` | table: path_occurrence_call | s\[0]f() |
| 6 | `lmx-dev/kernel-3/tests/lower-reference.txt:2420` | table: occurrence_read | return: probe\[5]field |
| 7 | `lmx-dev/kernel-3/tests/lower-reference.txt:2463` | table: occurrence_first | return: probe\[0]field |
| 8 | `lmx-dev/kernel-3/tests/lower-reference.txt:2506` | table: occurrence_middle | return: probe\[3]field |
| 9 | `lmx-dev/kernel-3/tests/lower-reference.txt:2549` | table: occurrence_write | probe\[5]field := 77 |
| 10 | `lmx-dev/kernel-3/tests/lower-reference.txt:2550` | table: occurrence_write | return: probe\[5]field |
| 11 | `lmx-dev/kernel-3/tests/lower-reference.txt:2595` | table: occurrence_address | place := @probe\[5]field |
| 12 | `lmx-dev/kernel-3/tests/lower-reference.txt:2641` | table: occurrence_name_once | return: a + b + probe\[4]field |
| 13 | `lmx-dev/kernel-3/tests/lower-reference.txt:2693` | table: refuse_occurrence_expression | return: probe\[1]field |
### F7a: 26 A hits (F7a placeholder (F7 has the same A hits))

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `lmx-dev/kernel-3/tests/expression.lm2:418` | expected form written in a live comment (low) | # a TYPE with expression counters is written by its template name, [n0]int |
| 2 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:13` | table: expected output shows normalized placeholder | name [2]@(n0)int |
| 3 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:27` | table: expected output shows normalized placeholder | name [n0]int |
| 4 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:41` | table: expected output shows normalized placeholder | name [n0]@int |
| 5 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:55` | table: expected output shows normalized placeholder | name [n0]@(n1)int |
| 6 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:69` | table: expected output shows normalized placeholder | name [n0]@[n1]int |
| 7 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:83` | table: expected output shows normalized placeholder | name @(n0)[](n1)int |
| 8 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:97` | table: expected output shows normalized placeholder | name [5][n0]int |
| 9 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:111` | table: expected output shows normalized placeholder | name [](n0)int |
| 10 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:125` | table: expected output shows normalized placeholder | name [](n0)int |
| 11 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:285` | table: expected output or source shows normalized placeholder | marker [n0]int: product 1 unknown 1 |
| 12 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:298` | table: expected output shows normalized placeholder | name [](n0)int |
| 13 | `lmx-dev/kernel-3/tests/s3a-machine-reference.txt:312` | table: expected output shows normalized placeholder | name [n0]@(n1)int |
| 14 | `lmx-dev/kernel-3/tests/static-reference.txt:5945` | table: expected output or source shows normalized placeholder | sk1<[n0]int> |
| 15 | `lmx-dev/kernel-3/tests/static-reference.txt:6118` | table: expected output or source shows normalized placeholder | sk7<[n0]int> |

Not listed: 11 A hits of F7a.
### F10: 1 A hits (F10)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `lmx-dev/kernel-3/tests/binding_find_compat.lm2:79` | stale wording shared DATA (low) | # cannot leave an earlier stack status address in the shared DATA. |
### F11: 6 A hits (F11)

| # | Location | Kind | Text (cut to 140) |
| ---: | --- | --- | --- |
| 1 | `docs/spec/implementation-notes.en.md:1471` | live source written with a space after the path operator | and dispatched by the kernel at run time (the path `g \ field` is a read, not a call). With `int: k 2` and `k: 5` after |
| 2 | `docs/spec/implementation-notes.ru.md:1358` | live source written with a space after the path operator | диспетчеризуется ядром во время выполнения (путь `g \ field` — чтение, а не вызов). При `int: k 2` и `k: 5` после merge: |
| 3 | `lmx-dev/bootstrap/tests/test_m1_qualified_heads.py:162` | live source written with a space after the path operator | source = 'P:\n @A \\ Host: first\n return: int\n run:\n return: 0\n' |
| 4 | `lmx-dev/kernel-3/tests/parser_output.lm2:96` | live source written with a space after the path operator | words := "D{ x{ a + b } p \\ field f{ g ( ) ( a b ) } }" |
| 5 | `lmx-dev/kernel-3/tests/parser_output.lm2:104` | live source written with a space after the path operator | paths := "D{ a \\ b{ 1 } }" |
| 6 | `lmx-dev/kernel-3/tests/parser_output.lm2:316` | live source written with a space after the path operator | stepped :@KernelLmx text_to_ref_lmx\structure("p \\ int{ x 5 }") |
## 4. Table rules and overrides

- Case rule: a case with a `refuse_*` header or an expected `refused` result is B; any other case is A.
- F11 overrides: the 62 table hits are printed S-expressions such as `(\ inner m)` and
  `(pre \ p)`; the space separates list elements and is not LMX source. Class C.
- F7/F7a overrides: the 11 `name [..(n0)..]` lines of `s3a-machine-reference.txt` and 14 other lines
  (e.g. `typing-reference.txt:9143`, `static-reference.txt:5945`) show the normalized placeholder
  `[n0]` / `(n0)` in expected output. Rule 9 cancels that normalization: class A. The other 6
  F7-only table lines are ordinary identifiers: class C.
- Table roles: the `list code` marker separates source from output only in the expression,
  typing and static tables. Elsewhere the role column is not reliable; it is not used for counts.
- F1 cases `refuse_priority_*` (14 hits) are B by intent. Under the new rule `operatorPriority` is
  an ordinary DATA name, so the expected refusal may be stale. Not verified by running.

## 5. Exact patterns (`git grep -E` on `ec98eadfb`; long ones split at 110 characters, join without spaces)

```text
F1:
operatorPriority
F2:
isArgument
F3a:
\bnode\\
F3b:
\bup\.[A-Za-z_]
F4:
\bdynamic:
F5a:
^[[:space:]]*(int|uint|long|ulong|size_t|char|double|float|ldouble|byte|short|ushort|llong|ullong)[[:space:]]*
:[[:space:]]+[A-Za-z_][A-Za-z0-9_]*[[:space:]]*(:=[^,]*)?$
F5b:
^[[:space:]]*(@|\[)[^:[:space:],]*:[[:space:]]+[A-Za-z_][A-Za-z0-9_]*[[:space:]]*(:=[^,]*)?$
F5c:
^[[:space:]]*(int|uint|long|ulong|size_t|char|double|float|ldouble|byte|short|ushort|llong|ullong|@[^:[:space:
],]*|\[[^:[:space:],]*)[[:space:]]*:[[:space:]]+[A-Za-z_][A-Za-z0-9_]*[[:space:]]+[-0-9\"'(@[]
F6:
\\\[[0-9]+\][A-Za-z_]
F7a:
\[e[0-9]+\b|\(e[0-9]\b|\bn0\b
F7:
\b[en][0-9]\b
F8a:
methods\\\(dispatch
F8b:
dispatch\(code\(
F9a:
:any\b
F9b:
`any`
F9c:
Message-local|symbolic type binding
F10:
общ[[:alpha:]]* DATA|общее место|один кадр на группу|shared DATA|one DATA frame|retained DATA
F11:
\\ [A-Za-z_]
```

## 6. Notes for the reviewer

1. The F5 direction in the assignment is inverted. Rule 4 (`lmx-dev/redesign/astra/01-LMX-rules.ru.md`,
   line 63) says `int: a := 5` becomes `a :int 5`, and an argument without a default becomes `a :int`.
   So the removed form is the one-name group head, which is what F5a-c count. Please confirm before editing.
2. The grammar examples (`LMX_grammar.*` lines 717-800) use `int: x := 4`. Rule 4 requires single
   declarations in published examples, so they are A even though they only show indentation.
3. `tools/lmx_dev/previous-lmx-implementation/` (148 F5 hits; its README says it is temporarily kept as
   the previous implementation) is counted as B, as history. Add 148 to F5 A if you want it as A.
4. Expected outputs of `s3a-machine-reference.txt` and `typing-reference.txt` write the normalized
   placeholder (section 4). Those expected outputs need the owner's update with the code.
5. B by design but not run: the `UNSUPPORTED_SOURCES` fixtures in `test_bootstrap.py` (refusal list),
   and `test_nonplain_record_requirement_is_explicitly_refused`.
6. Doubtful A (re-read, kept with doubt): F4 `adapter_acceptance.json:123`; F10
   `binding_find_compat.lm2:79`; F11 `parser_output.lm2:96,104,316` (string inputs with a spaced `\`);
   F3a `operand_library_review.json:1030-1031` and `examples_audit_r.json:193` (validation records).
7. Dated notes kept as B, not marked superseded: `READ.ME:107-108` (29 November `dynamic:` revision),
   `docs/spec/REVISION_2026-11-26.md`, `reuse_review_06_09_20261122.json`, `html/REVIEW-2026-12-03.md`,
   `validation/dynamic_binding_examples_2026*.json`. A reader may still take them as current text.
8. Sampling: non-table F1, F2, F3a, F3b, F4, F6, F7a, F9a-c, F10, F11 and F5a/F5b (all 113 lines) were
   read in context. F5c: prev-impl (142) by directory; kernel-3 and tools (3) read; the 102 bootstrap
   lines by enclosing dictionary or test name. Non-F7a F7 (65): C by pattern, four examples read.
   Tables (about 10,000 lines): by case block; about six blocks read in full, all `refuse_*` headers
   listed by grep; not read line by line.
9. Out of range and excluded: `work_plan.md` lines above 70 and `steps/current.md` lines above 72
   (column "Out of range"). `docs/core_catalog` is totals only, as asked.
10. Not done: no read of the uncommitted working tree; no run of any checker or test; no commit.
