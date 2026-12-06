# Поиск по документам для пробы: ответы, вызов `c.` и запуск входа

- Request ID: FABLE-HAIKU-PROBE-20261206-02 (от fable_pc, задача E).
- Режим: только чтение. Программы не запускались, сборки не делались.
- HEAD `main`: `0b27988d7` (до коммита этого отчёта), дата 2026-12-06.
- Проверка: 67 цитат сверены скриптом со строкой файла на HEAD (путь, номер строки, точный текст): 67 совпадений, 0 расхождений.

## Что не найдено

1. README из запроса в HEAD не существуют: `tests/README.md`, `tests/README.en.md`, `tests/README.ru.md`, `tests/graph/README.md`, `tests/graph/README.en.md`, `selfbuild/tests/README.md`, `selfbuild/tests/README.en.md`, `dev/acceptance/a4-wide/README.md`. Существует только `tests/l2/current/README.md`.
2. Файл `tests/l2/suite.tsv`, на который ссылаются записи (`steps/current.md:7027`: «строка `tests/l2/suite.tsv:28` ждёт …»), в HEAD отсутствует.
3. В семи документах из E1 (`kernel-implementation.en.md`, `INTERPRETER_AND_NATIVE.md`, `docs/short/KERNEL.md`, `docs/short/SEMANTICS.md`, `html/LMX_semantics.en.md`, `L2_spec_en.md`, часть 2 `work_plan.md`) нет таблицы кодов ответа и нет предложения о смысле `answered N`. Слово `answer` там означает адресата ответа сообщения, например `html/LMX_semantics.en.md:2685`: «| `answer` | Prepared destinations for the calls' results. |».
4. В четырёх рабочих файлах из E2 (`steps/current.md`, `steps/defects.md`, `from_coder.md`, `about_current_step.md`) нет ни одной строки, где интерпретатор назван исполнителем вызова `c.`. Ни одна строка этих файлов не упоминает `tests/l2/current`.

## E1. Ответы выполнения

Определение кодов дано только в комментарии исходника интерпретатора. Источник: `selfbuild/src/l2src/lmx_graph_run.lm2`, строки 2836–2840, комментарий «The answers of the interpreter».

| код | смысл (дословно) | file:line |
| --- | --- | --- |
| 0 | «0 done» | `selfbuild/src/l2src/lmx_graph_run.lm2:2836` |
| 1 | «1 an address has no int representation where an int is needed» | `…lmx_graph_run.lm2:2836` |
| 2 | «2 a malformed expression (an operator without an operand, two operands in a row, an unknown token)» | `…lmx_graph_run.lm2:2836–2837` |
| 3 | «3 an unknown name» | `…lmx_graph_run.lm2:2837` |
| 4 | «4 a write refused (a slot that holds no int place)» | `…lmx_graph_run.lm2:2837–2838` |
| 5 | «5 a statement this slice does not execute» | `…lmx_graph_run.lm2:2838` |
| 6 | «6 division by zero» | `…lmx_graph_run.lm2:2838` |
| 7 | «7 an index outside the fields of a Structure» | `…lmx_graph_run.lm2:2838–2839` |
| 8 | «8 a structural form whose head is a known place that is no Structure» | `…lmx_graph_run.lm2:2839–2840` |

Ответы 3, 4 и 5 в записях:

- **3.** «`run answered 3` = «an unknown name»» — `dev/pointer_forms/helper/p2911/GROUPING-C.md:38`. «выход 3 со строкой `run answered 3`, то есть отказ.» — `design/structural-call/REVIEW-DESIGN-STRUCTURAL-CALL.md:1704`.
- **4.** «Место отказа: interp.log, `node\r := D\C()` — `graph: run answered 4`» — `dev/leaf_writer/helper/l1_2_rows/ROWS-A.md:154` (дата не указана). «The meaning of answer code 3 and 4 for these refusals is not in the norm; the codes are recorded as observed.» — `dev/from_build2/sol-compiled-compound-haiku/OBSERVED.md:31`.
- **5.** «interp — выход 5 и `run answered 5`; native — выход 1 и `R0 was stopped`.» — `design/structural-call/REVIEW-DESIGN-STRUCTURAL-CALL.md:2360`.

Смысл кода 5 расходится между источниками. Этот отчёт только фиксирует расхождение:

- таблица: «5 a statement this slice does not execute» (`selfbuild/src/l2src/lmx_graph_run.lm2:2838`);
- копия `dev/leaf_writer/helper/l1_3/src/l2src/lmx_graph_run.lm2:1841`: «a read of an absent value refuses 5 at the read.»;
- та же копия, `:1496`: «formal answers absence (5) until a write establishes it».

Выход процесса и ответ:

- «The exit: 0 done, else the answer; 2 for a usage error.» — `selfbuild/src/l2src/l2_graph_tool.lm2:4933` (команды `graph_trans`).
- «The answer of a run is the interpreter's `ans N` (`graph: run answered N`), `ok` for a completed program, `stop` for an image whose R0 was stopped.» — `dev/acceptance/a4-wide/rows_set.py:8–9` (док-строка скрипта, не норма).
- «В бинарнике любой отказ ядра — выход 1 и `lmx: R0 was stopped: its turn failed`; код ответа 3, 4 или 5 виден только в трассе и в `graph_trans run`.» — `dev/structural_call/sonnet/S1-BASE.md:16–17` (рабочая запись).

Наблюдение «graph: run answered 4» для `c_call_one_actual`: по таблице 4 означает «a write refused (a slot that holds no int place)». Документы не показывают, какая операция программы даёт 4.

## E2. Вызов `c.name(args)` в интерпретируемом коде

Нормативные документы:

1. «The interpreter executes the stored graph: L2 code with the same checks as L3 code, through the same wrappers of the low-level operations — L3 lacks only `c.*`.» — `docs/spec/L2_spec_en.md:36`. Это единственное нормативное предложение, которое относит интерпретацию к L2 и `c.*`. Механизм внешнего вызова интерпретатором в документах отдельно не описан.
2. Уровни: «| L2 | LMX with direct machine interfaces, written as `c.*`. |» — `html/LMX_semantics.en.md:67`; «| L3 | LMX with checked operations and without direct `c.*` interfaces. |» — `:68`; «L2 additionally provides direct machine interfaces, written as `c.*` under `L2:`.» — `:74`.
3. Таблица проверок, столбец «Интерпретация»: «| Код | Интерпретация | Нативное исполнение |» — `docs/spec/INTERPRETER_AND_NATIVE.md:145`; «| L2 | Те же проверки; для `c.*` — предусмотренные проверки на стороне LMX/ABI. | …» — `:148`.
4. Аргументы вызова, без различия интерпретатора и нативного кода: «In an evaluated call through the C door, C functions and macros receive already evaluated L2 values, not substituted L2 expression text.» — `docs/spec/L2_spec_en.md:1052`; «Function and macro calls through `c.name` receive already evaluated L2 values.» — `html/LMX_semantics.en.md:3076`.
5. Граница `c.*` относится к нативному коду: «Проверки границы `c.*` не инструментируют тело сторонней C-функции.» — `docs/spec/INTERPRETER_AND_NATIVE.md:161`; «The machine C door keeps its existing explicit contract» — `docs/spec/kernel-implementation.en.md:1202`.
6. Лексика и L1: «In heads beginning with `c.` or `py.`, internal dots remain within one token.» — `html/LMX_grammar.en.md:996`; «Вся запись `c.box.field` относится к явной записи Си.» — `docs/short/SEMANTICS.md:306`.
7. `docs/spec/CORE.md`, раздел 8 (строки 604–637): слова о `c.` нет. Ближайшее совпадение, строка 619: «build/test phase in interpretation mode on the graph being accepted» — о фазе сборки. `docs/short/KERNEL.md`: `c.` не упоминается.

Рабочие записи:

- **2026-10-23**, `steps/defects.md:1993`: «### WALKED-ROOT-C-DOOR-UNSUPPORTED — 2026-10-23, Opus …, OPEN». `:1999`: «обходчик не исполняет операций C-двери». Здесь «обходчик» — walker (`walkroot`, `--walk-methods`), а не интерпретатор.
- **2026-10-23**, решение Codex, `steps/defects.md:2009`: «ожидание строки ошибочно, обходчик не должен исполнять C-дверь.»
- **2026-10-29** (блок full45; дата по `steps/defects.md:2025`: «2026-10-29 (fable_pc, full45)»), `steps/current.md:7024`: «обходчик не исполняет C-дверь».
- **После среза 194** (заголовок `steps/current.md:8347`, «Срез194 (Opus, 2026-10-24)»; точная дата строки 8397 не указана), `steps/current.md:8397`: «This does not claim that a native C-door callee's body is interpreted because its caller was walked.»
- Значения `c.sizeof`: `steps/current.md:8004`, «`c.sizeof(touch())` пока даёт88/touches1 вместо7/touches0.» (срез 170, по имени свидетелей `l2tools170-20261023`, 2026-10-23); `steps/current.md:9552`, «`c.sizeof(touch())` теперь даёт7/touches0.» (срез 169, Opus, 2026-10-22). Исполнитель (интерпретатор или native) в этих строках не назван.
- Поиск по строкам, где одновременно есть интерпретатор и `c.` или C-дверь, в четырёх рабочих файлах дал две строки: `steps/current.md:8397` (выше) и `from_coder.md:129` (ложное совпадение, не о вызове). Ни одна не утверждает, что интерпретатор исполняет вызов `c.`.

Прогоны `tests/l2/current`:

- В четырёх рабочих файлах нет упоминаний `tests/l2/current`.
- `tests/l2/current/README.md:3`: «Revision 2026-12-02.»; `:17`: «All changed parser, compiler and runtime cases remain **NOT_RUN**.»
- В записях программа названа как строка набора `cdoor/c_call_one_actual.lm2` (`steps/defects.md:2103`), а сам набор — `tests/l2/suite.tsv`, которого нет в HEAD (см. «Что не найдено», п. 2).
- Соответствие старого и нового пути: `tests/l2/current/migration.json:154`, «"original": "tests/l2/cdoor/c_call_one_actual.lm2"»; `:159`, «"current": "tests/l2/current/cdoor/c_call_one_actual.lm2"».

## E3. Запуск входа `run FILE COUNT ENTRY`

Синтаксис:

- `selfbuild/src/l2src/l2_graph_tool.lm2:4995`: «graph_trans: usage: check FILE | run SOURCES [COUNT] [ENTRY] | …». По usage COUNT и ENTRY необязательны.

DATA тела входа:

- Для R0: «**R0** is the program entry method. In both native and interpreted execution, it starts as a procedure without DATA or user arguments.» — `html/LMX_semantics.en.md:3110`; «A method description stored in DATA does not by itself become an entry point.» — `:3113`.
- Для вызываемого, не R0: «Its actual `parent(C)` supplies DATA: input places, their requirements and defaults, and any result description.» — `html/LMX_semantics.en.md:768`.
- Тест-свидетель (не норма): «the entry path has three segments, each is read from the one before it;» — `selfbuild/tests/graph/entry_nested.lm3:1`; «the data of the body is Outer\Case.» — `:2`.
- Документы не описывают DATA тела входа при `run FILE COUNT ENTRY` для пути `Record\method`.

`return:` и результат:

- Запись от **2026-12-05** (`LMX_blog/q/coder-self-answers-20261205.md:3`), пункт 2:
  - «Маршрут входа (`graph_trans-prod … -- run FILE 1 ENTRY`) запускает тело без результата» — `:699`;
  - «`return:` в теле входа отвечает 5 до всякого эффекта; тело без `return` исполняется, вызовы с позиционными и именованными actual внутри него работают.» — `:701`.
- Нормативно: «Each activation obtains its own result when `return: value` executes in CODE.» — `html/LMX_semantics.en.md:1165`; «The root's last evaluated expression supplies the file's exit value. R0 itself declares no result, so return at that entry is bare.» — `:3131` (только для R0).
- Код 5 в таблице E1 — «a statement this slice does not execute» (`lmx_graph_run.lm2:2838`). Запись `:701` связывает 5 с `return:` во входе. Оба факта приведены без вывода.

Как наблюдается результат:

- «The answer of a run is the interpreter's `ans N` (`graph: run answered N`), `ok` for a completed program» — `dev/acceptance/a4-wide/rows_set.py:8–9`.
- «The exit: 0 done, else the answer; 2 for a usage error.» — `selfbuild/src/l2src/l2_graph_tool.lm2:4933`.
- Набор `selfbuild/tests/full-suite.tsv:5`: «ENTRY the program's LMX result (a decimal C int);»; `selfbuild/tests/suite/entry_negative.lm2:1`: «The suite's ENTRY is the program's LMX result, a C int».
- Тестовый README: «`DATA_FRAGMENT` requires ordinary graph loading and the written explicit CODE call; `R0_CODE` executes the actual root.» — `tests/l2/current/README.md:17`.

## Проверка

- Скрипт `scratchpad/e/check_e.py` (не коммитится): 67 цитат, 0 расхождений по пути, строке и тексту на HEAD `0b27988d7`.
- Отсутствующие пути проверены `git cat-file -e` на HEAD: 9 из них (см. «Что не найдено»).
- Раздел 8 `CORE.md` — строки 604–637, поэтому строка 619 входит в него.
