# Факты о каталоге приложения (для страницы пункта 20)

Для mac: поиск без правок кода и тестов. Все ссылки — `файл:строка` на момент 25 декабря 2026 года.

## 1. Слова автора о базе, которую заполняет компиляция

- `LMX_blog/2026-12-23-agent-api-mix-platforms.md:9` — поручение автора в сеансе Opus, дословно: «полное MCP с SQLite которое заполняется при компилировании». Это первое, что он просит включить в план (пункт 1 поручения).
- `LMX_blog/2026-12-23-sljit-beside-mcp.md:8` — ответ автора на вопрос Opus, нужно ли полное MCP с SQLite в каждом приложении или только там, где компилируют, дословно: «у нас компиляция это часть ядра».
- `LMX_blog/2026-12-23-sljit-beside-mcp.md:11` — итог, которым опирается план: компилировать умеет каждое приложение с ядром, поэтому MCP с SQLite встраивается в него же.
- `work_plan.md:90` — пункт 20 плана: «база заполняется при компилировании». Тут же ссылки на книгу 15.15, на `docs/runtime_server` и на `docs/runtime_server/native/README.md`.
- `dev/k3-actors/fable/AGENT-API-20261223.md:80–84` (раздел 4): «Что даёт компиляция — таблица, обычные данные LMX: файлы, узлы, отказы и то, что знает обход: методы, вызовы, связывания». Публикация владельцем — до `endturn` (книга 15.15.2). Рабочие таблицы: `file`, `node`, `diag`, `walk`, `method`, `call`, `binding`.
- `dev/k3-actors/fable/AGENT-API-20261223.md:84–86` — старая `lmx_catalogue` ноября «не используется ничем»; её `query_cases.json` предлагается прогнать как вопросы к рабочим таблицам.

Слова автора в блоге не называют таблиц по именам. Имена таблиц — выбор агентов (fable), не автора.

## 2. Что по договору должно лежать в каталоге

`docs/runtime_server/CATALOGUE.md` и `docs/runtime_server/schema/`.

- Договор описывает **семьи фактов**, а не таблицы `file`, `method`, `call`, `binding`. Таблица семей: `CATALOGUE.md:18–23` — топология и значения, имена и определения, вызовы и зависимости, тесты, документы и native. Для каждой семьи задан вид доказательства (`evidence`): `graph-observed`, `written`, `resolved-for-this-compilation`, `runtime-observed`, `dynamic-unresolved`, `not-analysed`.
- Публикация заявляет область и полноту **по каждой** группе фактов: `CATALOGUE.md:25`.
- Одна активная проекция на владельца; таблица хранит строки `snapshot/node/field/relation/attribute/text/coverage`; ключ вхождения — пара «узел, ordinal»: `CATALOGUE.md:44`.
- Публикация: `finishPrepared` даёт частный кандидат; `stagePublication` ставит его в очередь владельца; владелец публикует **до** невозвращающего `endturn`: `CATALOGUE.md:46`, `CATALOGUE.md:87–92`.
- Вход явной компиляции — `compile-input`, до проверок и lowering: `CATALOGUE.md:79–81`.
- Схема `schema/`: в папке один файл, `docs/runtime_server/schema/catalogue.sql`, версия **0.1 от 27 ноября 2026 года** (`catalogue.sql:1`). Одна таблица `lmx_catalogue` (`catalogue.sql:8–50`), record_kind как в договоре (`catalogue.sql:10–11`), индексы `catalogue.sql:53–87`. Таблиц `file`, `method`, `call`, `binding` в схеме нет.
- Договор говорит, что **новая** схема будет хранить версии снимков, активную версию, точные исходные байты и отдельные поисковые таблицы, и что v0.1 не мигрируется: `CATALOGUE.md:72–74`. Такой новой схемы в `schema/` сейчас нет.

**Расхождение:** договор задаёт одну таблицу `lmx_catalogue` (семьи фактов), а рабочая сборка (см. раздел 3) пишет другой набор таблиц (`file`, `node`, `diag`, `walk`, `method`, `call`, `binding`, …). Ни одна из них не описана в `CATALOGUE.md`.

## 3. Кто пишет базу сейчас

Цепочка `docs/runtime_server/native/build.sh`:

1. `build.sh:13–14` — `BUILD_CATALOGUE=1` и вызов `docs/com.mtk.map/http/app/check/build.sh`.
   - `docs/com.mtk.map/http/app/check/build.sh:24–26` — при `BUILD_CATALOGUE=1` в рецепт добавляется строка `catalogue: "lmx.rows"` (после `product:`).
   - Инструмент (`kernel/recipe.lm2` → `kernel/tool.lm2:699–720`) при этой строке пишет `lmx.rows` рядом с продуктом. Заголовок формата: `lmx-dev/kernel-3/kernel/catalogue.lm2:3–17`.
2. `build.sh:17` — `python3 -B docs/com.mtk.map/validation/temporary/commander_rows.py "$2"` (помечено TEMPORARY, см. его docstring, строки 1–6). Вызывает `tools/lmx_dev/catalogue.py`:
   - `commander_rows.py:39–43` — `rows_beside` читает `lmx.rows`, `build_application` строит приватную базу `lmx` (в `$2`, см. `catalogue.py:769–774`, `beside_database`).
   - Таблицы приватной базы создаются в `tools/lmx_dev/catalogue.py:62–85` (SCHEMA).
   - `commander_rows.py:47–74` — публичная проекция в `$2/build.sqlite`: таблицы `file`, `walk`, `walk_source`, `walk_listing`, `walk_recipe`, `node` (только корни модулей), `method`, `call`, `binding`, с фильтрами по корням и по именам.
3. `build.sh:18` — `sh docs/com.mtk.map/validation/temporary/commander_catalogue.sh "$1" "$2"` (тоже TEMPORARY):
   - собирает программу `catalogue/publish.lm2` с SQLite (`commander_catalogue.sh:8–10`);
   - копирует на вход `keys.lmx`, `catalogue/publication.sql`, `schema/catalogue.sql` и `fixtures/catalogue/queries/00_validate.sql` (`commander_catalogue.sh:12–15`);
   - запускает `./product/lmx`, результат `keys.sqlite` переносит в `$2` (`commander_catalogue.sh:18–19`).
   - Публикатор пишет **фиксированный** документ `Commander.keys`: одна строка `snapshot`, узел `document`, атрибуты `basis=compile-input`, покрытие `partial/unavailable/not-applicable` (`catalogue/publication.sql:1–17`). Это не результат компиляции приложения.
4. `build.sh:19` — копирует `keys.lmx`, `endpoint.md`, `session.md` и `src/text_api.lmx` в `$2`.

### Какой факт из какого источника

| Таблица | Кто пишет | Из какого источника | Где |
|---|---|---|---|
| `file` (path, hash, length, code, nodes) | `catalogue.py` build_rows | строки `S` и `F` из `lmx.rows` | `catalogue.py:863–865` |
| `node` | build_rows | строки `N` | `catalogue.py:865` |
| `diag` (line, col, message) | build_rows | строки `D` | `catalogue.py:866` |
| `walk` (tree, hash, entries, outcome, errors, unwritten, unknown) | build_rows | строка `R` и `E` | `catalogue.py:869` |
| `walk_source` | build_rows | строки `S` (только у прочтённых файлов обхода) | `catalogue.py:871` |
| `walk_listing`, `walk_recipe` | build_rows | листинг дерева и строка рецепта | `catalogue.py:872, 875` |
| `method` (number, path) | build_rows | строки `Q` | `catalogue.py:876` |
| `call` (caller, callee) | build_rows | строки `C` | `catalogue.py:877` |
| `binding` (module, holder, method, name, level, idx) | build_rows | строки `B|…` | `catalogue.py:878` |
| `kernel_call` | build_rows | строки `T` | `catalogue.py:879` |
| `build.sqlite` (публичный) | commander_rows.py | подмножество тех же таблиц, без диагностик и литералов | `commander_rows.py:47–79` |
| `keys.sqlite` (`lmx_catalogue`) | publish.lm2 + publication.sql | фиксированный текст, не компиляция | `publish.lm2:115`, `catalogue/publication.sql:1–17` |

Документация приложения обращается к этим файлам так: `docs/runtime_server/TEXT_API.md:51` — `/agent/catalogue` отдаёт `keys.sqlite` (схема `lmx_catalogue`); `TEXT_API.md:52` — `/agent/build` отдаёт `build.sqlite`. Сервер отдаёт их как файлы: `docs/com.mtk.map/lmx_commander/examples/agent.lm2:15–17`.

## 4. Что не сходится с планом и договором (факты, без оценки)

- **Записи при компиляции нет.** В `docs/runtime_server/native/*.lm2` и `docs/runtime_server/src/*` поиск по `catalog`/`sqlite` не находит ни вызова публикации (`finishPrepared`, `stagePublication`), ни записи в `lmx_catalogue`. Компиляция владельца в native/ не связана с базой. Запись делает только сборка через оба временных скрипта (раздел 3).
- **`build.sh` сам говорит, что это разовый импорт:** `native/README.md:31` — «Один раз при сборке импортёр на Python переносит открытые сведения о методах из `lmx.rows` в `build.sqlite`».
- **Две базы, две схемы.** `build.sqlite` — рабочие таблицы (`tools/lmx_dev/catalogue.py`). `keys.sqlite` — v0.1 `lmx_catalogue`. Договор говорит только о втором.
- **Схема «новой версии» в `schema/` отсутствует** (`CATALOGUE.md:72–74`).
- **Публикация владельца до `endturn`** по договору (`CATALOGUE.md:46`) не реализована в native/ (см. первый пункт этого раздела).
