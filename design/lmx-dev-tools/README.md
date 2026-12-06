# Новые инструменты службы lmx-dev: проект для реализации на Python

6 декабря 2026. Проект — Opus; реализация — Astra, на Python, в действующей службе `tools/lmx_dev`; проверка
результата — Opus с помощниками. Автор, дословно: «подумайй какие инструменты там вам еще пригодятся в MCP (вплоть
до каталогизации в SQLight базу при компиляции и получения данных через запросы, если это возможно и полезно --
последняя функциональность все равно уйдетв том или ином виде в сам язык)»; затем: «запиши, это все сделает Astra на
Python а вы потом проверите».

Порядок реализации: [1](#t1) → [2](#t2) → [3](#t3) → [4](#t4) → [5](#t5). Каждый пункт сдаётся отдельно, с тестами в
`tools/lmx_dev/tests/` и записью в `tools/lmx_dev/VERIFICATION.md`.

## Откуда пункты

Всё ниже выросло из работы 6 декабря после патча `f3d9a59c5` (правило закрытия блоков).

- Патч правил сгенерированные `docs/spec/LMX_semantics.*.md` и `docs/spec/LMX_grammar.*.md` напрямую, а их
  источники `provenance/semantics-book.md` и `provenance/grammar.json` остались прежними. Это нашли
  `build_semantics --check` и `check_docs` уже после коммита.
- 20 записей `docs/spec/ARCHIVE_MANIFEST.json` устарели, а ни одна проверка их не сравнивает
  (`verify_documentation.py:155` пропускает манифест).
- Раздел `guide.rules` вырос до 2909 символов при бюджете ответа MCP 2600; это никто не проверял.
- Все сессии продолжали работать со старым `lmx-dev.exe` после перехода службы на Python, и сервер об этом не знал.
- Опись `return` в позиции trailer заняла у двух агентов часы поиска по тексту; признак «присоединял ли прежний
  парсер» вычислялся текстовыми правилами приблизительно. По графу разбора это один запрос.

## Общие требования

- Код — в `tools/lmx_dev/` и `lmx-dev/bootstrap/` (только чтение структур затравки, без второго парсера). Ответы MCP —
  на английском. Каждый новый tool доступен и через CLI `tools/lmx_dev/entry.py`.
- Инструменты не исполняют программы LMX и не открывают окно прежнего компилятора. Запуск затравки берёт общий
  machine lock, как `check_file`. Чисто документные проверки lock не берут.
- Всё, что пишется, пишется в `build2/lmx_dev/` (не отслеживается git). В репозиторий инструменты ничего не пишут.
- Работают на Windows и в WSL-клоне `/opt/apps/LMX` с одинаковым результатом; пути в ответах — относительно корня.
- Read-only tools помечены `readOnlyHint`. Длинные ответы режутся с явным `truncated` и продолжением, как у
  `get_spec_rule`.

<a id="reading"></a>
## Что прочитать перед работой

Общие правила и действующая служба:

- [AGENTS.md](../../AGENTS.md); [AGENT_RULES.md](../../AGENT_RULES.md): `#sync-main-only` (pull, коммит по точным
  путям, push, только `main`), `#build2-and-seed` (вывод только в `build2/`), `#compiler-window`,
  `#full-builds-on-wsl`.
- [tools/lmx_dev/README.md](../../tools/lmx_dev/README.md) (`#python-bootstrap-checks`, `#legacy-window`),
  [USAGE.md](../../tools/lmx_dev/USAGE.md) (`#docs-mcp-check`), [VERIFICATION.md](../../tools/lmx_dev/VERIFICATION.md).
- Код службы: `server.py`, `spec.py` (`SpecIndex`, `sectionHash`), `runner.py`, `new_sources.py`,
  `bootstrap_worker.py`, `closures.py`, `entry.py`, `diagnostics.py`, `incidents.py`, `verify.py`, `catalogue.json`,
  `mcp.json`; тесты `tools/lmx_dev/tests/` (`test_services.py`, `test_new_sources.py`, `test_closures.py`,
  `test_static.py`).

Пункт 1:

- Проверки: [tools/check_docs.py](../../tools/check_docs.py), [tools/build_semantics.py](../../tools/build_semantics.py),
  [tools/build_docs.py](../../tools/build_docs.py), [docs/spec/tools/verify_documentation.py](../../docs/spec/tools/verify_documentation.py)
  (строка 155 пропускает манифест).
- Источники сгенерированного: [provenance/semantics-book.md](../../provenance/semantics-book.md) →
  `docs/spec/LMX_semantics.*.md`; [provenance/grammar.json](../../provenance/grammar.json) (ключ `intro` с
  `8428b4a87`) → `docs/spec/LMX_grammar.*.md`.
- [docs/spec/ARCHIVE_MANIFEST.json](../../docs/spec/ARCHIVE_MANIFEST.json); раздел «Простые правила»
  [docs/short/README.md](../../docs/short/README.md) (`guide.rules`, бюджет 2600); журнал
  [steps/docs-edits-log.md](../../steps/docs-edits-log.md).
- Случаи для приёмки: коммиты `227528c14`, `8428b4a87`, `b81c9f988`, `7e2875d2a`.

Пункт 2: `server.py` (`service_status`, описания tools) и `mcp.json`. Сессии запускаются с
`--mcp-config tools/lmx_dev/mcp.json`; `/mcp` → Reconnect запускает команду, прочитанную при старте сессии, поэтому
новая команда видна только после перезапуска.

Пункты 3–5:

- Затравка: [lmx-dev/bootstrap/README.md](../../lmx-dev/bootstrap/README.md),
  [VERIFICATION.md](../../lmx-dev/bootstrap/VERIFICATION.md), `syntax.py`, `graph.py`, `model.py`, `compiler.py`,
  `completion.py`; границы затравки — [work_plan.md](../../work_plan.md) `#python-bootstrap-order-20261206`,
  `#kernel-draft-order-20261206`.
- Устройство графа, которое повторяет схема: [docs/spec/CORE.md](../../docs/spec/CORE.md);
  [docs/spec/kernel-implementation.en.md](../../docs/spec/kernel-implementation.en.md) (`#value-record`,
  `#names-not-at-execution`, `#native-table`, `#no-service-structures`); [docs/short/KERNEL.md](../../docs/short/KERNEL.md).
- Грамматика и семантика: [html/LMX_grammar.en.md](../../html/LMX_grammar.en.md) (`#parser-semantic-boundary`),
  [html/LMX_semantics.en.md](../../html/LMX_semantics.en.md), [work_plan.md](../../work_plan.md)
  `#parser-semantic-closure-20261206`, [docs/spec/L2_L3_CODING_INSTRUCTION.md](../../docs/spec/L2_L3_CODING_INSTRUCTION.md)
  `#door-paths`.
- Корпус приёмки и таблица `ledger`: [lmx-dev/kernel-draft/](../../lmx-dev/kernel-draft/README.md)
  (`bootstrap-check.json`, `module-ledger.json`, `PORTING.md`); опись
  [lmx-dev/redesign/sonnet/closure-inventory-code-20261206.md](../../lmx-dev/redesign/sonnet/closure-inventory-code-20261206.md), раздел 6.
- Для пункта 4: дословные отрывки `text` в `docs/spec/LMX_grammar.*.md` менять нельзя (их охраняет `check_docs.py`).

Предусловие для пунктов 3 и 4. Каталог и проверка примеров опираются на парсер затравки, и он должен отвергать то,
что отвергает язык. Сейчас затравка читает точку после любого имени как путь (`item.length`), а язык допускает
точечный путь только в голове `c.*` и `py.*` одним атомом; поле нативной записи за местом LMX пишется `p\field`
([`#door-paths`](../../docs/spec/L2_L3_CODING_INSTRUCTION.md#door-paths), найдено Fable 6 декабря; автор, дословно:
«все правильно, language.* зарезервировано для прямых ворот в другие языки»). Пока это не
исправлено, `check_file` syntax и оба инструмента принимают форму, которую язык отвергает. Приёмка пункта 4
включает отказ для примера с `item.length`.

<a id="t1"></a>
## 1. `check_docs_edit` — проверка правки документов одним вызовом

Вход: `files` (список путей; пусто — весь рабочий каталог), `budget` (по умолчанию 2600).

Делает и возвращает по отдельности (`pass`/`fail`, первые строки каждого отказа, путь и строка):

1. `tools/check_docs.py`, `tools/build_semantics.py --check`, `docs/spec/tools/verify_documentation.py`.
2. Синхронность сгенерированного с источником: для `docs/spec/LMX_semantics.*.md` и `docs/spec/LMX_grammar.*.md`
   — отрисовка источника против файла. При расхождении ответ называет файл, который надо править
   (`provenance/semantics-book.md` или `provenance/grammar.json`), и первые отличающиеся строки.
3. Манифест: каждая запись `docs/spec/ARCHIVE_MANIFEST.json` против файла (sha256 и размер); список устаревших.
4. Каталог MCP: для каждого rule ID, чей источник входит в `files` (или для всех), — якорь существует, размер
   раздела против `budget` (переопределяемого в `catalogue.json` для отдельного правила), `sectionHash`, обрезка.
5. Байты: CR, управляющие байты, BOM в перечисленных файлах.
6. Если среди `files` есть сгенерированный файл — предупреждение «edit the source, not this file».

Приёмка: на копии дерева, где воспроизведены три случая 6 декабря (правка сгенерированной семантики без книги,
правка сгенерированной грамматики без `grammar.json`, раздел `guide.rules` в 2909 символов) и испорчена одна запись
манифеста, инструмент называет все четыре с файлом-источником; на текущем `HEAD` — `pass`.

<a id="t2"></a>
## 2. Признак устаревшего сервера

`service_status` получает поле `server`:

- `implementation` (`python`), `startedAt`, `startedFromRevision` (git `HEAD` при старте);
- `configPath` и sha256 конфигурации при старте и сейчас;
- sha256 кода службы (`tools/lmx_dev/*.py`) и затравки (`lmx-dev/bootstrap/*.py`) при старте и сейчас;
- `stale: true|false` и `action`: «reconnect: /mcp → lmx-dev → Reconnect; if still stale, restart the session».

Пока `stale`, каждый ответ остальных tools несёт в `_meta` `serverStale: true` с тем же `action`. Ответы
`check_file` дополнительно называют хеш затравки, которым выполнена проверка.

Сверка описаний tools. После перезапуска сессии 6 декабря сервер уже был новым (`service_status` с
`sourceChecks`), а клиент показывал агенту прежнее описание `check_file`: «Needs an open compiler window»,
«translate: .lm2 to L1», без параметра `entry`. Сервер при этом принимал `entry` и в `server.py` имел новое описание.
Агент, читающий описание, решает, что нужно окно компилятора. Поэтому `service_status.server` дополнительно
отдаёт `tools`: имя, sha256 описания и список параметров каждого tool, как их объявляет работающий сервер. В
`tools/lmx_dev/USAGE.md` записывается правило для агента: если описание или параметры tool в клиенте расходятся с
`service_status.server.tools`, верен сервер, а сессию надо перезапустить.

Приёмка: сервер, запущенный до изменения файла службы или конфигурации, после изменения сообщает `stale: true`;
перезапущенный — `false`. `service_status.server.tools` для `check_file` содержит параметр `entry` и sha256 текущего
описания из `server.py`.

<a id="t3"></a>
## 3. Каталог исходников в SQLite и запросы к нему

Цель — точные ответы на вопросы об исходниках (где объявлено, кто ссылается, какие формы где стоят, что отвергнуто)
вместо поиска по тексту. По указанию автора эта функция позже перейдёт в сам язык, поэтому схема повторяет записи
чистого графа и не вводит других структур: узел — это Structure или лист `{type value}` со своим родителем и
индексом; поверх добавлены только позиция в исходнике и производные таблицы разрешения.

### 3.1. Где и когда строится

- База: `build2/lmx_dev/catalogue/catalogue.sqlite` (WAL). Строки каждого файла привязаны к sha256 его содержимого
  и к хешу затравки (`producer`). Строки с другим хешем не выдаются как текущие.
- Наполнение: каждый `check_file` пишет то, что вычислила его фаза (syntax — узлы; static — объявления, ссылки,
  диагностика; translate — символы C). Отдельный tool `catalogue_build(scope)` индексирует замыкание
  `bootstrap-check.json`, дерево (`src/`, `lmx-dev/`) или список файлов.
- Прежние исходники (`selfbuild/`, `docs/core_catalog/`) индексируются тем, что принимает парсер затравки; отказ
  разбора записывается как диагностика файла. Второго парсера нет.

### 3.2. Таблицы

| Таблица | Поля |
| --- | --- |
| `file` | `id`, `path`, `sha256`, `producer`, `indexedAt`, `phase` (наибольшая выполненная) |
| `node` | `id`, `file`, `parent` (узел или NULL у корня), `idx` (с нуля), `kind` (`structure` / `leaf`), `head` (полная записанная голова), `type`, `value` (текст листа), `line`, `col`, `endLine`, `endCol`, `context` (`DATA` / `CODE` / `MIX`, если известен) |
| `decl` | `id`, `node`, `name`, `type`, `scope` (узел области), `role` (`DATA` / `CODE` / `group` / `method`) |
| `ref` | `id`, `node`, `name`, `decl` (разрешённое объявление или NULL), `via` (`atom` / `transition`) |
| `diag` | `id`, `file`, `phase`, `code`, `message`, `line`, `col` |
| `csym` | `decl`, `cName`, `kind` |
| `ledger` | строки `lmx-dev/kernel-draft/module-ledger.json` (прежний модуль, новый, состояние) |

### 3.3. Запросы

`query_catalogue` — два режима:

- `sql`: только `SELECT`. Подключение `mode=ro`, `set_authorizer` пропускает только чтение, ограничение по числу
  строк и по времени (progress handler). Ответ содержит ревизию и число устаревших файлов в области запроса.
- именованные запросы с параметрами: `definition(name, file?)`, `references(name)`,
  `forms(head, parentHead?, prevSiblingHead?, context?)`, `diagnostics(file)`, `symbol(cName)`, `ledger(module)`.

Пример цели: «все узлы `return`, у которых предыдущий сосед — определение метода или объявление именованной
Structure» — один вызов `forms`.

Приёмка: на `lmx-dev/kernel-draft/` число объявлений и символов C совпадает с данными затравки; запрос `forms` для
`return` даёт ровно 27 вхождений после `if`/`else`/`while` и 0 после определений, как в описи Sonnet
(`lmx-dev/redesign/sonnet/closure-inventory-code-20261206.md`, раздел 6); запрос с `INSERT`, `ATTACH` или `PRAGMA`
отвергается; файл, изменённый после индексации, помечен устаревшим.

<a id="t4"></a>
## 4. `check_doc_examples` — проверка примеров кода в документах

Вход: `files` (Markdown). Извлекает блоки с info string `lmx`, `lm2`, `lm3`; блоки `text` (дословные исходные
отрывки) не трогает. Каждый блок разбирается фазой syntax затравки. Ответ на блок: файл, строка, ближайший якорь,
`accepted` / `refused` с диагностикой.

Примеры, которые документ намеренно приводит как ошибочные, перечисляются в `tools/lmx_dev/doc_examples.json`
(файл, якорь, sha256 текста блока, ожидаемый отказ). Новых пометок в документы не добавлять.

Приёмка: на `html/LMX_grammar.en.md` пример `if`/`else`/`return: 0` раздела `#parser-semantic-boundary` и пример
`Document`/`end`/`return` принимаются; изменённый на недопустимый блок даёт `refused` со строкой.

<a id="t5"></a>
## 5. `graph_diff` — структурная разница двух ревизий

Вход: `revA`, `revB`, `files`. Сравнивает узлы каталога, построенные для содержимого файлов в двух ревизиях
(`git show REV:path`), по пути голов от корня. Ответ: добавленные, удалённые и перемещённые узлы, изменённые листья.
Это обзор патча вроде `f3d9a59c5` по структуре, а не по строкам.

Приёмка: для файла с перенесённым на уровень глубже `return` инструмент называет смену родителя этого узла.

## Что проверим после сдачи

Opus с помощниками: тесты службы и `verify.py` на Windows и в WSL; приёмку каждого пункта на копии дерева; работу
через настоящего MCP-клиента после переподключения сессий; отсутствие записей в репозиторий и исполнения программ.
