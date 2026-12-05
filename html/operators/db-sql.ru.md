# Базы данных SQL

Базы данных SQL — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md)

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | [Каталог](../../docs/core_catalog/catalog/base_sqlite3.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | [Каталог](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx) |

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

- [`db\sql\PQcancelReset`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L64)
- [`db\sql\PQclosePrepared`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L72)
- [`db\sql\PQdescribePrepared`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L93)
- [`db\sql\PQexec`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L108)
- [`db\sql\PQexecPrepared`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L110)
- [`db\sql\PQprepare`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L171)
- [`db\sql\PQsendClosePrepared`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L195)
- [`db\sql\PQsendDescribePrepared`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L197)
- [`db\sql\PQsendPrepare`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L200)
- [`db\sql\PQsendQuery`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L201)
- [`db\sql\PQsendQueryPrepared`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L203)
- [`db\sql\apr_dbd_pquery`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L260)
- [`db\sql\apr_dbd_prepare`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L261)
- [`db\sql\apr_dbd_pselect`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L262)
- [`db\sql\apr_dbd_query`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L267)
- [`db\sql\sqlite3_exec`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L182) — Выполнить запрос за один вызов.
- [`db\sql\sqlite3_finalize`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L191) — Удалить объект подготовленного SQL-запроса.
- [`db\sql\sqlite3_next_stmt`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L228) — Найти следующий подготовленный SQL-запрос.
- [`db\sql\sqlite3_prepare`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L236) — Скомпилировать SQL-запрос.
- [`db\sql\sqlite3_prepare16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L237)
- [`db\sql\sqlite3_prepare16_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L238)
- [`db\sql\sqlite3_prepare16_v3`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L239)
- [`db\sql\sqlite3_prepare_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L240)
- [`db\sql\sqlite3_prepare_v3`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L241)
- [`db\sql\sqlite3_reset`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L254) — Сбросить объект подготовленного SQL-запроса.
- [`db\sql\sqlite3_rtree_query_callback`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L280)
- [`db\sql\sqlite3_step`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L302) — Выполнить шаг SQL-запроса.
- [`db\sql\sqlite3_stmt_busy`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L303) — Проверить, был ли сброшен подготовленный SQL-запрос.
- [`db\sql\sqlite3_stmt_explain`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L304) — Изменить настройку `EXPLAIN` подготовленного SQL-запроса.
- [`db\sql\sqlite3_stmt_isexplain`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L305) — Получить настройку `EXPLAIN` подготовленного SQL-запроса.
- [`db\sql\sqlite3_stmt_readonly`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L306) — Проверить, изменяет ли SQL-запрос базу данных.
- [`db\sql\sqlite3_stmt_scanstatus`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L307) — Получить состояние сканирования подготовленного SQL-запроса.
- [`db\sql\sqlite3_stmt_scanstatus_reset`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L308) — Обнулить счётчики состояния сканирования.
- [`db\sql\sqlite3_stmt_scanstatus_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L309)
- [`db\sql\sqlite3_stmt_status`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L310) — Получить состояние подготовленного SQL-запроса.
- [`db\sql\sqlite3_str_reset`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L320)

<a id="purpose-binding"></a>
## Параметры и привязка значений

- [`db\sql\PQconnectStartParams`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L78)
- [`db\sql\PQconnectdbParams`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L80)
- [`db\sql\PQescapeBytea`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L102)
- [`db\sql\PQescapeByteaConn`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L103)
- [`db\sql\PQescapeIdentifier`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L104)
- [`db\sql\PQescapeLiteral`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L105)
- [`db\sql\PQescapeString`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L106)
- [`db\sql\PQescapeStringConn`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L107)
- [`db\sql\PQexecParams`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L109)
- [`db\sql\PQnparams`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L158)
- [`db\sql\PQparameterStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L163)
- [`db\sql\PQparamtype`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L164)
- [`db\sql\PQpingParams`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L167)
- [`db\sql\PQsendQueryParams`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L202)
- [`db\sql\PQunescapeBytea`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L232)
- [`db\sql\apr_dbd_escape`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L246)
- [`db\sql\sqlite3_bind_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L84)
- [`db\sql\sqlite3_bind_blob64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L85)
- [`db\sql\sqlite3_bind_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L86)
- [`db\sql\sqlite3_bind_int`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L87)
- [`db\sql\sqlite3_bind_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L88)
- [`db\sql\sqlite3_bind_null`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L89)
- [`db\sql\sqlite3_bind_parameter_count`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L90) — Получить число параметров SQL.
- [`db\sql\sqlite3_bind_parameter_index`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L91) — Получить индекс параметра с заданным именем.
- [`db\sql\sqlite3_bind_parameter_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L92) — Получить имя параметра SQL-запроса.
- [`db\sql\sqlite3_bind_pointer`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L93)
- [`db\sql\sqlite3_bind_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L94)
- [`db\sql\sqlite3_bind_text16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L95)
- [`db\sql\sqlite3_bind_text64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L96)
- [`db\sql\sqlite3_bind_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L97)
- [`db\sql\sqlite3_bind_zeroblob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L98)
- [`db\sql\sqlite3_bind_zeroblob64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L99)
- [`db\sql\sqlite3_carray_bind`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L110)
- [`db\sql\sqlite3_carray_bind_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L111) — Привязать значения массива к табличной функции `CARRAY`.
- [`db\sql\sqlite3_clear_bindings`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L114) — Сбросить привязки всех параметров подготовленного SQL-запроса.
- [`db\sql\sqlite3_transfer_bindings`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L338)
- [`db\sql\sqlite3_uri_parameter`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L345) — Получить значения параметров URI.
- [`db\sql\sqlite3_value_frombind`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L354)

<a id="purpose-large-objects"></a>
## Большие объекты и потоковые данные

- [`db\sql\PQputCopyData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L175)
- [`db\sql\PQputCopyEnd`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L176)
- [`db\sql\PQputline`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L177)
- [`db\sql\lo_close`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L237)
- [`db\sql\lo_creat`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L238)
- [`db\sql\lo_create`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L239)
- [`db\sql\lo_export`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L240)
- [`db\sql\lo_import`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L241)
- [`db\sql\lo_import_with_oid`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L242)
- [`db\sql\lo_lseek`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L243)
- [`db\sql\lo_lseek64`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L244)
- [`db\sql\lo_open`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L245)
- [`db\sql\lo_read`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L246)
- [`db\sql\lo_tell`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L247)
- [`db\sql\lo_tell64`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L248)
- [`db\sql\lo_truncate`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L249)
- [`db\sql\lo_truncate64`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L250)
- [`db\sql\lo_unlink`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L251)
- [`db\sql\lo_write`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L252)

<a id="purpose-extensions"></a>
## Пользовательские функции и расширения

- [`db\sql\sqlite3_aggregate_context`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L75) — Получить контекст агрегатной функции.
- [`db\sql\sqlite3_aggregate_count`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L76)
- [`db\sql\sqlite3_auto_extension`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L77)
- [`db\sql\sqlite3_cancel_auto_extension`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L109)
- [`db\sql\sqlite3_collation_needed`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L117) — Задать callback запроса недостающих правил сравнения строк.
- [`db\sql\sqlite3_collation_needed16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L118)
- [`db\sql\sqlite3_create_collation`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L149) — Задать новые правила сравнения строк.
- [`db\sql\sqlite3_create_collation16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L150)
- [`db\sql\sqlite3_create_collation_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L151)
- [`db\sql\sqlite3_create_function`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L153) — Создать или переопределить SQL-функции.
- [`db\sql\sqlite3_create_function16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L154)
- [`db\sql\sqlite3_create_function_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L155)
- [`db\sql\sqlite3_create_module`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L156) — Зарегистрировать реализацию виртуальной таблицы.
- [`db\sql\sqlite3_create_module_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L157)
- [`db\sql\sqlite3_create_window_function`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L158)
- [`db\sql\sqlite3_declare_vtab`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L171) — Объявить схему виртуальной таблицы.
- [`db\sql\sqlite3_drop_modules`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L174) — Удалить ненужные реализации виртуальных таблиц.
- [`db\sql\sqlite3_enable_load_extension`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L175) — Разрешить или запретить загрузку расширений.
- [`db\sql\sqlite3_load_extension`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L212) — Загрузить расширение.
- [`db\sql\sqlite3_overload_function`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L235) — Перегрузить функцию для виртуальной таблицы.
- [`db\sql\sqlite3_reset_auto_extension`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L255) — Сбросить автоматическую загрузку расширений.
- [`db\sql\sqlite3_vfs_find`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L366) — Работа с объектами виртуальной файловой системы.
- [`db\sql\sqlite3_vfs_register`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L367)
- [`db\sql\sqlite3_vfs_unregister`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L368)
- [`db\sql\sqlite3_vtab_collation`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L371) — Получить правила сравнения строк для ограничения виртуальной таблицы.
- [`db\sql\sqlite3_vtab_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L372) — Настроить интерфейс виртуальной таблицы.
- [`db\sql\sqlite3_vtab_distinct`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L373) — Проверить, использует ли запрос виртуальной таблицы `DISTINCT`.
- [`db\sql\sqlite3_vtab_in`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L374) — Распознавать и обрабатывать ограничения `IN` в `xBestIndex`.
- [`db\sql\sqlite3_vtab_in_first`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L375) — Найти все элементы справа от ограничения `IN`.
- [`db\sql\sqlite3_vtab_in_next`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L376)
- [`db\sql\sqlite3_vtab_nochange`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L377) — Определить, связан ли доступ к столбцу виртуальной таблицы с `UPDATE`.
- [`db\sql\sqlite3_vtab_on_conflict`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L378) — Получить политику разрешения конфликтов виртуальной таблицы.

[Все группы операторов](../operators.ru.md)
