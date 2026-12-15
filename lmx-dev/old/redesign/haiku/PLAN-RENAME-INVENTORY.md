# Инвентаризация переименования `next_core_tasks_v3.md` (задача B)

Запрос: FABLE-HAIKU-REDESIGN-20261206-01, задача B (только чтение). Исполнитель: Haiku.

**База.** Коммит `a60019a56` (до коммита задачи A). Все подсчёты — `git grep` и `git show` по этому коммиту, рабочая копия не использовалась.

**Совпадение с заданием.** Файлов с именем `next_core_tasks_v3.md`: **405**; строк: **1460**; вхождений: 1536. Ссылок с якорем `next_core_tasks_v3.md#…`: 734; различных якорей: 81. По типам (файлы): .md 294, .lm2 27, .txt 23, .py 18, .lm3 15, .list 15, .json 6, .lm1 3, .tsv 2, READ.ME 1, .ps1 1 — сумма 405. Все числа задания подтверждены.

**После моего коммита `64670791c`** в `main` появился новый файл `lmx-dev/redesign/haiku/PLAN-V3-INVENTORY.md`, он называет план в двух строках. Для замены имени его тоже нужно учесть (или исключить как документ инвентаризации).

**Чего не нашлось.** Ни одного URL (`http`/`https`) с этим именем во всех отслеживаемых файлах: `git grep` по a60019a56 даёт 0 строк. Ни одного более длинного имени вида `старое_next_core_tasks_v3.md`.

## Сводка для замены имени (что трогать)

1. **Блокирует работу MCP.** `tools/lmx_dev/catalogue.json:35` (ключ `documents`) и девять правил с `source` вида `next_core_tasks_v3.md#…` (строки 98–104, 106, 110). `tools/lmx_dev/spec.py:79–81` читает все документы из каталога по имени; `spec.py:95–97` падает с `Missing source anchor`, если якорь правила не найден. Без обновления каталога индекс не строится.
2. **Проверка ссылок.** `steps/handoff/coder-20261129/coder-tools-20261129/linkcheck_all.py:17` включает план и `steps/current.md` в список `EXTRA`. В `steps/current.md` 77 строк ссылок на план: после переименования они станут отсутствующими файлами.
3. **Хэши манифестов.** `docs/spec/patterns/MANIFEST.sha256:1768` и `docs/spec/ARCHIVE_MANIFEST.json:10309` (файл `doc_links_20261122.json`), `docs/spec/ARCHIVE_MANIFEST.json:11249` и `docs/spec/reviews/2026-12-02-drafts/VERIFICATION.json:183–184` (файл `markdown_links.json`). Меняется содержимое — хэши расходятся. Проверяют их архивные скрипты `dev/from_build2/astra-tensor-20261127/signoff_check.py:16`, `manifest_check.py:15`.
4. **Семь файлов данных из задания** (B3 ниже): они содержат имя плана и должны обновляться вместе с заменой, иначе расходятся с живыми документами.
5. **Цитаты автора.** Упоминания внутри «…» (15 в 6 файлах, B1) — текст автора, его нельзя менять при замене имени.
6. **Не менять.** `next_core_tasks_v3_checklist.md` — другой файл (136 строк в 71 файле, 137 вхождений). Простая замена стебля `next_core_tasks_v3` затронет его.
7. **Голый стебель.** Три места без расширения: `dev/pointer_forms/helper/p2911/SQUARE-A.md:108`, `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:26` и `:173` («next_core_tasks_v3 :529-530»).

## B1. Упоминания внутри «…» (в `.md` и `READ.ME`)

Найдено: **15** упоминаний в **6** файлах. «Признак автора» — в 160 символах перед открывающей «» есть слово «автор», «поручени» или «дословно». Это эвристика; какие из этих цитат — слова автора, решает автор плана. Цитата дана дословно (переводы строк отмечены «⏎»).

| файл | строка упоминания | строка открытия « | признак автора рядом | цитата (дословно) |
| --- | ---: | ---: | :---: | --- |
| `LMX_blog/q/coder-self-answers-20261204.md` | 4 | 3 | да | продолжай по плану ⏎ next_core_tasks_v3.md до самого конца (настрой себе цель если есть такая опция). Не останавливайся и не жди моих решений, ⏎ принимай решения сам и все решения записывай в LMX\LMX_blog\q\ (в current ложить вопросы которые совсем не знаешь как ⏎ решить потому что в правилах противоречие и среди этих правил нет явно старых случайно оставшихся). |
| `from_coder.md` | 220 | 220 | да | продолжай по плану next_core_tasks_v3.md до самого конца (настрой себе цель если есть такая опция). Не останавливайся и не жди моих решений, принимай решения сам и все решения записывай в LMX\LMX_blog\q\ (в current ложить вопросы которые совсем не знаешь как решить потому что в правилах противоречие и среди этих правил нет явно старых случайно оставшихся).Дизайн кладется в диекторию design, проекты в project то есть останавливайся только в качестве ожидания чего-то, к примеру сборки или работы helper |
| `steps/current.md` | 4138 | 4138 | да | изучи план работ C:\Nyasha_Planet\LMX\next_core_tasks_v3.md  и попроуй продолжить выполнение этого плана |
| `steps/current.md` | 4686 | 4685 | да | после того как закончишь -- ⏎ закоммить, пушни, и делай по плану next_core_tasks_v3.md до конца. Вопросов мне пока не задавай, то есть можешь ⏎ записывать в LMX\LMX_blog\q\current\ , сам отвечать с пометкой "ответил fable" и переноси закрытые вопросы уровнем ⏎ выше |
| `steps/current.md` | 5097 | 5097 | нет | теперь совсем мало осталось предложений по докам и доплнению плана next_core_tasks_v3.md, изучи и ⏎ напиши вопросы |
| `steps/current.md` | 5123 | 5122 | да | please dont ⏎ stop, continue next_core_tasks_v3.md |
| `steps/handoff/docs-pass-agent-reports-20261111.md` | 856 | 856 | нет | Трансляторы этих правил ещё не исполняют ([план](../next_core_tasks_v3.md#m11)) |
| `steps/handoff/docs-pass-by-name-reports-20261111.md` | 166 | 166 | нет | трансляторы этого правила ещё не исполняют ([план](../next_core_tasks_v3.md#m11): подшаг 5г для чистого графа, шаг 8 для рабочего frontend) |
| `steps/handoff/docs-pass-by-name-reports-20261111.md` | 612 | 612 | нет | трансляторы нового правила ещё не исполняют ([план](../next_core_tasks_v3.md#m11)) |
| `steps/handoff/docs-pass-by-name-reports-20261111.md` | 634 | 634 | нет | трансляторы нового правила ещё не исполняют ([план](../next_core_tasks_v3.md#m11)) |
| `steps/handoff/docs-pass-by-name-reports-20261111.md` | 1731 | 1731 | нет | (подшаг 5а [плана](next_core_tasks_v3.md#m11)) |
| `steps/handoff/docs-pass-by-name-reports-20261111.md` | 1775 | 1775 | нет | реализация — шаги 5 и 8 [раздела M11 плана](next_core_tasks_v3.md#m11); чистый граф исполняет видимость со среза 355 (подшаг 5а), рабочий frontend — шаг 8 |
| `steps/handoff/docs-pass-editor-reports-20261111.md` | 106 | 106 | нет | Этим решением заменены два прежних правила. … Трансляторы и их фикстуры пока читают прежний порядок ([план](../next_core_tasks_v3.md#m11), шаги 4 и 8). … Рабочий frontend новых форм ещё не читает, а одноаргументный `call` читает по-прежнему ([план](../next_core_tasks_v3.md#m10)). |
| `steps/handoff/docs-pass-editor-reports-20261111.md` | 106 | 106 | нет | Этим решением заменены два прежних правила. … Трансляторы и их фикстуры пока читают прежний порядок ([план](../next_core_tasks_v3.md#m11), шаги 4 и 8). … Рабочий frontend новых форм ещё не читает, а одноаргументный `call` читает по-прежнему ([план](../next_core_tasks_v3.md#m10)). |
| `steps/handoff/docs-pass-editor-reports-20261111.md` | 174 | 174 | нет | [N4-U](next_core_tasks_v3.md#code-data-occurrences) возвращает этот путь как индекс **вхождения** имени на коренном уровне Structure в роли `data` |

## B2. Упоминания внутри URL (http или https)

Найдено: **0**. Ни один URL во всех отслеживаемых файлах не содержит `next_core_tasks_v3.md`, поэтому закреплённого коммитом или веткой URL нет. Все ссылки внутри репозитория — **относительные** (`](../next_core_tasks_v3.md#…)`, `](../../next_core_tasks_v3.md)`): они не URL, но при переименовании ломаются так же.

Относительные ссылки и прочие формы (вхождения по `git grep -o`, база a60019a56):

| форма | вхождений |
| --- | ---: |
| `next_core_tasks_v3.md` (без пути; включая текст без ссылки) | 1029 |
| `../../next_core_tasks_v3.md` (префикс пути) | 194 |
| `../next_core_tasks_v3.md` (префикс пути) | 190 |
| `../../../next_core_tasks_v3.md` (префикс пути) | 116 |
| `READ.ME/to_fable.md/next_core_tasks_v3.md` (префикс пути) | 1 |
| `\Nyasha_Planet\LMX\next_core_tasks_v3.md` (префикс пути) | 1 |
| `next_core_tasks_v3.md.` (с точкой конца предложения) | 5 |
| все вхождения | 1536 |

## B3. Файлы данных: читатели и сравнение ссылок

Читатель — файл кода (`.py`, `.ps1`, `.sh`, `.lm2`, `.lm3`, `.js`), который называет файл данных по полному пути или по имени. Если кода нет, отмечено. «Сравнивает цели ссылок с живыми документами» — читатель берёт записи ссылок из файла и проверяет их против живых файлов или якорей.

| файл данных | строк с именем плана | что в этих строках | читатели кода (путь:строка) | сравнивает цели ссылок с живыми документами? | что сломает замена без правки файла |
| --- | ---: | --- | --- | --- | --- |
| `tests/validation/lmx_revision_20261201/markdown.json` | 104 | записи ссылок `href` и `target` на план (например, строки 256–258) | **нет**: по полному пути и по имени в коде не найдено. Упоминают путь только данные: `tests/validation/lmx_revision_20261201.json:166`, `docs/spec/reviews/2026-12-02-drafts/tests_alignment_audit.json:8515, 35433, 64640` | нет читателя | ничего не падает. Записи ссылок станут расходиться с живым планом; обновить файл вместе с заменой |
| `tests/parser/current/expectations.json` | 24 | поле `authority` (текст «Norm-derived record of next_core_tasks_v3.md#…»), не цель ссылки; строка 3424 и далее | **42 файла** по полному пути: `tools/run_parser.py:37`, `tests/l2/current/check_migration.py:87`, `docs/com.mtk.map/validation/p0_host_oracle.py:115–116` (ключ `path`); в `steps/handoff/coder-20261129/coder-tools-20261129/` — 12 файлов (например `a2_checks.sh`, `g1_accept.sh`, `fu_fix_entries.py`); в `dev/from_build2` — 13, в `dev/pointer_forms` — 9, в `dev/test_migration` — 3, в `dev/script_ports` — 2 | **нет**: ни один читатель не читает ключ `authority`; его только пишут (`dev/pointer_forms/codex/p2911/make_quotes_fixtures.py:263`, `steps/handoff/coder-20261129/coder-tools-20261129/a2_controls.py:247`, `a3_controls.py:155–165`) | проверки не падают; текст поля устареет. Править необязательно, если поле не сверяется |
| `dev/pointer_forms/sonnet/controls/EXPECTED.tsv` | 7 | столбец 6 `rule`: «plan 29.9 (next_core_tasks_v3.md:1516-1518); …» | `dev/pointer_forms/helper/p2911/controls-posix/declaration_posix.py:51` (по полному пути; столбцы `program` и `expected printed line after the run`); `dev/pointer_forms/sonnet/controls/run_controls.py:98` (те же столбцы). Пишет `make_controls.py:663`; текст строки задан в `make_controls.py:187–188` | **нет**: столбец `rule` не читается | ничего не падает; при пересоздании `make_controls.py` текст изменится. Не путать с `dev/pointer_forms/sonnet/controls/translator/EXPECTED.tsv` (другой файл: пишет `make_pairs.py:57`, читает `run_pairs.py:30`) |
| `docs/spec/patterns/validation/doc_links_20261122.json` | 10 | записи ссылок `target` и `resolved_path` (строки 5206–5285) | **только запись**: `docs/spec/patterns/tools/audit_doc_links.py:402` (путь по умолчанию), `:492` (запись). Код этот файл не читает. `--check-new` (`:391`) проверяет ссылки архива, не этот файл | нет | код не падает, но **sha256 файла записан** в `docs/spec/patterns/MANIFEST.sha256:1768` (`10f6a820…`) и `docs/spec/ARCHIVE_MANIFEST.json:10309` (221052 байта). Замена меняет байты: оба манифеста нужно пересчитать. Проверяют манифесты только архивные скрипты `dev/from_build2/astra-tensor-20261127/signoff_check.py:16`, `manifest_check.py:15` |
| `docs/spec/reviews/2026-12-02-drafts/markdown_links.json` | 14 | записи ссылок `href` и `target` (строки 88–89) | **нет** по полному пути и по имени в коде. Упоминают путь данные: `docs/spec/reviews/2026-12-02-drafts/VERIFICATION.json:182–184` (включая `sha256`), `docs/spec/ARCHIVE_MANIFEST.json:11249`. Не путать с `tests/validation/array_link_revision_20261202/markdown_links.json` (другой файл) | нет читателя | хэш в `VERIFICATION.json` изменится; обновить файл и записи хэшей |
| `dev/names_p1_2/fable/norm_findings_verified.json` | 16 | поле `file`: `"next_core_tasks_v3.md"` (строки 2603, 2614) — источник находки | **нет** по полному пути и по имени в коде. Упоминают путь документы и таблица: `dev/pointer_forms/helper/INVENTORY-A.md:538, 721`, `dev/pointer_forms/helper/INVENTORY-A.tsv`, `design/structural-call/REVIEW-DESIGN-STRUCTURAL-CALL.md:270` | нет читателя | ничего не падает; поле `file` устареет |
| `dev/pointer_forms/helper/INVENTORY-A.tsv` | 126 | текст цитат и примечаний в строках таблицы (размер 3,5 МБ), не поля ссылок | **нет** по полному пути и по имени в коде | нет читателя | ничего не падает; текст устареет |

## B4. Скрипты, которые открывают план по пути во время работы

Входят только файлы, которые читают или меняют план по пути (не в комментарии и не в текст, который они генерируют). Столбец «сравнивает» — проверяют ли ссылки против живых документов.

| путь:строка | что делает с планом | сравнивает ссылки с живыми документами? | что сломает замена |
| --- | --- | --- | --- |
| `tools/lmx_dev/spec.py:76–97` (метод `SpecIndex.refresh`) и `tools/lmx_dev/catalogue.json:35` | план берётся из ключа `documents` каталога (строка 79), его байты читаются (81), для каждого правила `rule["source"]` ищется якорь (95–97) | **да** (якоря правил и текст с `sectionHash`: `tools/lmx_dev/native/verify.py:109–123`) | индекс не строится: ошибка при чтении или `Missing source anchor`. Обновить каталог |
| `steps/handoff/coder-20261129/coder-tools-20261129/linkcheck_all.py:17, 34, 38` | план в списке `EXTRA` (строка 17) читается (`path.read_text`, строка 38), проверяется, существуют ли цели относительных ссылок и якоря `<a id>` | **да** | ссылки на план из `steps/current.md` (77 строк) станут отсутствующими файлами |
| `steps/handoff/coder-20261129/coder-tools-20261129/straight_quotes.py:17, 25–31` | разовый скрипт: читает `next_core_tasks_v3.md` (строка 27), заменяет пары (`assert count == 1`, строка 29), пишет обратно (строка 31) | нет | не предназначен для повторного запуска: `assert` остановит его, если замена уже сделана |
| `dev/from_build2/astra-tensor-20261127/roadmap.py:4, 44` | читает план (`plan = …; get(plan)`, строка 4), пишет его (`put(plan, s)`, строка 44) | нет | архивный скрипт; при повторном запуске пишет в старый путь |
| `dev/from_build2/astra-tensor-20261127/final_plan.py:2–5, 6–7` | функция `change` читает и пишет файл по пути (строки 3 и 5), вызовы с именем плана (строки 6–7), `assert count == 1` | нет | архивный скрипт |
| `dev/from_build2/astra-tensor-20261127/align.py:10` | читает план (`get(p)`, строка 10) и меняет в нём якоря | нет | архивный скрипт |
| `dev/from_build2/astra-tensor-20261127/jit_review.py:12` | читает план (`get(p).replace`, строка 12) | нет | архивный скрипт |
| `dev/from_build2/astra-tensor-20261127/review_resolution.py:9` | читает план (`get(p).replace`, строка 9) | нет | архивный скрипт |

**Упоминания, которые план не открывают** (проверено по строкам): `dev/from_build2/astra-tensor-20261127/companion.py:12–59` (текст документа), `dated_handoff.py:9–11` (текст), `route.py:8–10` (текст в `to_fable2_fast_build.md`), `service.py:16–18` (записи в каталог; сам план не открывает), `dev/from_build2/astra-tensor-20261127/stage_own.py:6` (перечень путей, использование не проверено полностью), `steps/handoff/coder-20261129/coder-tools-20261129/a1_witness.py:20` и `compact_memory.py:25` (текст), `dev/pointer_forms/codex/p2911/make_quotes_fixtures.py:5, 37` (комментарий и текст поля), `dev/pointer_forms/sonnet/controls/make_controls.py:187–188` (комментарий и текст), `dev/pointer_forms/helper/p2911/battery-str08/item6/acceptance_probes.py:5` (описание), `tools/l2_harness.ps1:6770` (комментарий).

## B5. Упоминания, где имя — часть более длинного токена

- **Имя внутри более длинного токена** (префикс не является путём к той же папке): **2 места**. `optimization_proposal_from_fable.md:5` содержит `READ.ME/to_fable.md/next_core_tasks_v3.md` — склейка двух имён, после замены проверить вручную; `steps/current.md:4138` содержит `C:\Nyasha_Planet\LMX\next_core_tasks_v3.md` внутри цитаты автора (B1). Имени `старое_next_core_tasks_v3.md` в репозитории нет.
- **Путь с префиксом** — относительные ссылки: `…/next_core_tasks_v3.md` (см. B2). Имя заменяется, префикс пути остаётся: строки `](../next_core_tasks_v3.md)` и `](../../next_core_tasks_v3.md)`.
- **Другой файл, содержащий стебель:** `next_core_tasks_v3_checklist.md`, 136 строк, файлов: 71. Стебель совпадает, имя — нет. Замена не должна его трогать.
- **Голый стебель** (без `.md` и без `_checklist`): три места, все прозовые ссылки на раздел плана («next_core_tasks_v3 :529–530»):
  - `dev/pointer_forms/helper/p2911/SQUARE-A.md:108` — «…next_core_tasks_v3 :529-530; «удаление повторного сканиров…»
  - `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:26` — «…n counterpart in P0; the removal the norm orders (next_core_tasks_v3 :528-530) is recorded as present, i.e.…»
  - `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:173` — «…next_core_tasks_v3 :529-530; «удаление повторного сканиров…»

## Что это значит для замены

Замена имени должна сделать: (1) переименовать файл; (2) заменить имя во всех файлах B1–B5, кроме строк из B1 (цитаты автора) и кроме `next_core_tasks_v3_checklist.md`; (3) обновить 7 файлов данных из B3; (4) пересчитать хэши в `MANIFEST.sha256`, `ARCHIVE_MANIFEST.json` и `VERIFICATION.json`; (5) обновить `tools/lmx_dev/catalogue.json` и проверить `spec.py`; (6) обновить `EXTRA` в `linkcheck_all.py` (или поручить архивному скрипту не трогать); (7) обновить голые стебли (три места). Для проверки после замены — `tools/lmx_dev` тесты и `linkcheck_all.py`.
