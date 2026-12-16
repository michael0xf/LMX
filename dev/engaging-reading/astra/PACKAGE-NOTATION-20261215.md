# Пакетная запись в документации и примерах — 15 декабря 2026

Основа проверки: `886b99ea1338345209dc5ad2df144b2599fab2a7`, ветка `main`.
Работа подготовлена как patch; commit, push и native build не выполнялись.

## Принятое правило

У всех пакетов ядра первое поле отделяется **одной точкой**. Следующие шаги
внутри пакета сохраняют обратную косую черту. Пакет импортируется как
`import: math.*`. Реальное имя библиотеки в каталоге — `cephes`.

По последнему прямому уточнению автора запись `library.member` с одной точкой
принимается при **любой** основе-идентификаторе, в том числе пользовательской
или пока неизвестной. Допустимы также `library.member\child` и
`import: library.*`. Известность имени не является условием лексического
разбора; существование и роль имени устанавливаются при разрешении ссылки.

| Исходная опубликованная запись | Текущая запись |
| --- | --- |
| `math\cephes\sqrt` | `math.cephes\sqrt` |
| `math\sqrt` | `math.sqrt` |
| `sys\c\layout` | `sys.c\layout` |
| `crypto\monocypher\crypto_aead_lock` | `crypto.monocypher\crypto_aead_lock` |
| `db\sql\sqlite3\sqlite3_open` | `db.sql\sqlite3\sqlite3_open` |
| `call\->` в таблице опубликованных методов | `call.->` |
| Открытие математического пакета через `copy: math` | `import: math.*` |

Норма закреплена в `lmx-dev/redesign/astra/01-LMX-rules.ru.md#repair-paths`,
в канонических `provenance/grammar.json` и `provenance/semantics-book.md`,
в самостоятельной читательской редакции грамматики и семантики, краткой
грамматике, текущей инструкции L2/L3 и справке каталога.

## Подтверждённые корни для миграции примеров

`docs/core_catalog/package_plan.lmx` задаёт 181 C-компонент, 245 правил
размещения и 99 расположений в 26 верхних пакетах. Опись существующих
LMX-методов добавляет `call`, `graph`, `maybe`, `message`, `pattern`, `result`.
Текущие языковые правила также называют `sys`, `c`, `py`.

Эти 35 имён — inventory аккуратного преобразования существующих примеров,
**не whitelist грамматики или лексера**. Formatter сохраняет его, чтобы не
принимать каждый локальный структурный путь за пакет. Произвольная основа
`library` не обязана входить в этот список для разбора `library.member`.

Подтверждённый набор в `tools/package_notation.py` относительно каталога:

```text
archive astro audio c call code control crypto db document fs geo graph hash
image io math maybe message ml net number orbit os pattern py random result
sensor seq sys tensor text ui video
```

`package_path()` форматирует один известный путь каталога; `source_path()`
возвращает публичную запись к координате дерева исходника. `package_type()`
форматирует выбранный TYPE. `package_code(..., local_roots=())` обслуживает
контекстные примеры, сохраняет строки, точные имена, комментарии и явно
перечисленные локальные корни. Старая wildcard-форма `math\*` также
преобразуется в `math.*`. Совпадение имени само по себе не доказывает пакет.

Для подписей компактной справки используется точный набор путей из
`core/inventory.json` и заголовков групп. Замена не применяется ко всем словам
или структурным путям текста. Имена и маршруты остаются связанными с прежними
API identity, файлами и строками исходных объявлений.

## Канонические примеры

Числа ниже сравнивают авторские входы с указанным HEAD; общие generated pages
интегрирует ведущий агент отдельно.

| Вход | Изменённые единицы | Изменённые строки |
| --- | ---: | ---: |
| `docs/core_catalog/examples/*.lm3` | 225 файлов | 1 458 |
| `docs/spec/examples/sequences/map_many.lm3` | 1 файл | 2 |
| `docs/core_catalog/signatures/examples/*.lm2` | 2 файла | 9 |
| `help/library_examples.json` | 181 фрагмент | 356 строк кода |
| `help/group_examples.json` | 1 670 фрагментов | 2 242 строки кода |

У всех 228 перечисленных отдельных LMX-файлов сохранено количество строк.
Вызовы, типы, данные, аргументы и алгоритмы сохранены. Переименование файлов,
IDs сценариев и исходных API не выполнялось. Полные примеры продолжают
указывать прежние `include: "../bindings/..."`: это загрузка исходников
примера, а не запись языкового импорта пакета.

Видимая проза `library_examples.json`, `group_examples.json` и
`usage_conditions.json` проверена отдельно: старых пакетных ссылок в ней
не найдено. В канонических кодовых входах не найдено native package paths
с несколькими точками после основы. Формы внешних дверей C/Python сохраняют
свой договор.

## Намеренно сохранённые структурные пути

| Место | Сохранённая запись и причина |
| --- | --- |
| Учебная структура `math` в грамматике, семантике, L2/L3 и generic-описаниях | `math\T`, `math\(choose(T))\sqrt`: локальная структура и вычисляемый переход, не пакет |
| `more_science_linear_neuron.lm3`, `more_science_two_stage_sigmoid.lm3` | `net\...`: явно объявленные данные сети |
| `more_data_klib_string.lm3`, `more_data_stc_string_view.lm3` | `text\...`: локальное строковое значение |
| `more_science_square_gradient.lm3` | `graph\...`: локальный граф вычисления |
| `more_systems_jpeg_blocks.lm3` | `TjpgNative\Transfer: io` объявляет локальный `io`; сохранены `io\offset` и `io\pixels` |
| Примеры DAO, transaction script, query object, outbox/inbox | `db\scalar`, `db\atomic`, `db\query`, `db\tryInsert` и остальные поля переданного DB-объекта |
| Примеры reactor/proactor | `io\readReady`, `io\unregister`, `io\submitRead`: переданный сервис примера |
| Примеры mediator, multiton, monad, trampoline, array expressions и сравнения | `control\enabled`, `c\value`, `result\...`, `code\...`: данные собственного примера |
| Regex-алгоритмы | `text\units`, `text\byteOffsets`, `text\source`: локальная подготовленная строка |
| Координаты объявлений и библиотеки в binding/source indexes | Physical paths сохраняют `\`; публичная подпись форматируется отдельно |

Независимый read-only review нашёл два ошибочных первичных преобразования:
`math\T` в инструкции и локальные поля `io` в JPEG-примере. Оба исправлены.
Повторная проверка всех 226 изменённых `.lm3` и 1 851 JSON-фрагмента других
совпадений локальных корней не обнаружила; отдельно проверены групповые
объявления `TYPE: name`, строки и сохранение числа строк.

## Исторические материалы

Не переписывались `lmx-dev/old/`, авторские журналы `LMX_blog/`, сохранённые
`provenance/semantics-sources/` и буквальные source excerpts грамматики.
Датированные ревизии, review-отчёты, прежние build receipts и измерения
добавлений C-каталога сохраняют написания своего снимка. Это включает
`docs/core_catalog/REPAIR_2026-12-14.ru.md`, исторический этап из
`additions/OVERVIEW.ru.md` и его отчёты покрытия/измерений.

`design/README.md` и активные summaries parser/translator ссылаются на новую
норму. Противоречащая заметка ASTRA-DOT от 13 декабря явно отмечена как
историческая; её старые пробы не объявлены приёмкой нового написания.
Исторические mailbox-записи `from_*`/`to_*`, часть 2 `work_plan.md` и checklist
прежнего плана сохраняют источник и время своих утверждений.

## Генераторы и сохранность свидетельств

Общий formatter подключён к `method_help.py`, `worked_examples.py`,
`build_library_help.py`, `build_c_catalog.py`, `rebuild_core.py`,
`build_signatures.py` и пакетным частям `tools/build_site_index.py`.
Соответствующие checkers принимают публичный dot-path, сверяя тот же
физический DATA исходного индекса. `build_method_help.py` записывает hash
formatter в свои входы.

Существующие native adapter bodies, placement plan, physical binding paths,
нативные договоры и C-реализации этим изменением не переписываются.
Публичный `path` core inventory меняется; `target`, `operandTarget`, source
file/line/hash продолжают обозначать прежние исходники.

Для signatures обычный генератор форматирует внешние ссылки `Facades` и
`Native`. Узкий режим `--refresh-package-notation` меняет только RHS `::`,
точно совпадающий с `data_path` binding index. Он сохраняет callback bodies,
source evidence и физические координаты. Read-only preflight нашёл
65 414 таких ссылок в 181 файле; фактические before/after hashes записывает
отдельный scoped report ведущего агента. Этот режим не переиздаёт старые
receipts как новый runtime PASS.

В `help/library_topics.json` обновлена ровно одна ссылка evidence на
`GROUPED_ADAPTERS.ru.md`. До изменения её hash проверен против исходных
байтов HEAD. В документе проверены только пакетные написания и замена
открытия математического пакета на `import: math.*`. Другие свидетельства
не переосвидетельствованы. См. `package-notation-evidence-20261215.json`.

## Порядок интеграции

Ведущий агент выполняет общую генерацию после заморозки входов.

1. Обеспечить доступность retained `third_party` sources и проверить их hashes.
   Первоначальная read-only проверка companion help остановилась на отсутствующем
   sparse input `SOURCES.json`; это не свидетельство изменения C-источника.
2. `python3 -B tools/build_docs.py` и `python3 -B tools/build_semantics.py`.
   Reader books `html/LMX_*.md` имеют самостоятельную прозу, их не копируют из spec.
3. `python3 -B docs/core_catalog/tools/rebuild_core.py --project .`.
4. `python3 -B docs/core_catalog/tools/build_library_help.py` после reviewed evidence refresh.
5. `python3 -B docs/core_catalog/tools/build_c_catalog.py --catalog-root docs/core_catalog --regenerate-projections`.
   `CATALOG_FORMAT.ru.md` отдельно записывается из `build_c_catalog.FORMAT_RU`:
   этот constant штатно используется initial import, а не указанным режимом projections.
6. `python3 -B docs/core_catalog/tools/build_signatures.py --catalog-root docs/core_catalog --project-root . --refresh-package-notation --report dev/engaging-reading/astra/signature-package-projection-20261215.json`.
   Повтор с `--verify` и отдельным report проверяет отсутствие новых substitutions.
7. `python3 -B docs/core_catalog/tools/build_method_help.py --generate`.
8. `python3 -B tools/build_site_index.py --refresh-adapter-help`.
9. Штатная reading projection, затем source/search indexes, sitemap и строгие проверки.
   `ARCHIVE_MANIFEST.json` обновляется только для действительно изменённых document entries
   после проверки старого pin против HEAD; это выполняет ведущий агент.

Если retained implementation index требует нового построения после проверки
наличия и целостности sources, штатный `build_method_help.py --generate`
восстанавливает этот индекс. Проверку hashes не обходят.

## Выполненные проверки

- 70 focused unit tests: package formatting, method-help rendering/type checks,
  worked examples, core inventory, bilingual help, companion native types и
  точная signature projection. Все прошли после обновления core public path.
- `git diff --check` по принадлежащим задаче inputs — без замечаний.
- MCP stdio вернул обновлённый `syntax.service_paths` из текущего файла;
  текст и hash совпали с байтами секции. SHA-256:
  `a488f434714cec2c80069b87dd52268dfc2a8a985c1d32326e5b821371aa4faa`.
  Compiler window закрыт, programsExecuted=false.
  См. `package-notation-mcp-20261215.json`.
- Независимый review проверил коллизии локальных корней и сохранение строк
  всех изменённых `.lm3`/JSON examples.

Source/parser проверки не доказывают semantic admission, native linkage или
выполнение LMX. Финальные generation/reading/site checks принадлежат общему
integration report ведущего агента.
