# План переноса: что из `build2/` и из `dev/` в git

Request ID: OPUS-HAIKU-BUILD2-DEV-20261204-03
Статус: **только план**. Ничего не перенесено, не удалено, не закоммичено. Исполняет Opus.
Снимок дерева: `git status` в 04:34, классификация 04:44–04:50 (HEAD `0dc84d4a3`, 04:39).

Полный построчный список: `MOVE-PLAN.tsv` (673 строки; колонки: раздел, источник, назначение, класс, файлы, байты, причина).

Классы: **a** — авторское, держать и отслеживать на месте или перенести по правилу; **b** — выход, копия или прогон, в `build2/`; **c** — неясно, решение за автором; **copy** — копия или прогон целой папкой, без переноса; **done** — уже в git; **dup** — дубликат отслеживаемого файла.

## Итоги

| Раздел | a (авторское) | b (выход, в build2) | c (решить) | Примечание |
| --- | ---: | ---: | ---: | --- |
| `dev/test_migration` (341 файл) | 172 / 586 658 Б | 164 / 1 027 573 Б | 5 / 292 718 Б | b: 62 дубликата, 63 варианта `bisect`, 21 `bak-*`, 14 `batches`, 3 json, 1 снимок |
| `dev/structural_call/opus` (26) | 3 / 46 624 Б | 23 / 6 881 448 Б | 0 | `s1-kernel.patch` ×3; b — прогонные копии |
| мелкие пункты (6) | 2 / 1 810 Б | 1 / 6 326 Б | 0 | 2 — `done`, 1 — `dup` (phys_int.lm3 в корне) |
| `buold_temp/` (2 171, корень, игнорируется) | 42 / 9 364 263 Б | 2 129 / 36 325 040 Б | 0 | 1 924 файла совпадают с отслеживаемыми |
| папки агентов в `build2/` (85) | 6 331 / 246 332 258 Б | 2 062 352 / 160 521 191 373 Б | 51 480 / 948 468 683 Б | по папкам, см. пункт 4 |
| неясные в `build2/` (2 папки + 5 файлов) | 6 / 18 823 Б | 0 | 3 / 21 018 152 Б | `test_migration` и `p12-baseline` |
| копии и прогоны (34 папки) | — | 1 050 355 кандидатов | — | только вердикт, без переноса (пункт 5) |

Объём b в папках агентов большой (160 ГБ), потому что в них попали целые прогонные деревья (`opus-lw` — 1 557 801 файл, в основном выходы селфтестов).

## Правила, которыми сделан список

1. **Сначала идентичность.** Если файл побайтно совпадает с отслеживаемым в HEAD, он класс **b** (дубликат, нового труда нет). Так сделано во всех разделах, поэтому 1 924 файла `buold_temp` и 62 файла `test_migration` не переносятся.
2. **Затем сегменты пути и расширения.** Сегмент `stage-*`, `tree*`, `graph-part*`, `graph-rows`, `head-*`, `runs`, `selftests-run`, `*-machine`, `logs`, `g1/g2`, `boot-*`, `receipts`, `wt`, `before/after`, `clean-*`, `*-part<N>` — класс b. Расширения `.log .out .err .guard .stdout .stderr .o .exe .lm1 .h .class .pyc .sha256 .lock .bin .png .db .stackdump` — класс b. Расширения `.lm2 .lm3 .lmx .py .sh .ps1 .bat .md .patch .diff .expected .gdb .rule48 .control` — класс a (без сегмента b). Остальные (`.tsv .txt .json .js .c` и без расширения) — класс c.
3. **Назначение класса a.** Папки `dev/<тема>/<агент>/<папка>/`. Тема — по имени папки (список правил в скрипте), агент — по суффиксу или префиксу (см. пункт 4).

## Пункт 1. `dev/test_migration` (341)

| Что | Файлов | Решение | Куда |
| --- | ---: | --- | --- |
| авторское: `.py` (77), `.lm2`/`.lm3` миграции (85), `.rule48`/`.control` (8), заметки `.md` (2) | 172 | **держать и отслеживать на месте** | `dev/test_migration/...` (без переноса) |
| bisect-варианты `name_k<N>.lm2/lm3` (пишет `rework/att/bisect.py`) | 63 | перенос | `build2/test_migration-runs/<путь>` |
| резервные копии `bak-*` | 21 | перенос | то же |
| выход `batches/` (пишет `make_*.py`); **в git уже 415 файлов `batches/`, 17 неотслеживаемых** | 14 | перенос; **решить, как быть с 415 отслеживаемыми** | то же |
| идентичны отслеживаемым | 62 | не переносить, можно удалить | — |
| json, снимок git HEAD | 4 | перенос | то же |
| `c` (неясно): `workflow` (`wf_batch02.js`), `wf_batch02.txt`, `files.tsv`, `*.txt`, `*.tsv` | 5 | **решить** | — |

Заметка: `batches/` и `drafts/` в git уже есть (`helper/batches` 271, `haiku/batches` 144). Перенос 17 неотслеживаемых при сохранении 415 отслеживаемых даст противоречивую картину.

## Пункт 2. `dev/structural_call/opus` (26)

- `s1-kernel/…/s1-kernel.patch` ×3 — **держать на месте, отслеживать**. Копии `dry` и `dry-k04` побайтно равны (`cmp`), `dry-k01` отличается. Вопрос: какую отслеживать (предложение: `dry` = `dry-k04`).
- Всё остальное — **перенос в `build2/structural_call-opus-run/`**: копии `lmx_graph_run.lm2`, `l2_graph_build.lm2`, `l2_graph_tool.lm2` в `dry*`/`tree*`, `inputs.sha256`, `s1-set/graph-full-1..4.tsv`.
- Отслеживаемый соседний образец: `dev/structural_call/opus/s2-set/receipts/machine-declarations-s1k04-s2k01.diff` (добавлен `69107eeb5`, `30c158555`, `[opus]`, 2026-11-29). То есть квитанции в git уже принято хранить.

## Пункт 3. Мелкие пункты

| Файл | Решение | Основание | Кто добавил похожее |
| --- | --- | --- | --- |
| `dev/physical_write/opus/receipt/machine-declarations-s2k04-pwk01.diff`, `…pwk02.diff` | **держать на месте, отслеживать** | квитанция, соседний `…s2-set/receipts/…` отслеживается | `69107eeb5`, `30c158555` (`[opus]`, 2026-11-29) |
| `dev/dynamic_object/haiku/work/satisfies_map.tsv` | **перенос** в `build2/dynamic_object-runs/haiku/work/` | вывод `grep` (`file:line` для `lm_compiler_check_implements`), не дизайн | папка `dev/dynamic_object` опустела после `bf5571675` (дизайны ушли в `design/`) |
| `dev/docs_short/helper/SEARCH-20261130-02.md` | **уже в git** (`0dc84d4a3`) | — | `18d0c7a05` (`[haiku]`), `41d791182` (`[helper]`) |
| `dev/acceptance/a4-wide/*` (11 скриптов) | **уже в git** (`0dc84d4a3`) | — | — |
| `phys_int.lm3` (корень) | **удалить корневую копию** (не переносить) | **побайтно равен** отслеживаемому `dev/test_migration/haiku/part6/d55/phys_int.lm3` | `caafe8ef2` (`[sonnet]`, 2026-11-29) |

Тема для `phys_int.lm3`, если автор предпочтёт держать отдельно: `pointer_forms` (`@int: p 99`, `Types(@int: p)`, отказ 4). Но дубликат уже отслеживается, поэтому перенос создал бы копию.

## Пункт 4. Папки агентов в `build2/` (85 папок, 6 331 авторский файл)

Полная таблица по папкам — в `plan-agent-folders.tsv` (колонки: авторское, b, c, всего, флаги). Для каждой папки в `MOVE-PLAN.tsv` три строки: класс a (перенос по правилу), b (остаётся), c (решить).

Флаги по запросу Opus:
- **Файлов класса a больше 5 МБ: нет** (`plan-agent-big-files.tsv`).
- **Единственный файл класса c больше 5 МБ:** `build2/astra-explicit-refs-20261203-04/other-hits.tsv` (8 890 566 Б) — решить.
- **Папка, где класс a больше 2 000 файлов:** `sol-scope-audit-6mQIUJ7R` — 2 388 авторских файлов, 116.6 МБ. Переносить ли целиком или оставить как run-данные — решает Opus.
- Папки с общим числом файлов больше 2 000: 13 (в основном из-за класса b).

**Агент — спорный выбор (40 папок).** Правило «sol = codex» по префиксу даёт `codex` для `sol-…-haiku` и `sol-…-sonnet`, но это работа Haiku и Sonnet. Предложение: **брать суффикс** (`haiku`/`sonnet`), когда он есть; префикс — только если суффикса нет. Список конфликтов — колонка `topic_and_agent_conflict` в `plan-agent-folders.tsv`: 22 `sonnet`, 18 `haiku`.

**Тема — по имени папки**, поэтому она приблизительна: `structural_call` 35 папок, `misc` 23, `p0_grammar` 4, `expressions` 15 (сумма с учётом пересечений), `pointer_forms` 1, `s5_build` 2. Тема `expressions` в `dev/` ещё не существует (предложено создать).

**Большие папки класса a по числу файлов** (в каждой — только авторские, остальное не трогаю):
`sol-scope-audit-6mQIUJ7R` (2 388), `astra-tensor-20261127` (1 950, на пределе), `sol-grammar-base-taj2874w` (509), `sonnet-callable-20261129` (151), `coder-grammar-20261127` (173), `sol-address-array-type-20261127` (170).

Прочее:
- `opus-lw` (1.56 млн файлов, почти всё b) — класс b целиком, остаётся.
- `sonnet-double-20261129`, `test_migration` (в build2) — класс b целиком.
- `opus-s2`, `opus-s1`, `opus-s3` — почти всё b, классы a по 0–20 файлов.

## Пункт 5. Копии и прогоны (34 папки) — есть ли потерянная работа

Проверка: выборка до 200 текстовых файлов на папку (`lm2 lm3 lmx py md sh ps1 tsv txt json bat`), для каждого файла — путь в репозитории (по сегменту верхнего уровня), сравнение с HEAD. Если отличается от HEAD, ищу содержимое во **всей истории git** (все блобы `git cat-file --batch-all-objects`). Для каждой папки — `copy-verdicts.tsv`, примеры — `copy-verdict-examples.tsv`.

Итог:
- Файлы, **совпадающие с HEAD**: от 0% до ~78% выборки по папкам. У ряда папок совпадений нет вовсе (`scope-replay-*`, `opus-2912-replay-*`, `opus-followup-20261202`, `application-script-sandbox`, `sol-ternary-builder-sonnet`).
- Файлы, **отличающиеся от HEAD, но найденные в истории** (старые или новые версии, которые коммитились): **не потеряны**. Примеры: `sonnet-ports-20261129/…/extras_tiny_regex_c.lm3`, `helper-ports-20261129/…/operator_depth__001_nested_values.lm3`, `codex_fix250…/wt/…/text.lm2`.
- Файлы, **не найденные нигде в git** (варианты, созданные прогонами и трансформациями): **оценка ~38 700 файлов** по всем 34 папкам (по выборке, ±5%). Основной вклад: `helper-ports-20261129` (~27 400), `sonnet-ports-20261129` (~8 000), `haiku-pf-dry` (~600), `opus-pf-dry` (~380), `haiku-pf-novalue-dry` (~390), `opus-followup-20261203` (~950), `haiku-ports-20261129` (~750). Примеры: `opus-pf-dry/selfbuild/src/l2src/lmx_thread.lm2` (+126/−126), `haiku-pf-dry/selfbuild/src/l2src/lmx_array_owned.lm2` (+15/−15), `opus-2912-replay-*/dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2`.
- Варианты `scope-replay-*/overlay/src/l2src/*.lm2` — **не найдены в git**. Но их путь в репозитории (`l2src/…`) в HEAD не существует: настоящий путь — `dev/pointer_forms/*/s5/src/l2src/…`. То есть часть «не найдено» — следствие моего сопоставления путей, а не потеря.

Вывод для решения: **удаление этих копий может потерять ~38 700 вариантов, которых нет в git**. Они игнорируются git (`/build2/`), поэтому оставлять их в `build2/` никакой вред git не наносит. Предлагаю не удалять, пока автор не решит. Таблица `copy-verdicts.tsv`: колонки `folder files_in_folder text_candidates sample_n same_as_HEAD differs_but_in_worktree lost_candidates_in_sample estimated_lost_candidates unmapped untracked_repo_same`. В колонке `files_in_folder` — число кандидатов (по расширениям), не все файлы.

## Пункт 6. `buold_temp/` (корень, игнорируется `.gitignore` строка `/buold_temp/`)

| Подпапка | a (авторское) | b (в `build2/buold_temp-runs/`) |
| --- | ---: | ---: |
| `l2_harness` (1 463) | 0 | 1 463 (1 462 — дубликаты `src/` из git) |
| `codex_operand_records_151` (282) | 0 | 282 (183 дубликата) |
| `codex_operand_places_152` (281) | 0 | 281 (182 дубликата) |
| `codex_places152_*` (`build_02/03`, `method_diagnosis_10`, `method_values_09`, и отдельные файлы `.ps1/.c/.lm2`) | ~30 | остальное |
| `codex_*_test_*.c`, `codex_*.lm2`, `codex_*.ps1` (отдельные файлы) | ~12 | остальное |
| прочие | 0 | все |

Авторские 42 файла — **в `dev/<тема>/codex/<подпапка>/`** (`.lm2 .lm3 .ps1 .c`), тема по имени (`places152` → `pointer_forms` (предположение); `operand` → `expressions`; `source` и `retained` → `shallow_copy`; `dispatch`, `effect`, `copy` → по имени). Агент `codex`: папки названы `codex_*`, и это совпадает с префиксом.

## Пункт 7. Игнорируемые выходы внутри `dev/`: кто пишет и куда писать

| Папка | Файлов | Писатель (`файл:строка`) | Что меняет, чтобы писать в `build2/` |
| --- | ---: | --- | --- |
| `dev/l1src_sandbox/build` (stdout, stderr, c, json, exe) | 336 | `tools/build_parser_dev.py:16` (по умолчанию `ROOT / 'dev/l1src_sandbox/build'`); `:37` пишет `<метка>.stdout`, `:38` — `<метка>.stderr` | `:16` → `ROOT / 'build2' / 'l1src_sandbox'` |
| `dev/vm_jvm/out` (13 `.class`) | 13 | `dev/vm_jvm/README.md:29–32` (`javac -d dev/vm_jvm/out …`, ручные команды, скрипта нет) | `-d build2/vm_jvm/out` и путь в `-cp` (README строки 29–32) |
| `dev/mixa_sandbox/build` | 15 841 | `dev/mixa_sandbox/tools/build_mixa.ps1:231` (`$OutDir = Join-Path $migRoot "build\$stamp"`, `$migRoot` = `dev/mixa_sandbox`, строка 47); `:431` (`build\$RunOnly`) | `Join-Path $repoRoot "build2\mixa_sandbox\$stamp"`. **Читатели тоже меняются**: `dev/mixa_sandbox/tools/run_manager_smoke.ps1:32` (`$buildRoot`), `build_mixa.ps1:474` |
| `dev/l3_interp/build` | 2 772 | `tools/run_l3_selftest.py:157` (`output = L3 / 'build' / stem`), `L3 = ROOT / 'dev' / 'l3_interp'` (строка 23); `build.json` пишется на `:92`, `:133` | `ROOT / 'build2' / 'l3_interp' / stem` |
| `dev/l2src_sandbox/build` | 8 002 | **Не найден** в отслеживаемых скриптах (поиск по `l2src_sandbox[/\\]build` и `'build'`). Читатель: `tools/build_mixa.ps1:95,97`. Создатель пробного fixture: `tools/build_mixa_guard_probe.ps1:18`. `tools/build_l2src.ps1:94` и `tools/build_l2src.py:47` пишут в корневой `build/`, не сюда. Игнорируется строкой `.gitignore:4` (`/dev/l2src_sandbox/build*`) | нужно знать, какой вызов создал папку (вероятно, ручной `-OutDir`) |

## Сомнения и решения, которые нужны Opus

1. **Агент для 40 папок** с конфликтом префикса и суффикса: суффикс или префикс (предложение — суффикс).
2. **Копии и прогоны (пункт 5):** ~38 700 вариантов нет в git. Держать в `build2/` (предложение) или архивировать. Удалять не предлагаю.
3. **`batches/`:** 415 файлов уже в git, 17 нет. Перенести 17 и оставить 415 — противоречие. Либо оставить все в git, либо решить единообразно.
4. **`phys_int.lm3` (корень):** удалить корневую копию (дубликат), а не переносить.
5. **Квитанции:** держать в git (соседний образец отслеживается).
6. **`satisfies_map.tsv`:** перенос в `build2/` (это grep-вывод).
7. **`s1-kernel.patch`:** три копии, `dry` = `dry-k04`, `dry-k01` другой. Какую отслеживать.
8. **`sol-scope-audit-6mQIUJ7R`:** 2 388 авторских файлов сверх 2 000 — целиком или оставить run-данные.
9. **Неясные c-файлы:** 51 480 в папках агентов (948 МБ), 5 в `test_migration`, 3 в корне `build2/` (21 МБ, в том числе `astra-explicit-refs…/other-hits.tsv`, 8.9 МБ).
10. **Тема `expressions`:** в `dev/` такой папки нет. Создавать (`dev/expressions/<агент>/`) или положить в `structural_call`?
11. **Ссылки на `build2/`:** 799 отслеживаемых скриптов упоминают `build2/`. Переносы a-файлов могут сломать относительные пути в этих скриптах. Проверка не делалась.
12. **Заметки `build2/*.md`:** `sol-native-aot-haiku.md`, `sol-scope-haiku-compile.md` — класс a, но тема не определена. Предложение: `dev/docs_short/haiku/` или `dev/structural_call/haiku/` — решить.

## Что не сделано

- Ничего не перенесено и не удалено; `git add` и коммиты не делались.
- Не читал содержимое каждой папки агентов: решения по классам основаны на расширениях, сегментах пути и совпадении с HEAD.
- Список `MOVE-PLAN.tsv` — по папкам для агентов (правило переноса), не по каждому из ~6 300 файлов класса a. Полный список класса a по папкам можно выгрузить из `plan-agent-a-files.txt` (путь на файл, по одной строке).
- Не собирал и не запускал сборки; воспроизводимость после переноса не проверял.
- Корневую `build/` не перечислял и не читал.
- Файл `reference-producer117.patch` не открывал; в плане его нет (удалён коммитом `76dedfc6f`).

## Сырые файлы рядом

- `MOVE-PLAN.tsv` — построчный план (673 строки).
- `plan-rows-files.tsv` — построчные решения по `test_migration`, `structural_call/opus`, мелким пунктам и `buold_temp` (2 544 строки).
- `plan-agent-folders.tsv` — папки агентов (85 строк, по папкам).
- `plan-agent-a-files.txt` — пути класса a в папках агентов (список для переноса по правилу).
- `plan-agent-c-files.txt` — пути класса c в папках агентов.
- `plan-agent-big-files.tsv` — файлы больше 5 МБ в папках агентов.
- `copy-verdicts.tsv`, `copy-verdict-examples.tsv` — пункт 5.
- `classify_build2.py` — правила по именам папок (для темы).
