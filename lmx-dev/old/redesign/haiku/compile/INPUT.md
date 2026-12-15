# Вход для проектирования `sys\compile(@S)`: нормы, прежняя линия, бутстрап, разрывы

Исполнитель: Haiku, 8 декабря 2026. Отчёт без изменений кода. Все ссылки проверены чтением файлов: нормы в рабочем
дереве на `main`; прежняя линия — git-объекты заморозки `493f3d277` (`git show 493f3d277:путь`); бутстрап — рабочая
копия на `main` после `182f77db0` и манифесты `gate.json`/`draft.json` его перевода. Строки указаны по файлам, как они
лежат сейчас.

## 1. Нормы

### 1.1. Операции `sys\` — `html/LMX_semantics.en.md`, 3448–3457

Строки таблицы (3448–3453) в той части, что касается компиляции и проверки:

> `sys\check(@S)` | Check names and statically known requirements for the selected calls and the data affecting them.
> `sys\translate(@S)` | Produce L1 text and diagnostics, returned as an ordinary Structure with `l1` and `errors`.
> `sys\compile(@S)` | Run the requested construction/checking, L1/C generation, build-test, machine-compilation, and registration chain.
> `sys\endturn()` | Reach the turn boundary under the execution contract.

Текст после таблицы, 3455 и 3457:

> Semantic checking follows the calls being compiled and their data requirements. Other graph records remain data.
> … An explicit `sys\compile` also runs build tests and installs a native implementation on success. The stage order is described below (#explicit-compilation).

### 1.2. Явная компиляция — `html/LMX_semantics.en.md`, 3462–3489 (`#explicit-compilation`)

3475–3481, путь через L1 и C99:

> 1. Construct the pure graph grammatically from supplied source, or use an already supplied graph.
> 2. Check the calls being compiled and the data affecting them, then generate L1 and C99.
> 3. Interpret the required build-test methods on the graph being accepted.
> 4. On success, compile machine code and register its native descriptor.
> 5. For a runtime update, accept the prepared installation at `endturn`.

3483: «Compiling does not launch the application's entry.»

3485: «A runtime backend such as SLJIT follows the corresponding contract—graph preparation, interpreted tests, machine
compilation and registration, then the boundary—without requiring C text or an external C compiler.»

3487: «A native descriptor is an ordinary Structure describing machine variants/signatures, module and entry references,
and any generated L1/C paths. An arena service table maps Structure addresses to those descriptors. `sys\native(@S)`
reads that mapping without executing S.»

### 1.3. Граница хода — `html/LMX_semantics.en.md`, 3502–3507 (`#endturn-receiver`)

3507: «After cleanup, normal end-of-turn processing runs. … After successful explicit compilation, that next entry uses
the prepared machine update; `endturn` by itself neither detects edits nor starts checks or compilation.»

### 1.4. Контракт ядра — `docs/spec/kernel-implementation.en.md`, 1138–1161

1138 (AOT-путь):

> On the ahead-of-time (AOT) path, `sys\compile(@S)` explicitly checks/builds the clean graph (from sources only when
> they are given; an already built runtime or clean graph is used as it is), translates through L1 and C, performs its
> required build/test phase in interpretation mode on the graph being accepted, and only after the tests pass compiles
> and links and registers successful variants in the existing call tables.

1145 (`#endturn-receiver`): «`sys\endturn()` exits through registered finally cleanups in reverse order to the ordinary
turn boundary.»

1158–1159 (`#runtime-backend`): «AOT and run-time paths. The chain above (clean graph, L1/C, interpreted tests, machine
compilation) is the ahead-of-time (AOT) path. At run time the planned runtime backend is the separate SLJIT module, not
the translator (a plan: the module is not built yet).»

### 1.5. L2 — `docs/spec/L2_spec_en.md`, 807

«`sys\compile(@S)` includes clean-graph construction/checking (from sources only when they are given; an already built
runtime or clean graph is used as it is), L1/C generation, the required build tests, which run in interpretation mode on
the graph being accepted, and only after they pass machine compilation and registration of resulting variants in call
tables.»

### 1.6. Первая сборка — `docs/spec/CORE.md`, 245–254 (`0.7 The first build and its gates`)

Пункты приёмки (249, 251, 254): «1. The form gate is zero.» «2. Generations 2 and 3 are equal byte for byte on WSL
Ubuntu …» «3. The five conditions of the final check hold by facts: one parse, one clean graph, the flat node with the
reserve in an arena table, a running program that is the graph and native methods only, the graph pointer in a local of
R0.» Глава не задаёт, что переводить: она задаёт условия приёмки первой самосборки.

### 1.7. Решение автора по этому входу — `LMX_blog/2026-12-08-fromlmx-and-compile.md`

Авторские слова (строки 6–8): «компиляция это что типа sys\compile (поищите) и это другое действие и логично его тоже уже
сразу делать, чтобы транслятор и sljit потом шли по одному пути». Итог (строка 12): «Компиляция — отдельное действие
`sys\compile(@S)`: компилируется дерево вызовов от `S` с требованиями их данных, а не все исходники».

## 2. Прежняя линия (заморозка `493f3d277`): что переводилось и как заполнялась таблица

### 2.1. Состав

Рецепт `dev/leaf_writer/opus/l1/start_pf_s5.sh` (124 строки) накладывает закоммиченные файлы в каталог стадии:
`git archive` слоёв `tree1c`, `l1_3` трёх исполнителей, `pointer_forms/<e>/src|tools` (строка 53), слоёв `s5` (58) и
дополнительных папок `LW_EXTRA_OVERLAY` (64, по умолчанию пусто). Затем `overlay_tree.py` (90) собирает всё в один
`TREE`, `check_dedent.py` проверяет все `.lm2` (92), после чего запускаются `lw_build.sh` (114), `lw_selftests.sh` (115)
и `run_lw_parts.sh` (120).

### 2.2. Что переводилось: всё наложенное дерево, точки входа не выбирались

- `lw_build.sh:88`: `rels` = `find . -type f` по всему `TREE`, отсортировано (`LC_ALL=C sort`).
- `lw_build.sh:90`: `d7_stage.py "$BASE" "$S" "$TREE" "${rels[@]}"` копирует в стадию каждый из этих файлов.
- Переводчик вызывается командами `build-self` (108), `build-runtime` (134), `build-frontend-host` (136) и
  `build-graph` (125, 142). Аргумент `0 entry 0 -- …` задаёт командный вход самого инструмента: в этих скриптах нет
  `--entry` и нет имени тела программы.
- Поиск выбора единиц перевода в исходниках (`entry`, `reachab`, `closure`, `entry point`) в `l2src/`, `l1src/`, `lm1/`
  и `selfbuild/` дал только документы и комментарии. Внутренности бинарника `l2trans.exe` я не прослеживал, поэтому
  утверждаю только то, что видно в скриптах: вход стадии — всё дерево, а не дерево вызовов от точки входа.

### 2.3. Таблица нативных дескрипторов: состав описан, код заполнения не найден

Описание в `selfbuild/README.md`:

- строки 21–23: «parent/length/storage and arena tables for capacity/call-native descriptors. … Known native calls are
  direct C calls. Explicit sys\compile replaces edit tracking/native reset; mandatory executable-code snapshots are
  cancelled.»
- строка 51: «This does not install call tables, select a compiled variant or remove native tracking.»
- строки 486–487 (цель M13): «capacity/call-native tables in the arena … three descriptor addresses and no-argument
  getters from current data.»

Поиск по `call table`, `native descriptor`, `descriptor table` в `l2src/`, `l1src/`, `lm1/build/` и `selfbuild/` дал
только эти строки и `l1src/l1trans.lm1:36` (таблицы импорта строковых дескрипторов, не нативные). Поэтому то, как именно
заполнялась таблица, по коду не установлено: установлен только состав (таблицы в арене, адреса трёх дескрипторов,
`sys\native`).

## 3. Бутстрап сегодня: манифест замыкания

Формат `lmx-bootstrap-closure-1` (`--manifest`, `lmx-dev/bootstrap/bootstrap.py:59`): поля `entry`, `sources` (путь и
sha256 каждого входного файла), `c_headers`, `build_checks`, `build_check_policy`, `data_model`, `target_os`,
`output_sha256`.

| Вход | entry | sources | c_headers | build_checks |
| --- | --- | --- | --- | --- |
| гейт (`final-flow/gate.json`) | `Gate\run\main` | 6: `lmx-dev/gate/gate.lm2`, `lexer.lm2`, `records.lm2`, `rules.lm2`; `lmx-dev/kernel-draft/kernel/memory.lm2`, `platform.lm2` | 10 | 0 |
| черновик (`final-flow/draft.json`) | `DraftChecks\run` | 61: все `kernel/*.lm2` и `tests/*.lm2` | 11 | 0 |

Как это работает сейчас:

- `--entry` — «selected body, e.g. Check\run» (`bootstrap.py:55`): точка входа — имя тела, не структура `S`.
- `validate_entry` (`flow.py:1229`) вызывает `analysis.call(entry, …)` (`flow.py:1241`): проверка обходит замыкание
  вызовов от входа (достижимость — только для проверки присутствия чтений).
- `compile` (`compiler.py:931`) обходит `self.program.methods` (`compiler.py:934`), то есть все методы входных файлов;
  граф строится по `top_statements` всех файлов (`compiler.py:112`).
- Выход — один standalone C99 и манифест. L1 не выдаётся. Реестра нативных дескрипторов нет: `c_registry_scopes`
  (`compiler.py:133, 145, 887`) — это реестр объявлений C, а не таблица установленных нативных входов.

## 4. Разрывы между сегодняшним бутстрапом и «деревом вызовов от `S` и его требованиями данных»

- **G1. Вход.** Сейчас вход — имя тела (`--entry`, `bootstrap.py:55`). Нужен оператор `sys\compile(@S)` с аргументом-
  структурой; такого оператора в бутстрапе нет.
- **G2. Дерево вызовов.** Эмиссия идёт по всем методам (`compiler.py:934`) и всем операторам всех файлов
  (`compiler.py:112`). Нужен обход от `S` по вызовам, включая вызовы через указатели на методы; проверка уже обходит
  вызовы (`flow.py:1241`), но эмитирует всё.
- **G3. Требования данных.** Нет вычисления набора полей, записей, дескрипторов типов и строк, нужных дереву вызовов.
  Граф строит `GraphEmitter` для всех объявлений входных файлов. Нужен отдельный обход «данные, читаемые и пишемые
  деревом», который задаёт и граф, и дескрипторы.
- **G4. Проверки `sys\check`, `sys\checkL3`, `sys\translate`.** Отдельных результатов нет. `validate_entry` — проход
  присутствия чтений (`flow.py:1229–1236`, docstring: «no language-level interpreter or accepting-test phase is
  implemented here»). `sys\translate` с результатом «`l1` и `errors`» не реализован.
- **G5. Фаза тестов на принимаемом графе.** Нет. `build_checks` всегда пуст, отказ теста нигде не останавливает
  установку.
- **G6. Таблица нативных дескрипторов и `sys\native`.** Нет. После компиляции дескриптор не регистрируется; бутстрап
  пишет только C-файл.
- **G7. Варианты и сигнатуры вызовов («call tables»).** Нет выбора варианта; у бутстрапа один путь вызова — прямой
  C-вызов.
- **G8. Установка на границе хода (`endturn`).** Нет: компиляция не подготавливает подменяемый нативный вход.
- **G9. Общий путь транслятора и SLJIT.** Общего понижения нет; SLJIT не построен (`kernel-implementation.en.md:1159`,
  «a plan: the module is not built yet»). Сейчас единственный путь — C.
- **G10. Откат при провале.** Нечего откатывать: установки нет, поэтому провал теста сводится к отказу без записи
  (сейчас отказ не публикует C-файл: `tests/test_bootstrap.py`, `assert_rejected`).

## 5. Не проверено

- Внутренний выбор единиц перевода в `l2trans.exe` (раздел 2.2) — по исходникам не прослежен.
- Код заполнения таблицы нативных дескрипторов в прежней линии (раздел 2.3) — не найден по поиску.
- Полный набор требований данных для любого дерева вызовов (G3) не вычислялся: это работа проектирования.
