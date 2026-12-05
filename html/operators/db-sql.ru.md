# Базы данных SQL

Базы данных SQL — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md)

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Сохранение графа в каталоге SQLite](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lmx#L4)
- [Сохранение графа из текста LMX в каталоге SQLite](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lmx#L17)

## Связанные группы

- [Векторный поиск в SQL](db-sql-vector.ru.md) — `db\sql\vector`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Соединения и параметры](db-sql--connection.ru.md) | 82 |
| [Результаты, строки и столбцы](db-sql--results.ru.md) | 152 |
| [Транзакции и сохранение](db-sql--transactions.ru.md) | 55 |
| [Диагностика и ресурсы](db-sql--diagnostics.ru.md) | 178 |

## Содержание

- [Подготовка и выполнение запросов](#purpose-statements)
- [Параметры и привязка значений](#purpose-binding)
- [Большие объекты и потоковые данные](#purpose-large-objects)
- [Пользовательские функции и расширения](#purpose-extensions)

<a id="purpose-statements"></a>
## Подготовка и выполнение запросов

Подготовленный запрос отделяет SQL от значений параметров. SQLite выполняет его шагами и завершает через finalize; libpq возвращает объект результата либо позволяет получать его после асинхронной отправки.

- `db\sql\PQcancelReset`
- `db\sql\PQclosePrepared`
- `db\sql\PQdescribePrepared`
- `db\sql\PQexec`
- `db\sql\PQexecPrepared`
- `db\sql\PQprepare`
- `db\sql\PQsendClosePrepared`
- `db\sql\PQsendDescribePrepared`
- `db\sql\PQsendPrepare`
- `db\sql\PQsendQuery`
- `db\sql\PQsendQueryPrepared`
- `db\sql\apr_dbd_pquery`
- `db\sql\apr_dbd_prepare`
- `db\sql\apr_dbd_pselect`
- `db\sql\apr_dbd_query`
- `db\sql\sqlite3_exec` — Выполнить запрос за один вызов.
- `db\sql\sqlite3_finalize` — Удалить объект подготовленного SQL-запроса.
- `db\sql\sqlite3_next_stmt` — Найти следующий подготовленный SQL-запрос.
- `db\sql\sqlite3_prepare` — Скомпилировать SQL-запрос.
- `db\sql\sqlite3_prepare16`
- `db\sql\sqlite3_prepare16_v2`
- `db\sql\sqlite3_prepare16_v3`
- `db\sql\sqlite3_prepare_v2`
- `db\sql\sqlite3_prepare_v3`
- `db\sql\sqlite3_reset` — Сбросить объект подготовленного SQL-запроса.
- `db\sql\sqlite3_rtree_query_callback`
- `db\sql\sqlite3_step` — Выполнить шаг SQL-запроса.
- `db\sql\sqlite3_stmt_busy` — Проверить, был ли сброшен подготовленный SQL-запрос.
- `db\sql\sqlite3_stmt_explain` — Изменить настройку `EXPLAIN` подготовленного SQL-запроса.
- `db\sql\sqlite3_stmt_isexplain` — Получить настройку `EXPLAIN` подготовленного SQL-запроса.
- `db\sql\sqlite3_stmt_readonly` — Проверить, изменяет ли SQL-запрос базу данных.
- `db\sql\sqlite3_stmt_scanstatus` — Получить состояние сканирования подготовленного SQL-запроса.
- `db\sql\sqlite3_stmt_scanstatus_reset` — Обнулить счётчики состояния сканирования.
- `db\sql\sqlite3_stmt_scanstatus_v2`
- `db\sql\sqlite3_stmt_status` — Получить состояние подготовленного SQL-запроса.
- `db\sql\sqlite3_str_reset`

<a id="purpose-binding"></a>
## Параметры и привязка значений

Параметры передаются отдельно от текста SQL. Функции экранирования нужны для построения текста, а bind и execParams задают значения параметров; длина, формат и время жизни буфера сохраняют значение.

- `db\sql\PQconnectStartParams`
- `db\sql\PQconnectdbParams`
- `db\sql\PQescapeBytea`
- `db\sql\PQescapeByteaConn`
- `db\sql\PQescapeIdentifier`
- `db\sql\PQescapeLiteral`
- `db\sql\PQescapeString`
- `db\sql\PQescapeStringConn`
- `db\sql\PQexecParams`
- `db\sql\PQnparams`
- `db\sql\PQparameterStatus`
- `db\sql\PQparamtype`
- `db\sql\PQpingParams`
- `db\sql\PQsendQueryParams`
- `db\sql\PQunescapeBytea`
- `db\sql\apr_dbd_escape`
- `db\sql\sqlite3_bind_blob`
- `db\sql\sqlite3_bind_blob64`
- `db\sql\sqlite3_bind_double`
- `db\sql\sqlite3_bind_int`
- `db\sql\sqlite3_bind_int64`
- `db\sql\sqlite3_bind_null`
- `db\sql\sqlite3_bind_parameter_count` — Получить число параметров SQL.
- `db\sql\sqlite3_bind_parameter_index` — Получить индекс параметра с заданным именем.
- `db\sql\sqlite3_bind_parameter_name` — Получить имя параметра SQL-запроса.
- `db\sql\sqlite3_bind_pointer`
- `db\sql\sqlite3_bind_text`
- `db\sql\sqlite3_bind_text16`
- `db\sql\sqlite3_bind_text64`
- `db\sql\sqlite3_bind_value`
- `db\sql\sqlite3_bind_zeroblob`
- `db\sql\sqlite3_bind_zeroblob64`
- `db\sql\sqlite3_carray_bind`
- `db\sql\sqlite3_carray_bind_v2` — Привязать значения массива к табличной функции `CARRAY`.
- `db\sql\sqlite3_clear_bindings` — Сбросить привязки всех параметров подготовленного SQL-запроса.
- `db\sql\sqlite3_transfer_bindings`
- `db\sql\sqlite3_uri_parameter` — Получить значения параметров URI.
- `db\sql\sqlite3_value_frombind`

<a id="purpose-large-objects"></a>
## Большие объекты и потоковые данные

Большой объект PostgreSQL открывают и обрабатывают через отдельный дескриптор. COPY передаёт поток строк или блоков и имеет собственные операции завершения.

- `db\sql\PQputCopyData`
- `db\sql\PQputCopyEnd`
- `db\sql\PQputline`
- `db\sql\lo_close`
- `db\sql\lo_creat`
- `db\sql\lo_create`
- `db\sql\lo_export`
- `db\sql\lo_import`
- `db\sql\lo_import_with_oid`
- `db\sql\lo_lseek`
- `db\sql\lo_lseek64`
- `db\sql\lo_open`
- `db\sql\lo_read`
- `db\sql\lo_tell`
- `db\sql\lo_tell64`
- `db\sql\lo_truncate`
- `db\sql\lo_truncate64`
- `db\sql\lo_unlink`
- `db\sql\lo_write`

<a id="purpose-extensions"></a>
## Пользовательские функции и расширения

Расширение SQLite регистрирует функции, агрегаты, правила сравнения или виртуальные таблицы. Обработчик получает контекст вызова и аргументы, а результат передаёт через API SQLite.

- `db\sql\sqlite3_aggregate_context` — Получить контекст агрегатной функции.
- `db\sql\sqlite3_aggregate_count`
- `db\sql\sqlite3_auto_extension`
- `db\sql\sqlite3_cancel_auto_extension`
- `db\sql\sqlite3_collation_needed` — Задать callback запроса недостающих правил сравнения строк.
- `db\sql\sqlite3_collation_needed16`
- `db\sql\sqlite3_create_collation` — Задать новые правила сравнения строк.
- `db\sql\sqlite3_create_collation16`
- `db\sql\sqlite3_create_collation_v2`
- `db\sql\sqlite3_create_function` — Создать или переопределить SQL-функции.
- `db\sql\sqlite3_create_function16`
- `db\sql\sqlite3_create_function_v2`
- `db\sql\sqlite3_create_module` — Зарегистрировать реализацию виртуальной таблицы.
- `db\sql\sqlite3_create_module_v2`
- `db\sql\sqlite3_create_window_function`
- `db\sql\sqlite3_declare_vtab` — Объявить схему виртуальной таблицы.
- `db\sql\sqlite3_drop_modules` — Удалить ненужные реализации виртуальных таблиц.
- `db\sql\sqlite3_enable_load_extension` — Разрешить или запретить загрузку расширений.
- `db\sql\sqlite3_load_extension` — Загрузить расширение.
- `db\sql\sqlite3_overload_function` — Перегрузить функцию для виртуальной таблицы.
- `db\sql\sqlite3_reset_auto_extension` — Сбросить автоматическую загрузку расширений.
- `db\sql\sqlite3_vfs_find` — Работа с объектами виртуальной файловой системы.
- `db\sql\sqlite3_vfs_register`
- `db\sql\sqlite3_vfs_unregister`
- `db\sql\sqlite3_vtab_collation` — Получить правила сравнения строк для ограничения виртуальной таблицы.
- `db\sql\sqlite3_vtab_config` — Настроить интерфейс виртуальной таблицы.
- `db\sql\sqlite3_vtab_distinct` — Проверить, использует ли запрос виртуальной таблицы `DISTINCT`.
- `db\sql\sqlite3_vtab_in` — Распознавать и обрабатывать ограничения `IN` в `xBestIndex`.
- `db\sql\sqlite3_vtab_in_first` — Найти все элементы справа от ограничения `IN`.
- `db\sql\sqlite3_vtab_in_next`
- `db\sql\sqlite3_vtab_nochange` — Определить, связан ли доступ к столбцу виртуальной таблицы с `UPDATE`.
- `db\sql\sqlite3_vtab_on_conflict` — Получить политику разрешения конфликтов виртуальной таблицы.

[Все группы операторов](../operators.ru.md)
