# SQLite-каталог предоставленного LMX

**Прототип от 29 ноября 2026.** Здесь есть библиотека-черновик на LMX,
реализованный C99-адаптер SQLite и запускаемый инструмент, который создаёт
файл базы данных из текущего `docs/core_catalog`. Это три явно различающихся
области проверки: выполнение LMX в production-ядре пока **NOT_RUN**;
native-переход SQLite проверяется настоящей сборкой; host-инструмент действительно
читает канонические LMX-данные каталога и записывает SQLite.

## Запуск на подготовленных адаптерах

Из корня `LMX`:

```sh
python3 docs/core_catalog/sqlite_catalog/tools/build_catalog_db.py \
  --catalog-root docs/core_catalog \
  --db /path/to/lmx-adapters.sqlite \
  --table adapters \
  --report /path/to/lmx-adapters-report.json
```

Нужен Python 3.9+ с модулем `sqlite3` и SQLite 3.37+; этот нижний предел
задан профилем прототипа и проверяется при подключении. Сетевых запросов, установки пакетов и
выполнения предоставленного LMX здесь нет. Импортёр использует уже существующие
`NativeReader`, `read_component` и `read_source_coverage` из
[`build_c_catalog.py`](../tools/build_c_catalog.py), а для новых типизированных
планов — `iterate_adapter_plans` из
[`build_adapter_drafts.py`](../tools/build_adapter_drafts.py). Это reader
ограниченного **генерируемого DATA-формата**, а не ещё один парсер языка.

В базу поступают все записи C API, параметры, исходные сигнатуры и варианты,
компоненты, заголовки, назначения пакетов, типизированные планы и их ABI-модели.
Полный JSON каждого декодированного entry сохраняется как проверяемая
поисковая проекция. Планы хранятся без потерь раздельно: общая metadata, параметры
и дедуплицированные ABI-дескрипторы; каждый план восстанавливается и сравнивается
с первичным во время импорта. Дополнительные поля не отбрасываются. Первичными остаются
LMX-файлы. **Все `.lmx`, `.lm3` и `.lm2` внутри переданного корня сохраняются
побайтно в BLOB**, включая тела адаптеров, общие типы и этот прототип.
Привязка файла к содержимому хранится отдельно от самого BLOB; одинаковое
содержимое нескольких снимков не размножается.

Импортёр дважды проверяет, что набор исходников и их содержимое не изменились
между началом наблюдения и commit. Поэтому его следует запускать после
завершения генерации адаптеров. При изменении входа он отменяет новый снимок.
`--component base:sqlite3` сужает **поисковую проекцию**, но по-прежнему сохраняет
все исходники выбранного `--catalog-root`; фильтр явно записывается в coverage.
`--without-plans` — только явный режим для старого каталога без новых планов.
Обычный запуск требует полное совпадение идентичностей и числа планов/entries,
а также отдельное совпадение числа callable.

Проверить результат и найти функции:

```sh
python3 docs/core_catalog/sqlite_catalog/tools/inspect_catalog_db.py \
  --db /path/to/lmx-adapters.sqlite --table adapters --symbol sqlite3_prepare

python3 docs/core_catalog/sqlite_catalog/tools/inspect_catalog_db.py \
  --db /path/to/lmx-adapters.sqlite --table adapters \
  --verify-against docs/core_catalog

python3 docs/core_catalog/sqlite_catalog/tools/inspect_catalog_db.py \
  --db /path/to/lmx-adapters.sqlite --table adapters \
  --export-sources /path/to/empty-directory
```

Последняя команда восстанавливает именно сохранённые байты исходников.
Директория назначения должна быть пустой, принадлежать вызывающему и не
изменяться параллельно другим процессом. Абсолютные пути, Windows drive paths,
NUL, `..`, обратные косые черты и обнаруженные symlinks запрещены; проверки
переносимого Python не объявляются защитой от конкурентной подмены каталогов.
Поиск и экспорт читают один
SQLite snapshot, поэтому переключение `active` другим процессом не смешивает
две редакции. `--snapshot` позволяет выбрать сохранённую прежнюю редакцию.

## API библиотеки на LMX

Исходники загружаются как обычные LMX Structures в таком порядке:

1. [`types/common_models.lmx`](../types/common_models.lmx).
2. [`runtime_server/src/models.lmx`](../../runtime_server/src/models.lmx),
   [`ports.lmx`](../../runtime_server/src/ports.lmx),
   [`catalogue.lmx`](../../runtime_server/src/catalogue.lmx).
3. [`src/models.lmx`](src/models.lmx).
4. [`src/native.lm2`](src/native.lm2).
5. [`src/catalogue.lm2`](src/catalogue.lm2).
6. [`examples/catalogue_adapters.lm2`](examples/catalogue_adapters.lm2).

| Вызов | Результат |
|---|---|
| `SqlCatalogNativeBind\bind(lower := …)` | SQL-порт, связанный с шестью конкретными C-gates |
| `SqlCatalogFactsBind\bind(catalogue := …, basis := …, verify := …, project := …)` | Адаптер существующего потока фактов runtime-сервера |
| `SqlCatalogCapture\capture(…)` | Снимок уже предоставленной Structure или настоящего L3Thread |
| `SqlCatalogFromText\capture(…)` | `sys\fromLmx(source)`, затем та же операция над чистым графом |
| `CatalogueAdapterDemo\save(…)` | Конкретный LMX-вызов для файла `lmx-adapters.sqlite`, таблицы `adapters` |

Параметры `file`, `table`, `snapshot`, разрешённый `scope`, `graph` и явные
лимиты передаются обычными аргументами. `snapshot` должен быть новым ключом;
повторное использование ключа отклоняется SQLite, а старые данные сохраняются.
`maximumFacts` и `maximumGraphBytes` — ограничения работы, не скрытая глубина
обхода: превышение заканчивается отказом без публикации усечённого снимка.

`SqlCatalogFromText` вызывает только штатный `sys\fromLmx`. Вычисления,
инициализаторы, `test`, компиляция и произвольный CODE входного текста не
запускаются. Квадратные скобки, выражения и текстовые блоки разбирает общий
P0 и его существующий подпарсер, а не библиотека SQLite. Это следует из
[нормативного договора codec](../../spec/LMX_semantics.en.md#source-codec).

### Что сохраняется из живого графа

Канонический обратимый слой — **полный результат `sys\toLmx(graph)`**, сохранённый
как BLOB. Для настоящего L3Thread он включает таблицы его арены, call tables и
native descriptors в объёме нормативного codec. Если передана только обычная
Structure, внешние таблицы какого-либо Thread к ней не приписываются.

Нормализованная проекция состоит из фактов: узлы, упорядоченные поля, ссылки,
атрибуты, исходные позиции, типы, arena-table relations и coverage. `__nodes`
и `__edges` — SQL views над той же таблицей `__facts`, а не вторые копии графа.
Сохраняются:

- порядок полей и пустые позиции; одинаковые имена могут повторяться;
- общие ссылки и циклы через ключи узлов внутри одного снимка;
- точные байты имён, включая пустое имя, NUL и отличающиеся токены с backtick;
- отсутствие имени отдельно от пустого имени;
- нормализованное полное описание типа, включая `uninit:T`, и отдельное наличие
  или отсутствие значения;
- ссылки на реальные родители, доказанность разрешения, исходные интервалы и
  относящиеся к этому наблюдению таблицы L3Thread.

Ключи SQLite имеют область одного snapshot. Они **не являются адресами процесса,
кодами TypeRef или разрешением изменить живой объект**. Provider использует
идентичности существующего graph/codec observation; отдельный постоянный реестр
объектов рантайма не вводится. Машинные адреса и ABI-указатели не сериализуются
как долговечные идентификаторы. Исходное форматирование, уже не сохранённое в
чистом графе, не восстанавливается из воздуха: codec сохраняет его текущее
состояние, а host-режим отдельно сохраняет оригинальные файлы побайтно.

`name`, `typeLmx`, `valueLmx` и `graphLmx` не проходят через SQLite REAL или
знаковый INTEGER. Поэтому `u64`, bigint, decimal, long double, complex и
необычная запись значения не сужаются до binary64/int64. INTEGER применяется
к проверенным ordinal и счётчикам. SQL NULL означает отсутствие, пустой BLOB
означает присутствующее значение из нуля байтов.

### Граница существующего runtime-сервера

Переиспользуются `LmxCatalogueCursor`, `LmxCatalogueFact`, `LmxCatalogueNext` и
три существующие сигнатуры open/next/close. **Совпадение сигнатур не означает
совпадения содержимого `fact.fields`.** `SqlCatalogFactsBind` создаёт настоящий
LMX-wrapper: вызывает исходный `nextFact`, затем обычным вызовом получает
`project(source := fact)` и возвращает новый Next. Вызов project имеет обычный
результат функции; он не заменён Message.

В копируемых портах и сервисах поля уже имеют начальное `0` прямо в своих
объявлениях. Binders заполняют их до возврата: ноль не является работающим
provider. Receipt так же содержит готовые строки и счётчики; строки изменяют
размер явно перед присваиванием. Ветвь с фактом создаёт Next с готовым value,
а завершённый исходный Next возвращается как есть, вместе с отсутствием его
value. Формалы вызовов и факты с существенным отсутствием остаются uninit.

Перед вызовами providers текущая операция сохраняет нужные ссылки, лимиты,
значения входов и идентичности очистки в собственных CODE locals. Поэтому
повторный вход и обычное переиспользование общего DATA не подменяют provider
либо сессию уже начатой операции. Это обычные значения кадра; в исходные
неинициализированные объявления они не публикуются.

Для already-compatible provider есть `SqlCatalogIdentityProject\project`,
который требует `SqlCatalogFactFields-v1`. Старый SQL-row формат
[`runtime_server/schema/catalogue.sql`](../../runtime_server/schema/catalogue.sql)
не допускается через identity. Его отдельный projection должен выполнить
следующее соответствие:

| Старое поле/случай | Новое представление |
|---|---|
| `record_key`, `record_kind` | `LmxCatalogueFact.recordKey`, `.kind` |
| `subject_key`, `predicate`, `evidence` | `subjectKey`, `predicate`, `evidence` в fields |
| `object_key`, `ordinal` и SQL NULL | явные `{present,value}` Structures соответствующего типа |
| `name` | точные байты, без потери различия NULL/пустой строки |
| `type_name` | имя остаётся атрибутом; полноценный `typeLmx` берётся из реального описания типа, не угадывается по имени |
| `value_text`, `payload_lmx`, дополнительные поля | обратимая LMX запись в `valueLmx`/дополнительных attribute/source facts; не отбрасывать |
| `snapshot`, `text` facts | виды допускаются непосредственно; данные наблюдения также входят в basis |

Два дополнительных provider-вызова `basis`/`verify` привязывают поток к
**той же** удержанной owner observation, которую сериализует `sys\toLmx`.
`basis.root` должен быть исходным graph; graph/facts coverage должен быть полным.
Открытый cursor удерживает всё необходимое до `closeFacts`; provider не даёт
другому owner читать изменяемую арену и не допускает смену наблюдения при reentry.
Проверка выполняется до сериализации и перед commit. Внедрённые ABI providers
и graph-facts enumeration в актуальном ядре ещё требуют реализации/подключения;
данные модели не изображают уже существующие функции ядра.

`capture` делает **явно запрошенный снимок**. Он не объявляет код скомпилированным
или установленным и не вызывает `endturn`. Для runtime-сервера сначала собирают
prepared stage, затем используют хранилище на его подтверждённой owner boundary
по [существующей политике каталога](../../runtime_server/CATALOGUE.md).
Нельзя держать write transaction открытой во время произвольных тестов, ожидания
ответа либо до будущего `endturn`. Автоматической миграции v0.1 SQL-схемы нет.

## Физическая SQLite-схема

[`schema.sql`](schema.sql) — единый источник DDL. Имя из `--table` обозначает
главную таблицу snapshots; связанные имена имеют фиксированные suffix.

| Таблица/view | Содержание |
|---|---|
| `<table>` | Снимки: owner, source mode, канонический graph BLOB, coverage, исходный digest |
| `__active` | Один выбранный снимок; меняется только при успешном commit |
| `__blobs`, `__files` | Дедуплицированные точные байты исходников и пути каждой редакции |
| `__facts`, `__nodes`, `__edges` | Единая поисковая проекция graph facts и два view |
| `__components`, `__symbols` | Компоненты и все исходные entries без потери дополнительных полей |
| `__parameters` | Параметры C-сигнатуры с исходным порядком и полным описанием |
| `__types`, `__type_uses` | C spelling в области компонента и места использования |
| `__headers` | Исходные поверхности заголовков, SHA-256 и доказательства описи |
| `__adapter_plans`, `__adapter_parameters` | Полные планы и поиск по LMX/ABI family, kind, direction |
| `__abi_descriptors` | Общие неизменяемые ABI-описания по хешу; одинаковое содержимое хранится один раз |
| `__meta` | Версия формата и SHA-256 шаблона схемы |

Одинаковое имя C typedef в разных библиотеках не склеивается автоматически:
ключ поиска типа включает компонент и spelling. Общая ABI family хранится
отдельно в дескрипторе адаптера. Это поисковые данные, не canonical TypeRef.
`catalog_store.read_adapter_plan(connection, table, snapshot, entry_id)` собирает
исходный полный план из `core_json`, parameter payload и общего ABI-descriptor.
Сравнение всех полей на импорте проверяет, что pooling не изменил описание.
Дедупликация одинаковых описаний не объявляет разные C typedef одним типом.

Host-режим называется `lmx-catalog-metadata`. Его graph view индексирует
компоненты, entry и порядок параметров; этот **metadata graph неполон как AST
LMX**, что явно записано в coverage. Полные источники и все декодированные поля
каталога остаются доступны. Нельзя выдавать число этих узлов за число узлов
P0 или выполненных функций. Режим `runtime-graph` требует реальный полный
`toLmx` payload и admitted graph provider.

Примеры запросов приведены в [`examples/queries.sql`](examples/queries.sql).
Они используют таблицу `adapters`; другое имя подставляется как quoted
identifier, никогда как конкатенация непроверенного SQL-фрагмента.

## Транзакции и владение

Каждое base table namespace принадлежит одному `ownerKey`. Попытка сменить
owner при уже существующем active snapshot отклоняется и в host, и в C gate.
Для другого владельца создаётся другое имя таблицы. Предыдущие snapshots
сохраняются; автоматического удаления истории и неявной смены owner нет.

Запись использует `BEGIN IMMEDIATE`, prepared statements, bind, step и finalize.
Значения никогда не вставляются в SQL строковой интерполяцией. Имя таблицы
ограничено 128 UTF-8 байтами, не может быть пустым, содержать NUL или начинаться
с `sqlite_`; кавычки удваиваются. Unicode и пунктуация внутри имени допустимы.
Метаданные TEXT должны быть корректным UTF-8 без NUL. Произвольные байты графа
и имён идут через BLOB и не проходят такое ограничение.

Перед первой транзакцией включаются foreign keys и проверяется фактический
результат PRAGMA. Native gate использует busy timeout 0: занятый writer даёт
обычный отказ SQLite, не блокирующее ожидание ответа другого Message. Повтор
операции выбирает вызывающая программа. Host CLI — отдельный пакетный инструмент
с ограниченным timeout 5 секунд. Закрытие и rollback идут через cleanup frame,
для которого хранилище заранее зарезервировано при admission ресурса.

Перед commit проверяются dangling graph edges, уникальность позиции поля,
внешние ключи и owner. Циклы и forward references допустимы: проверка делается
после записи всех facts. Внешняя ссылка должна иметь явное evidence
`external-reference`, а scope/codec contract определяет её допустимость.
`active` переключается в той же транзакции. При отказе прежний active остаётся
доступным. После серьёзного I/O-сбоя результат подтверждается повторным чтением
БД; SQL rollback не отменяет какие-либо внешние действия программы.

Успешная ветка `finishCommit` не выделяет память и не делает нового пользовательского
преобразования: frame допущен до COMMIT, receipt подготовлен заранее. Поэтому
обычная ошибка преобразования результата не может возникнуть между успешным
COMMIT и возвратом receipt. Ошибки cleanup записываются на managed resource и
не подменяют первичную ошибку/результат. Освобождение живой native connection
без завершения её lifetime не допускается.

Проверка `__meta` подтверждает заявленную версию/хеш, наличие полного namespace
и отсутствие конфликта регистра имён. Она не является экспертизой намеренно
подменённого DDL в чужой БД. Прототип пишет в собственный namespace пользователя,
не производит `DROP` произвольных таблиц и не выполняет SQL из входного LMX.

## Проверки и оставшаяся интеграция

```sh
python3 docs/core_catalog/sqlite_catalog/validation/test_store.py
python3 docs/core_catalog/sqlite_catalog/validation/test_import.py
python3 docs/core_catalog/sqlite_catalog/validation/run_native_probe.py
```

[`host_store_report.json`](validation/host_store_report.json) содержит результаты
настоящих SQL-транзакций, проверки rollback, owner, строк, BLOB и восстановления
исходников. [`host_import_report.json`](validation/host_import_report.json)
проверяет реальный импорт компонента, сохранность всех полей и воспроизведение
планов из ABI pooling. [`native_report.json`](validation/native_report.json) фиксирует
сборку с SQLite из `third_party` и SHA-256 C gate/схемы. Для SQLite используется
загруженная версия **3.54.1**, без скачивания более свежего заголовка.
[`lmx_static_report.json`](validation/lmx_static_report.json) проверяет только
ограниченную форму исходников и размещение `c.*` в L2; это не P0/runtime PASS.

Для production пути необходимо связать `SqlCatalogLowerPort` с реальным
checked L3/L2 lowering и ресурсным registry, подключить общий graph-facts
provider и выполнить LMX acceptance. Точный ABI и правила передачи ресурсов
описаны в [`NATIVE_PORT.ru.md`](NATIVE_PORT.ru.md). Общий порядок работ — в
[руководстве адаптеров](../ADAPTER_DRAFTS_2026-11-29.ru.md#порядок-следующей-работы).
Сгенерированный
[`schema_generated.inc`](native/schema_generated.inc) воспроизводится командой
`python3 docs/core_catalog/sqlite_catalog/tools/emit_schema.py`.

### Первичные технические источники

- [SQLite: prepared statements](https://www.sqlite.org/c3ref/prepare.html).
- [SQLite: bind, длины, SQLITE_TRANSIENT и NULL](https://www.sqlite.org/c3ref/bind_blob.html).
- [SQLite: finalize и lifetime statement](https://www.sqlite.org/c3ref/finalize.html).
- [SQLite: транзакции, COMMIT, ROLLBACK, SQLITE_BUSY](https://www.sqlite.org/lang_transaction.html).
- [SQLite: quoting идентификаторов](https://www.sqlite.org/lang_keywords.html).
- [LMX: общий codec](../../spec/LMX_semantics.en.md#source-codec).
- [LMX: TypeRef](../../spec/TYPE_REFERENCES.md#type-reference).
