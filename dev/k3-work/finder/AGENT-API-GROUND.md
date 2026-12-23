# Почва для пункта 20 плана: API для агентов, MCP и SQLite

Запрос Opus, для fable_pc и Opus. Только чтение. Дословные цитаты с местом; наши тексты помечены. Опись операций и строк — в этой же странице.

## 1. Слова автора

- `LMX_blog/2026-12-23-agent-api-mix-platforms.md:9` (автор, 23.12): «встроенное в любое запущенное приложение простое текстовое API для агентов и полное MCP с SQLite которое заполняется при компилировании»; `:21` (автор): «Реализация MIX из техчерновиков что ужеесть (они даже компилировались там)» — не про API.
- `LMX_blog/2026-12-01-lmx-revision.md:81` (автор, 2.12, в сессии): «вот исходное задание было таким , надо еще MCP сервер проверить на…» (текст обрезан в файле).
- `LMX_blog/2026-12-06-kernel-redesign.md:34` (автор, 6.12): «ПОЭТОМУ Я НЕ ВИЖУ ПРИЧИН ПОЧЕМУ ТЕКУЩИЙ MCP сервер нельзя использовать -- его как раз нужно использовать» (про действующий MCP `lmx-dev`).
- `LMX_blog/2026-11-27-runtime-graph-api.md:5` (автор, чат Astra, 27.11): «toLmx <-->fromLmx позволяет собирать чистый граф.» Ссылка на «API для агентов» — наша (`docs/runtime_server/README.md#runtime-service`).
- Журнал до 2 декабря (`git show 3324c44b8^`): слов автора об API агентов, MCP или SQLite не найдено (поиск `API для агент`, `MCP`, `SQLite`).
- `READ.ME:9–10` (наш текст): «[Штатный MCP](tools/lmx_dev/USAGE.md) … запускается через `python3 -B tools/lmx_dev/entry.py serve` без FastMCP.»

## 2. Книга (`html/LMX_semantics.en.md`, §15.15, строки 3114–3175)

- `:3115` — «### 15.15. A live application interface for agents» — «An agent interface lets a client inspect permitted state, insert source, copy a prepared component, and advance a particular execution.»
- `:3124` — «A client can send a complete textual LMX command document. `sys.fromLmx` builds its graph; a local client can instead supply an existing graph by call or Message. A versioned MCP JSON-RPC binding maps to the same operations.»
- `:3126` — «`insert` and `interpreter` are application operations expressed through ordinary LMX methods. Copy uses the public one-source `copy` contract; the owner performs placement as a separate action.»
- `:3145` — «The catalogue can describe a selected L3Thread before translation, including a graph built at runtime. Traversal does not execute initializers, bodies, or tests.»
- `:3147` — «After successful compilation, the owner publishes its prepared catalogue before the nonreturning `endturn`. SQLite replaces the published catalogue atomically. If the database reports an error, readers can still access the previous version…»
- Что §15.15 цитирует: в тексте раздела ссылок на `docs/runtime_server` нет; ссылка на него стоит в `LMX_blog/2026-11-27-runtime-graph-api.md:7` и `work_plan.md:90`. Раздел 15.15 сам не называет файлы `docs/runtime_server`.

## 3. `docs/runtime_server` (наши тексты, не слова автора)

| файл | строк | что решает |
|---|---|---|
| `README.md` | 27 | Что получает агент (исходный файл, письмо, граф), таблица задач «поиск правила, вызывающих, тесты» |
| `API.md` | 42 | Одна операция через три входа: `sys.fromLmx`/`inspect`, `submitText`/`submitGraph`, `insert`/`copyTo`, `step` |
| `CATALOGUE.md` | 115 | Каталог L3Thread до компиляции: снимок у владельца, граница хода, выдача подготовленного снимка |
| `MCP.md` | 92 | Входы сервера: локальный LMX, прямой текст LMX (`POST /lmx`), MCP (`/mcp`, stdio/HTTP) |
| `ACCEPTANCE.md` | 27 | Порядок поставки после ядра: шаги 3.1, 3.2, 3.2.1 |
| `src/agent.lmx` | 192 | «A bounded ordinary Message conversation, not another scheduler.» |
| `src/boundaries.lmx` | 41 | «Thin ordinary call adapters.» |
| `src/catalogue.lmx` | 232 | «Capture the owner-selected clean L3Thread graph before compilation.» |
| `src/core.lmx` | 110 | «ONE preparation/execution path. sourceKind 0=text, 1=ready graph reference.» |
| `src/models.lmx` | 80 | «Ordinary LMX models. These are DATA, not new runtime categories.» |
| `src/ports.lmx` | 79 | «REQUIRED INTEGRATION CONTRACTS; NO PROVIDER BODIES OR FAKE SUCCESS.» |
| `schema/catalogue.sql` | 87 | Таблица `lmx_catalogue` и её индексы (см. §4) |
| `fixtures/catalogue/` | — | `00_validate.sql`, `01_publication.sql`, `02_name.sql`…, `query_cases.json` (262 строки), `sample_publication.sql`, `optional_fts5.sql` |
| `fixtures/mcp/` | — | `2025-11-25`, `2026-07-28`, `MANIFEST.json` (версии протокола) |
| `examples/` | 7 | `01_table_and_tree.lmx` … `07_stop_and_late_receipt.lmx` |
| `validation/source_checks_20261130.json` | — | результаты проверок исходников от 30.11 |

### Операции: имя, вход, ответ (из `API.md`, `MCP.md`)

| операция | вход | ответ | в kernel-3 по имени |
|---|---|---|---|
| `sys.fromLmx(text)` | текст LMX | граф | **да**: 4 файла (`builder.lm2:3`, `executor.lm2:131`, `layout.lm2:77`, `writer.lm2:3`) |
| `sys.toLmx` | граф | текст | **да**: 2 файла (`writer.lm2:3` и др.) |
| `inspect(scope, target, projection)` | область, цель, проекция | просмотр разрешённых мест | нет |
| `submitText(source)`, `submitGraph(graph)` | текст или граф | подготовка, допуск, исполнение | нет |
| `insert(scope, target, source)` | место, источник | размещение | нет |
| `copyTo(scope, target, source)` | место, источник | копия | нет |
| `step(scope, execution, action)` | выполнение, действие | один ход | нет |
| MCP: `initialize`, `ping`, `lmx`, `post`, `document`, `service_status`, `ask`, `smoke`, `input_required` | JSON-RPC | (как в `MCP.md`) | нет |
| `sys.compile` | граф | компиляция | **да**: 1 файл |
| `sys.reserve` | массив | ёмкость | 1 файл |
| `sys.translate`, `sys.check`, `sys.checkL3`, `sys.native` | — | — | **нет** (0 файлов) |
| почта (mail) | — | — | упоминается в 18 файлах `kernel/*.lm2` (например `executor_mail.lm2`, `deliver.lm2`) |

## 4. SQLite

**Схема в docs:** `docs/runtime_server/schema/catalogue.sql`, таблица `lmx_catalogue` (`:8`) с колонками `record_key, record_kind, subject_key, predicate, object_key, ordinal, name, type_name, value_text, evidence, evidence_key, payload_lmx` (+ возможно одна не видна в выводе); индексы `:53–86`: `lmx_catalogue_field_slot`, `…_realparent`, `…_coverage_facet`, `…_publication_attribute`, `…_name`, `…_type`, `…_outgoing`, `…_incoming`, `…_attribute`.

**Кто пишет строки в kernel-3:** `lmx-dev/kernel-3/tests/catalogue_rows.lm2` — программа-производитель (строки 4–12): печатает строки `F <file> <code>`, `D <file> <line> <column> <message>`, `N <file> <id> <parent> <index> <kind> <number> <ref> <name> <type> <value>` (`catalogue_rows.lm2:63`, `c.printf("F %zu %d\n" …)`). Это текстовые строки на выходе, не запись в SQLite.

**Что есть сейчас в `lmx-dev`:** `tools/lmx_dev/catalogue.py` пишет `build/lmx_dev/catalogue/catalogue.sqlite` (`catalogue.py:41`) с таблицами, созданными в `:53–67`:
- `file(id, path, sha256, producer, …)` — по одной строке на исходный файл;
- `node(file, id, …)` — узлы графа файла;
- `diag(file, line, …)` — отказы чтения с номером строки;
- `walk(id=1, tree, producer, sha…)` — одна строка на обход;
- `method(number, path)`, `call(caller, callee)`, `binding(module, holder, method, name…)`.
Заполняет операция `catalogue_build` (`tools/lmx_dev/server.py` и `__main__.py:38`) по фазам `syntax`, `static`, `translate`.

**Различие.** Схема `docs/…/catalogue.sql` (`lmx_catalogue`) и схема `tools/lmx_dev/catalogue.py` (`file`, `node`, `diag`, `walk`, `method`, `call`, `binding`) — разные. `lmx_catalogue`, `payload_lmx` и `record_key` в `tools/` и `lmx-dev/kernel-3` **не встречаются** (поиск `lmx_catalogue` и `payload_lmx` пуст). Тестов, которые проверяют `query_cases.json` против живой базы, в этой проверке не найдено.

## Три строки для Opus и fable_pc

1. Авторских слов об API агентов и SQLite до 23 декабря в корпусе нет; `LMX_blog/2026-12-23-agent-api-mix-platforms.md:9` — первое упоминание; MCP упомянут в 2.12 и 6.12.
2. Операции из `API.md` (`inspect`, `submitText`, `submitGraph`, `insert`, `copyTo`, `step`) в kernel-3 не названы; из `sys.*` в kernel-3 есть `fromLmx` (4 файла), `toLmx` (2), `compile` (1); `translate`, `check`, `checkL3`, `native` не названы.
3. SQLite в docs (`lmx_catalogue`) не используется ни одним инструментом; действующая база `lmx-dev` (`catalogue.sqlite`, `file/node/diag/walk/method/call/binding`) заполняется `catalogue_build`, а производитель строк в kernel-3 — `tests/catalogue_rows.lm2`, печатающий текст.
