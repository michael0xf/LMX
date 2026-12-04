# Аудит репозитория: что должно быть в git

Request ID: OPUS-HAIKU-REPO-AUDIT-20261204-02
Только чтение. Ничего не собирал, не менял, не коммитил, не запускал компиляторы и sandbox-build.
Корневую папку `build/` не перечислял и не читал: все `git status` шли с `:(exclude)build`. Файл `steps/witnesses/used-scope-20261020/reference-producer117.patch` не открывал: проверил только существование (`test -e`), в `git grep` он исключён.

Метки: **[факт]** — проверено командой, указан путь или команда. **[гипотеза]** — вывод без прямой проверки. Сырые списки лежат рядом в `dev/repo_audit/haiku/`.

Снимки времени (важно, дерево менялось во время аудита):
- неотслеживаемые, 04:18: `untracked-outside-build.txt`;
- игнорируемые, ~04:21: `status-ignored-outside-build.txt`;
- неотслеживаемые, 04:34: `untracked-outside-build.now.txt` (2959 строк).

Между снимками сделаны два коммита Opus: `9bf1869cd` (03:38:57, `dev/current_step/haiku`, отслеживается) и `76dedfc6f` (04:21:49, см. A.4).

## Итог

1. Вне `build/` и `build2/` неотслеживаемых путей 2959 (04:34). Из них 2476 — деревья `tree*` (прогоны, **[факт]**: `start_pf_s5.sh` строка 21, `TREE=$D/tree-$L`), 92 — логи. Остальное (368) — смешано: `dev/test_migration`, `dev/structural_call/opus`, `dev/dynamic_object`. Авторское, которое по правилу должно быть в git: `dev/acceptance/a4-wide` (11 скриптов) и `phys_int.lm3` в корне. Решение за автором.
2. Игнорируемых вне `build/`/`build2/` ~35 тыс. Почти всё сгенерированное: `dev/mixa_sandbox/build` (15,712), `dev/l2src_sandbox/build` (8,002), `dev/l3_interp/build` (2,772), `buold_temp/` (≈2,100), `*.pyc`, `*.stackdump`, логи. Исключения: два файла в `steps/witnesses` (п. A.2).
3. Отслеживаемых файлов под `build/` или `build2/`: 51. Из них 8 — сид самосборки `lm1/build/` (995,680 байт), 43 — `third_party/lmx_c99_compact/vendor/…/build/` (внешний vendor). Под `build2/` ничего не отслеживается (`git ls-files build2` = 0).
4. Самосборка L1 (`tools/run_self_build.sh`, `tools/bootstrap_l1.sh`) стартует **только из git**: сид `lm1/build` и gcc, `build2` не нужна **[факт, по коду; не запускал]**.
5. Конвейер s5 (`lw_build.sh`, `start_pf_s5.sh`) стартует **из build2**: принятые tool, frontend и `driver.o` лежат там и не отслеживаются. В чистом клоне его не запустить **[факт по путям]**.
6. Kit `dev/linux_bootstrap/kit` **не содержит** своего payload: нет `manifest.json` и готового набора C **[факт]**.
7. Кандидат «минимального C» для L2-цепочки — шесть `.c` (25.04 МБ) и 116 заголовков `*.lm1.h` (0.53 МБ) из принятой стадии `a4e`, сейчас только в `build2` (игнорируется) **[факт по путям; достаточность не проверял]**.

---

## A. Неотслеживаемое и игнорируемое вне `build/` и `build2/`

### A.1 Неотслеживаемые (`??`), снимок 04:34, 2959 путей

Команда: `git status --porcelain -uall -- . ':(exclude)build' ':(exclude)build2'` (**[факт]**). Сырой список: `untracked-outside-build.now.txt`.

| Папка | Путей | Класс | Что это (выборка) |
| --- | --- | --- | --- |
| `dev/leaf_writer` | 2568 | (2) генерировано | 2476 — деревья `tree*` (в т. ч. `tree-*` от `start_pf_s5.sh`), 92 — `sonnet/controls/write_path/*.log` |
| `dev/test_migration` | 341 | (3) смешано | `haiku` 178, `helper` 163. 84 `.py` (скрипты — кандидаты в git), 153 `.lm2`, 54 `.rule48`, `bak-*.tsv` (резервные копии — (2)), `batches/` (выход пакетов). Нужно решение автора |
| `dev/structural_call/opus` | 26 | (3) | копия прогона: `inputs.sha256`, `lmx_graph_run.lm2`, `l2_graph_build.lm2`, `graph-full-1..4.tsv`; есть авторский патч `s1-kernel.patch` (кандидат в git) |
| `dev/acceptance/a4-wide` | 11 | (1) авторское, в git | `a4_wide_run.sh`, `a4_witness_wide.py`, `full_cmp2.py`, `g12_compare.sh`, `g12_generations.sh`, `gen_accept.sh`, `graph_set.sh`, `one_build.sh`, `rows_set.py`, `seq05.sh`, `verdict_cmp.py`. По `AGENT_RULES.md` постоянные входы приёмки живут в `dev/` |
| `dev/repo_audit` | 8 | (1) мои файлы | этот отчёт и сырые списки аудита |
| `dev/physical_write/opus/receipt` | 2 | (2) квитанции | `machine-declarations-s2k04-pwk01.diff`, `…pwk02.diff` |
| `dev/docs_short/helper` | 1 | (1) | `SEARCH-20261130-02.md` (поисковая записка) |
| `dev/dynamic_object/haiku/work` | 1 | (3) | `satisfies_map.tsv` |
| `phys_int.lm3` (корень) | 1 | (1), не на месте | 546 байт, авторская проба (`Observed`, `touch_case`, `Bad`). Перенос в `dev/` — по смыслу (гипотеза: `dev/physical_write` или `dev/dynamic_object`) |

Итог по классам: (1) авторское, в git — 21; (2) сгенерированное/прогонное — 2,570; (3) смешанное или неясное — 368. Сумма 2959. Точная разбивка по файлам для `dev/test_migration` и `dev/structural_call/opus` не сделана (см. раздел «Не сделано»).

### A.2 Игнорируемые (`!!`), снимок ~04:21, 34,962 путей

Команда: `git status --porcelain --ignored -uall -- . ':(exclude)build' ':(exclude)build2'` (**[факт]**). Сырой список: `status-ignored-outside-build.txt`. Тип файлов — по расширению (**[факт]**): log 10,123; lm1 6,304; h 4,973; c 3,317; o 2,397; stdout/stderr 2,166+2,166; lm2 1,590; exe 690; txt 358; ps1 183; java 182; xml 82; pyc 79; json 68.

| Папка | Путей | Класс | Комментарий |
| --- | --- | --- | --- |
| `dev/mixa_sandbox` | 15,841 | (2) | `build/` 15,712; копия ядра `l2src/` 107 (**[факт]**: комментарий в `.gitignore`: «staging is a COPY … never a source»); `.exe`, `.lock`, `.properties` |
| `dev/l2src_sandbox` | 8,013 | (2) | `build/` 8,002, `tests/` 11 |
| `dev/pointer_forms/sonnet` | 5,678 | (2) в основном | `controls/candidate-*/logs/*.log`; `RESULTS.md` — итоги (класс (3)) |
| `dev/l3_interp/build` | 2,772 | (2) | сборка |
| `buold_temp/` | ≈2,100 | (2) | `l2_harness` 1,463; `codex_operand_*`, `codex_places152_*` — скрипты, журналы, временные `.lm2`/`.c` |
| `dev/l1src_sandbox` | 336 | (2) | `stdout`/`stderr` 158+158, `.c`, `.json` |
| `dev/vm_jvm/out` | 13 | (2) | `.class` |
| `*.pyc`, `__pycache__/` | ≈80 | (2) | `tools/`, `docs/spec/…`, `tests/`, `dev/acceptance/a4-wide` |
| `*.stackdump` | 4 | (2) | `selfbuild/src/l2src/`, `selfbuild/tests/`, `claude_chat/` (**[факт]**) |
| `claude_chat/profiles`, `.claude-bridge/`, `claude_chat/latest` | ≈50 | (3) состояние инструментов | сессии, конфиг, журналы. В git не нужны; личные данные — не коммитить |
| `steps/witnesses/used-scope-20261020/physical-cell131-probe.lm2`, `…physical-cell131-test.c` | 2 | **(1), скрыто локально** | **[факт]**: игнорируются строками 20–21 `.git/info/exclude`, а не `.gitignore`. Это авторские пробы; решение — в git или в `dev/` |

### A.3 Не неотслеживаемое, но изменённое или удалённое (**[факт]**, `git status --short`)

- ` M dev/pointer_forms/sonnet/pnx/scan.tsv` — отслеживаемый файл изменён, не в индексе.
- Удалённые из git в `76dedfc6f` (см. A.4) — их больше нет в `git status`.

### A.4 Изменения во время аудита (**[факт]**)

- `9bf1869cd`, 2026-12-04 03:38:57, `[opus]`: добавлены `about_current_step.md` и `dev/current_step/haiku/` (отслеживается, 7 файлов).
- `76dedfc6f`, 2026-12-04 04:21:49, `[opus]`: два патча `docs/tasks/3-Dec-2026*/` удалены из git. По тексту коммита также удалены с диска `docs/tasks/ffgg.txt` (был неотслеживаемым), `steps/handoff/m11-step5b-inventory-appendix-20261111.md` и `steps/witnesses/used-scope-20261020/reference-producer117.patch`. Проверено: `docs/tasks/ffgg.txt` на диске нет, `git log --all -- docs/tasks/ffgg.txt` пусто (никогда не коммитился). Это решение автора, в аудит не входит.

---

## B. Отслеживаемые файлы под `build/` или `build2/`

Команда: `git ls-files | grep -E '(^|/)build2?/'` → 51 путь (**[факт]**, `tracked-under-build.txt`).

**Сид самосборки `lm1/build/` — 8 файлов, 995,680 байт** (**[факт]**, `git ls-files -s lm1/build` и `git cat-file -s`):

| Файл | Байт |
| --- | ---: |
| `lm1/build/buildCore.lm1.c` | 40,872 |
| `lm1/build/finalize.lm1.c` | 12,684 |
| `lm1/build/l1src/p0.lm1.h` | 7,681 |
| `lm1/build/l1trans.lm1.c` | 469,590 |
| `lm1/build/make.lm1.c` | 7,443 |
| `lm1/build/own.lm1.c` | 7,728 |
| `lm1/build/parser.lm1.c` | 224,274 |
| `lm1/build/printTree.lm1.c` | 225,408 |

Последний коммит, касавшийся `lm1/build`: `4f60815df`, 2026-09-30 02:48:09 -0300 (**[факт]**). Неотслеживаемых и игнорируемых файлов внутри `lm1/build` нет (`git status --porcelain --ignored -uall -- lm1/build` пусто).

**Сравнение со старым проектом** (**[факт]**, `C:/Nyasha_Planet/lingvamyxa_old_worked_version/.gitignore`, строки «Lingvamyxa tracked generated source snapshot»):
- старый: `!lm1/build/` и поимённые `!lm1/build/<имя>.lm1.c` для восьми файлов: `buildCore`, `finalize`, `make`, `own`, `parser`, `rest_lmx_http_client`, `rest_lmx_http_server`, `trans`. Сумма по листингу `lm1/build` — 4,017,459 байт. В листинге есть также `printTree`, `trans_library`, `vcpkgFetch`, которые не разблокированы и в git не попадают;
- текущий LMX: `.gitignore` строки 15–21: `!lm1/build/` и `!lm1/build/**` — разблокирована **вся** папка, а не поимённый список. Состав отличается: `l1trans` (вместо `trans`), `printTree`, `l1src/p0.lm1.h`; нет `rest_lmx_http_client/server`.

**43 отслеживаемых файла под `third_party/lmx_c99_compact/vendor/…/build/`** (**[факт]**, `tracked-under-build.txt`; первые — `apr-util/build/`): внешний vendor, не сид. [гипотеза] это ожидаемо, но подтвердить должен автор.

---

## C. Что самосборка берёт сегодня и чего не хватает в чистом клоне

### C.1 Входы из `build2/` в скриптах конвейера

Проверено по строкам скриптов и по существованию на диске (**[факт]**):

| Скрипт, строка | Вход из `build2/` | Есть сейчас | Размер |
| --- | --- | --- | ---: |
| `dev/leaf_writer/opus/l1/lw_build.sh`:30 | `T1` — принятый tool: `build2/opus-s3/stage-s3-01/opus-s301-tool01/lmxtool-tool.exe` | да | 2,473,497 |
| `lw_build.sh`:33 | `FE0` — принятый frontend по умолчанию: `build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-feh01/l2trans.exe` (переопределяется `LW_FE0` или REF) | да | 2,738,915 |
| `lw_build.sh`:34 | `RT0` — `driver.o` опубликованного runtime: `build2/opus-s2/stage-s2k04/opus-s2k04-rt02/driver.o` | да | 972,148 |
| `lw_build.sh`:28 | `B` — frontend для `build-self`: `build2/codex_fix250generationchain01/cold-candidate48/full48/g2/frontend` | да (каталог) | — |
| `lw_build.sh`:29 | `BASE` — стадия `build2/opus-s3/stage-s3-01` | да | — |
| `lw_build.sh`:25–27 | `CF` и `LOCK` — `build2/codex_fix250generationchain01/…/machine.lock.d` | **LOCK сейчас нет** (конвейер свободен) | — |
| `start_pf_s5.sh`:67 | `FE0` по умолчанию: `build2/opus-lw/stage-lw13a/opus-lw13a-feh01/l2trans.exe` | да | 2,789,385 |
| `start_pf_s5.sh`:23 | REF/база `--quick`: `build2/opus-lw/stage-<база>/opus-<база>-feh01/l2trans.exe` (например `a4e`: 2,904,069) | да | — |
| `start_pf_s5.sh`:27 | `LOCK` (тот же `machine.lock.d`) | нет сейчас | — |
| `lw_selftests.sh` | `CF`, `build2/opus-lw/stage-<метка>`, `build2/opus-lw/<метка>/selftests-run`, `quick-plan.log`, PREV-стадия | — | (прочитаны только строки с `build2`, grep) |
| `run_lw_parts.sh` | пишет в `build2/opus-lw` | — | (grep) |

Из `build2` читаются **только** бинарники и `driver.o`, плюс каталоги стадий и блокировка. Отслеживаемых копий их нет (`git ls-files build2` = 0).

Отслеживаемые зависимости конвейера (**[факт]**, `git ls-files`): `lw_selftests.sh`, `run_lw_parts.sh`, `quick_s5.py`, `overlay_tree.py`, `check_dedent.py`, `dev/acceptance/guarded_build.ps1`, `steps/handoff/coder-20261129/coder-tools-20261129/d7_stage.py`; `dev/leaf_writer/opus/l1/tree1c` (23 файла), `dev/leaf_writer/sonnet/l1_3` (11 файлов).

`git grep -l 'build2/'` по `*.sh`, `*.py`, `*.ps1`, `*.lm1` даёт 799 отслеживаемых скриптов с упоминанием `build2/` (**[факт]**). Большинство пишут результаты в `build2/`, а не читают оттуда; в этом отчёте они не разобраны.

### C.2 Что будет в чистом клоне

| Путь | Что нужно | В чистом клоне |
| --- | --- | --- |
| `tools/run_self_build.sh` (L1-цикл) | gcc и сид `lm1/build` (8 файлов) | **есть** (**[факт]**: `tools/run_self_build.sh` строки 48–55, `MAP`; строки 112–119, B0) **[гипотеза]**: цикл B0→B1→B2 пройдёт без `build2` |
| `tools/bootstrap_l1.sh` | сид `lm1/build/l1trans.lm1.c` | **есть**; при отсутствии сида выводит «It is VERSIONED … check git ls-files lm1/build» (строки 75–80) |
| `dev/leaf_writer/opus/l1/lw_build.sh`, `start_pf_s5.sh` (конвейер s5) | T1, FE0, RT0 из `build2`, `machine.lock.d` | **нет** — нужны принятые бинарники, которых в git нет |
| `dev/linux_bootstrap/kit` | payload: C-набор (см. C.3) | **нет**, см. C.3 |

Старые ссылки на `lm1/build` в текущих скриптах (**[факт]**, `git grep -n lm1/build`, 688 файлов в поиске, основные): `tools/run_self_build.sh`, `tools/bootstrap_l1.sh`, `l1src/buildCore.lm1` (генерирует команды сборки), `l1src/README.md:5`, `dev/l2src_sandbox/run_self_build.ps1`, `dev/mixa_sandbox/tools/build_mixa.ps1` и `go.sh`, `dev/linux_bootstrap/seed_recovery/seed_inputs.json` и `prepare_*.py`. Пайплайн s5 (`lw_build.sh`) сид напрямую не использует.

### C.3 Kit и его payload (**[факт]**)

`dev/linux_bootstrap/kit/` содержит `ASSEMBLY.md`, `SPEC.md`, `assemble.py`, `build.py`, `check.py`, `check_inputs/` (smoke.lm2, smoke_main.c, README). Манифеста и payload нет.
- `kit/SPEC.md:4` — kit «contains `manifest.json` and the complete generated payload named there»;
- `kit/SPEC.md:13` — «the resulting verified local payload»;
- `dev/linux_bootstrap/README.md:20–25` — сборщик «compiles shipped C and generated headers into the tool, hosted frontend, backend, libc and runtime objects. A complete generated production payload is still absent»;
- `dev/linux_bootstrap/README.md:24` — «generated production payload is still absent».

Итог: payload по описанию — готовый набор C для tool, frontend, backend, libc и runtime. **Не существует.** Ни `manifest.json`, ни payload-каталога в kit нет.

### C.4 Откуда берётся C принятых бинарников (**[факт]**, `ls -la` по стадиям)

Принятые стадии: `build2/opus-lw/stage-a4e` (шаг 4, `a4e`) и `build2/opus-s3/stage-s3-01` (tool базы s5).

| Бинарник | Стадия и папка | C-файлы (байт) | L1/L2-вход |
| --- | --- | --- | --- |
| frontend `l2trans.exe` | `stage-a4e/opus-a4e-feh01/` | `l2trans.c` 12,429,488; `backend.c` 1,751,441; `l2_libc.c` 325 | `l2trans.lm1` 261,008; `backend-source.lm1` 849 |
| runtime `driver.o` | `stage-a4e/opus-a4e-rt01/` | `driver.c` 5,869,242 | — |
| tool `lmxtool-tool.exe` | `stage-a4e/opus-a4e-tool01/` | `lmxtool.c` 2,958,297 | `lmxtool.lm1` 229,661 |
| tool базы s5 | `stage-s3-01/opus-s301-tool01/` | `lmxtool.c` 2,923,749 | `lmxtool.lm1` 229,661 |
| граф `graph_trans-prod.exe` | `stage-a4e/opus-a4e-graph02/` | `graph_trans.c` 2,034,662 | `graph_trans.lm1` 234,136 |
| заголовки | `stage-a4e/headers/` | 116 `*.h` (`*.lm1.h`), 526,828 | — |
| исходники L1 | `stage-a4e/src/` | 226 `*.lm1` (36,254,727 вместе с 95 `*.lm2`) | — |

Суммарно C шести файлов `a4e` (frontend ×3: `l2trans.c`, `backend.c`, `l2_libc.c`; runtime `driver.c`; tool `lmxtool.c`; граф `graph_trans.c`): 25,043,455 байт. С заголовками — ≈25.6 МБ **[факт по размерам]**.

Все эти файлы — **сгенерированные** (лежат под `build2/`, игнорируются `/build2/` в `.gitignore`), в git их нет.

**Кандидат аналога старого `lm1/build`.** Для L1-транслятора аналог уже есть — сид `lm1/build`, 8 файлов, 995,680 байт, и он отслеживается. Для L2-цепочки (frontend, runtime, tool, граф), которой нужен s5, минимальный кандидат — шесть C-файлов из `a4e` (25.04 МБ) и 116 заголовков (0.53 МБ). Они нужны, чтобы собрать принятые бинарники **без** LMX-бинарника. **[гипотеза]** Достаточность и воспроизводимость не проверял: сборка запрещена этим аудитом.

---

## D. Авторская разработка внутри `build2/`

Всего файлов под `build2/`: **4,540,307** (**[факт]**, `find build2 -type f | wc -l`, 6 мин). Кандидаты после отсечения сгенерированного (`find … -prune` по `stage-*`, `tree-*`, `graph-part*`, `graph-rows`, `head-*`; без `*.out`, `*.log`, квитанций; только `.lm2 .lm3 .lmx .sh .py .ps1 .bat .md .txt .patch .diff .tsv .gdb .expected`): **1,105,266** файлов в **120** папках верхнего уровня. Полный обход каждого файла не сделан (см. «Не сделано»).

Сводка по категориям (правила по имени папки, **[гипотеза]**, по выборке двух примеров на папку; файл `build2-folder-classes.tsv`, правила `classify_build2.py`):

| Категория | Папок | Кандидатов | Примеры | Куда по смыслу (гипотеза) |
| --- | ---: | ---: | --- | --- |
| копии и прогонные деревья | 34 | 1,050,357 | `sonnet-ports-20261129` 376,743 (копии `docs/`, `clean-*`, пары `before/after`); `helper-ports-20261129` 313,409; `codex_fix250generationchain01` 186,770 (`wt/` рабочие деревья); `opus-followup-20261203` 103,729 (копии `doc-review-*`, `common-s5i03/docs-committed`); `haiku-ports-20261129` 39,794; `opus-lw` 3,996 (копии `selftests-run`); `*-dry` по 2,531; `docs-unified-20261203-codex` 2,351; `scope-replay-*` по 157 | **не разработка**: копии и прогоны. Решение автора — архив или удаление |
| окружение | 1 | 7,400 | `lmx_dev`: `venv/Lib` 3,992 файла (окружение Python), `native/smoke-parity-*` 3,400 | venv — вне git. Пробы `native-probe/probe.lm2`, `launcher-probe/capture.py` — в `tools/lmx_dev` или `dev/` (гипотеза) |
| папки агентов (авторские и смешанные) | 83 | 47,421 | `sol-scope-audit-6mQIUJ7R` 19,733 (`lm2`, `lm3`, `expected`: пробы и ожидания); `sol-grammar-base-taj2874w` 8,139 (копии `dynamic-head-stage*`); `astra-tensor-20261127` 4,169 (`md`, `lm3`); `coder-grammar-20261127` 2,618; `sonnet-callable-20261129` 2,256; `sol-address-array-type-20261127` 2,161 (стадия 2,068 — сгенерировано); `sonnet-double-20261129` 1,247 (`render`) | (1)–(3) смешано. Размещение по теме `dev/<тема>/<агент>/` (см. ниже) |
| неясное | 2 | 88 | `test_migration` 84, `p12-baseline-355ez89v` 4 | нужен осмотр автором |

**Папки Haiku в `build2/`** (**[факт]**, по `build2-folder-classes.tsv`): 25 папок, 45,351 кандидатов, из них 21 папка (494 кандидата) вне копий и прогонов — это мои входы и записки: `sol-opened-admission-haiku`, `sol-static-admission-haiku`, `sol-declaration-controls-haiku`, `sol-expression-compact-update-haiku`, `sol-compile-diagnostics-haiku`, `sol-compiled-compound-haiku`, `sol-dense-literal-haiku`, `sol-sys-compile-haiku`, `sol-structural-writes-haiku` и др. Их место по правилу `dev/<тема>/<агент>/`: `dev/pointer_forms/haiku` (уже существует, для указательных тем), `dev/structural_call/haiku` (уже существует, для аргументов и вызовов), `dev/expressions/haiku` (новая папка, гипотеза). `haiku-ports-20261129` (39,794) и `*-pf-*-dry` — копии, в dev не переносить.

Существующие папки `dev/` с темами: `pointer_forms`, `structural_call`, `test_migration`, `acceptance`, `physical_write`, `dynamic_object`, `docs_short`, `leaf_writer`, `mixa_sandbox`, `l2src_sandbox`, `l3_interp`, `linux_bootstrap`, `names_p1_2`, `p0mix_a4`, `path_step`, `script_ports`, `vm_cil`, `vm_jvm`, `double_kernel` и др. (**[факт]**, `ls dev`).

Полный список папок с числом кандидатов и двумя примерами: `build2-folder-examples.tsv`; сводка по папкам с категорией: `build2-folder-classes.tsv`; число по верхним папкам: `build2-folder-counts.txt`.

---

## Решения для автора (короткий список)

1. `phys_int.lm3` в корне — перенести в `dev/` (тема по выбору).
2. `dev/acceptance/a4-wide` — 11 авторских скриптов не в git.
3. `steps/witnesses/used-scope-20261020/physical-cell131-probe.lm2` и `…-test.c` скрыты локальным `.git/info/exclude`.
4. `dev/test_migration` — 84 `.py` и часть `.lm2` не в git, нужен выбор.
5. `dev/structural_call/opus/s1-kernel.patch` — авторский патч, не в git.
6. Копии `build2/…-ports-…`, `wt/`, `*-dry`, `doc-review-*` — 1.05 млн файлов, судьба решается автором (архив или удаление); в git их нет и не должно быть.
7. 43 файла vendor под `third_party/…/build/` — подтвердить, что это разрешённый vendor.
8. Сид `lm1/build` (8 файлов, 995,680 байт) — отслеживается, достаточен для L1-цикла. Для s5 нужен отдельный решённый вопрос: класть ли 25 МБ C и заголовки `a4e` в git (аналог старого «snapshot») или в payload kit (его пока нет).

## Не сделано и почему

- Полный обход 1.1 млн кандидатов в `build2/` не делал: нужна отдельная работа; классы по папкам и примеры — из `build2-folder-classes.tsv`.
- Содержимое `dev/test_migration` и `dev/structural_call/opus` по файлам не разбирал, только расширения и имена.
- `selfbuild/README.md` (1312 строк) — читал только grep по `build2`, `lm1/build`, `seed`, не весь файл.
- `dev/linux_bootstrap/README.md` — прочитаны первые 60 строк и grep по `payload`.
- `to_fable2_fast_build.md` — прочитаны строки 33–69 (раздел `s5-quick`).
- `lw_selftests.sh` и `run_lw_parts.sh` — только строки с `build2` (grep), не весь текст.
- Не собирал, не запускал `sandbox-build`, не проверял воспроизводимость чистого клона (это требует сборки, а её нет в поручении).
- Файл `reference-producer117.patch` не открывал (только `test -e`: отсутствует).
- Отдельно: `build2-authored-candidates.txt` (121 МБ, промежуточный список кандидатов) удалён, чтобы не засорять папку; воспроизводится командой из раздела D.

Raw lists of this audit (status outputs, per-file lists over 190 KB, logs) were moved to `build2/repo_audit-runs/haiku/`
(Opus, 4 Dec): run outputs are not tracked.
