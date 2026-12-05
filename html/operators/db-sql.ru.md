# Базы данных SQL

Базы данных SQL — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db`, `handle`, `pDb` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `pStmt`, `zSql`, `nByte`, `ppStmt`, `pzTail`, `query`, `statement`, `stmt` | Текст SQL и подготовленный запрос. SQLite prepare получает nByte байтов, возвращает запрос через ppStmt, а pzTail указывает на оставшийся текст. |
| `stmtName`, `nParams`, `paramTypes`, `paramValues`, `paramLengths`, `paramFormats`, `resultFormat` | Имя подготовленного запроса и массивы параметров libpq. Индекс связывает тип, значение, длину и текстовый/двоичный формат; resultFormat выбирает представление ответа. |
| `nargs`, `args`, `nrows`, `res` | Аргументы запроса и места для результата: число изменённых строк, объект результата или плоская таблица SQLite с размерами. |
| `prepFlags`, `callback`, `errmsg`, `pContext`, `xDestructor`, `label`, `random` | Флаги подготовки, обработчик строк и его состояние; errmsg получает текст ошибки. Label именует подготовленный запрос APR, random выбирает способ доступа к строкам. |

- [`db\sql\PQcancelReset`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1834)
- [`db\sql\PQclosePrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1933)
- [`db\sql\PQdescribePrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2196)
- [`db\sql\PQexec`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2390)
- [`db\sql\PQexecPrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2422)
- [`db\sql\PQprepare`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3108)
- [`db\sql\PQsendClosePrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3423)
- [`db\sql\PQsendDescribePrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3449)
- [`db\sql\PQsendPrepare`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3486)
- [`db\sql\PQsendQuery`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3502)
- [`db\sql\PQsendQueryPrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3534)
- [`db\sql\apr_dbd_pquery`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4347)
- [`db\sql\apr_dbd_prepare`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4365)
- [`db\sql\apr_dbd_pselect`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4382)
- [`db\sql\apr_dbd_query`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4471)
- [`db\sql\sqlite3_exec`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4692) — Выполнить запрос за один вызов.
- [`db\sql\sqlite3_finalize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4808) — Удалить объект подготовленного SQL-запроса.
- [`db\sql\sqlite3_next_stmt`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5222) — Найти следующий подготовленный SQL-запрос.
- [`db\sql\sqlite3_prepare`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5302) — Скомпилировать SQL-запрос.
- [`db\sql\sqlite3_prepare16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5318)
- [`db\sql\sqlite3_prepare16_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5334)
- [`db\sql\sqlite3_prepare16_v3`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5350)
- [`db\sql\sqlite3_prepare_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5367)
- [`db\sql\sqlite3_prepare_v3`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5383)
- [`db\sql\sqlite3_reset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5546) — Сбросить объект подготовленного SQL-запроса.
- [`db\sql\sqlite3_rtree_query_callback`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5890)
- [`db\sql\sqlite3_step`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6152) — Выполнить шаг SQL-запроса.
- [`db\sql\sqlite3_stmt_busy`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6164) — Проверить, был ли сброшен подготовленный SQL-запрос.
- [`db\sql\sqlite3_stmt_explain`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6176) — Изменить настройку `EXPLAIN` подготовленного SQL-запроса.
- [`db\sql\sqlite3_stmt_isexplain`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6189) — Получить настройку `EXPLAIN` подготовленного SQL-запроса.
- [`db\sql\sqlite3_stmt_readonly`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6201) — Проверить, изменяет ли SQL-запрос базу данных.
- [`db\sql\sqlite3_stmt_scanstatus`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6213) — Получить состояние сканирования подготовленного SQL-запроса.
- [`db\sql\sqlite3_stmt_scanstatus_reset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6228) — Обнулить счётчики состояния сканирования.
- [`db\sql\sqlite3_stmt_scanstatus_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6240)
- [`db\sql\sqlite3_stmt_status`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6256) — Получить состояние подготовленного SQL-запроса.
- [`db\sql\sqlite3_str_reset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6385)

<a id="purpose-binding"></a>
## Параметры и привязка значений

Параметры передаются отдельно от текста SQL. Функции экранирования нужны для построения текста, а bind и execParams задают значения параметров; длина, формат и время жизни буфера сохраняют значение.

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `nParams`, `paramTypes`, `paramValues`, `paramLengths`, `paramFormats`, `resultFormat` | Имя подготовленного запроса и массивы параметров libpq. Индекс связывает тип, значение, длину и текстовый/двоичный формат; resultFormat выбирает представление ответа. |
| `arg1`, `arg2`, `arg3`, `arg5`, `arg4` | В sqlite3_bind_* arg1 — подготовленный запрос, arg2 — индекс параметра от 1, далее идёт значение. У text/blob arg4 задаёт длину, arg5 — правило освобождения; у bind_null достаточно первых двух. |
| `pStmt`, `i`, `aData`, `nData`, `mFlags`, `xDel`, `paramName`, `param_num` | Имя или индекс выбирает привязываемый параметр; aData/nData задают данные и размер, а callback освобождения определяет время жизни переданной памяти. |
| `from`, `from_length`, `to`, `to_length`, `str`, `len`, `string`, `retbuflen` | Исходная строка и её длина для экранирования, выходной буфер или полученная строка с длиной. Error сообщает ошибку экранирования. |

- [`db\sql\PQconnectStartParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2005)
- [`db\sql\PQconnectdbParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2031)
- [`db\sql\PQescapeBytea`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2303)
- [`db\sql\PQescapeByteaConn`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2317)
- [`db\sql\PQescapeIdentifier`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2332)
- [`db\sql\PQescapeLiteral`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2346)
- [`db\sql\PQescapeString`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2360)
- [`db\sql\PQescapeStringConn`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2374)
- [`db\sql\PQexecParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2403)
- [`db\sql\PQnparams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2948)
- [`db\sql\PQparameterStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3008)
- [`db\sql\PQparamtype`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3021)
- [`db\sql\PQpingParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3058)
- [`db\sql\PQsendQueryParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3515)
- [`db\sql\PQunescapeBytea`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3894)
- [`db\sql\apr_dbd_escape`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4145)
- [`db\sql\sqlite3_bind_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3406)
- [`db\sql\sqlite3_bind_blob64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3422)
- [`db\sql\sqlite3_bind_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3438)
- [`db\sql\sqlite3_bind_int`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3452)
- [`db\sql\sqlite3_bind_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3466)
- [`db\sql\sqlite3_bind_null`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3480)
- [`db\sql\sqlite3_bind_parameter_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3493) — Получить число параметров SQL.
- [`db\sql\sqlite3_bind_parameter_index`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3505) — Получить индекс параметра с заданным именем.
- [`db\sql\sqlite3_bind_parameter_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3518) — Получить имя параметра SQL-запроса.
- [`db\sql\sqlite3_bind_pointer`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3531)
- [`db\sql\sqlite3_bind_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3547)
- [`db\sql\sqlite3_bind_text16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3563)
- [`db\sql\sqlite3_bind_text64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3579)
- [`db\sql\sqlite3_bind_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3596)
- [`db\sql\sqlite3_bind_zeroblob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3610)
- [`db\sql\sqlite3_bind_zeroblob64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3624)
- [`db\sql\sqlite3_carray_bind`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3762)
- [`db\sql\sqlite3_carray_bind_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3779) — Привязать значения массива к табличной функции `CARRAY`.
- [`db\sql\sqlite3_clear_bindings`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3821) — Сбросить привязки всех параметров подготовленного SQL-запроса.
- [`db\sql\sqlite3_transfer_bindings`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6588)
- [`db\sql\sqlite3_uri_parameter`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6683) — Получить значения параметров URI.
- [`db\sql\sqlite3_value_frombind`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6792)

<a id="purpose-large-objects"></a>
## Большие объекты и потоковые данные

Большой объект PostgreSQL открывают и обрабатывают через отдельный дескриптор. COPY передаёт поток строк или блоков и имеет собственные операции завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `fd`, `lobjId`, `filename`, `mode` | Идентификатор большого объекта PostgreSQL и дескриптор после lo_open; mode задаёт доступ, filename — файл импорта или экспорта. |
| `len`, `buf`, `offset`, `whence`, `buffer`, `nbytes`, `errormsg` | Данные и размер порции для lo/COPY; offset и whence задают перемещение. При завершении COPY errormsg передаёт серверу причину прекращения передачи. |

- [`db\sql\PQputCopyData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3166)
- [`db\sql\PQputCopyEnd`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3180)
- [`db\sql\PQputline`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3193)
- [`db\sql\lo_close`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3931)
- [`db\sql\lo_creat`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3944)
- [`db\sql\lo_create`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3957)
- [`db\sql\lo_export`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3970)
- [`db\sql\lo_import`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3984)
- [`db\sql\lo_import_with_oid`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3997)
- [`db\sql\lo_lseek`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4011)
- [`db\sql\lo_lseek64`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4026)
- [`db\sql\lo_open`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4041)
- [`db\sql\lo_read`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4055)
- [`db\sql\lo_tell`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4070)
- [`db\sql\lo_tell64`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4083)
- [`db\sql\lo_truncate`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4096)
- [`db\sql\lo_truncate64`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4110)
- [`db\sql\lo_unlink`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4124)
- [`db\sql\lo_write`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4137)

<a id="purpose-extensions"></a>
## Пользовательские функции и расширения

Расширение SQLite регистрирует функции, агрегаты, правила сравнения или виртуальные таблицы. Обработчик получает контекст вызова и аргументы, а результат передаёт через API SQLite.

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `eTextRep`, `zName`, `nArg`, `zFunctionName`, `pApp`, `pArg`, `pClientData`, `zFuncName` | Имя функции/сравнения, число аргументов, кодировка и пользовательское состояние, доступное обработчикам SQLite. |
| `xStep`, `xFinal`, `xDestroy`, `xFunc`, `xCompare`, `xEntryPoint`, `xValue`, `xInverse` | Обработчики scalar/aggregate/window-функции, сравнения и освобождения состояния; xEntryPoint задаёт точку входа расширения. |
| `zFile`, `zProc`, `pzErrMsg`, `zVfsName`, `makeDflt`, `onoff` | Имя библиотеки/точки входа и место для текста ошибки, либо имя VFS и признак выбора его по умолчанию. onoff включает соответствующую возможность. |

- [`db\sql\sqlite3_aggregate_context`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3290) — Получить контекст агрегатной функции.
- [`db\sql\sqlite3_aggregate_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3303)
- [`db\sql\sqlite3_auto_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3315)
- [`db\sql\sqlite3_cancel_auto_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3750)
- [`db\sql\sqlite3_collation_needed`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3857) — Задать callback запроса недостающих правил сравнения строк.
- [`db\sql\sqlite3_collation_needed16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3871)
- [`db\sql\sqlite3_create_collation`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4244) — Задать новые правила сравнения строк.
- [`db\sql\sqlite3_create_collation16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4260)
- [`db\sql\sqlite3_create_collation_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4276)
- [`db\sql\sqlite3_create_function`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4309) — Создать или переопределить SQL-функции.
- [`db\sql\sqlite3_create_function16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4328)
- [`db\sql\sqlite3_create_function_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4347)
- [`db\sql\sqlite3_create_module`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4367) — Зарегистрировать реализацию виртуальной таблицы.
- [`db\sql\sqlite3_create_module_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4382)
- [`db\sql\sqlite3_create_window_function`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4398)
- [`db\sql\sqlite3_declare_vtab`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4576) — Объявить схему виртуальной таблицы.
- [`db\sql\sqlite3_drop_modules`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4606) — Удалить ненужные реализации виртуальных таблиц.
- [`db\sql\sqlite3_enable_load_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4619) — Разрешить или запретить загрузку расширений.
- [`db\sql\sqlite3_load_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5023) — Загрузить расширение.
- [`db\sql\sqlite3_overload_function`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5288) — Перегрузить функцию для виртуальной таблицы.
- [`db\sql\sqlite3_reset_auto_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3239) — Сбросить автоматическую загрузку расширений.
- [`db\sql\sqlite3_vfs_find`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6937) — Работа с объектами виртуальной файловой системы.
- [`db\sql\sqlite3_vfs_register`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6949)
- [`db\sql\sqlite3_vfs_unregister`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6962)
- [`db\sql\sqlite3_vtab_collation`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7002) — Получить правила сравнения строк для ограничения виртуальной таблицы.
- [`db\sql\sqlite3_vtab_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7015) — Настроить интерфейс виртуальной таблицы.
- [`db\sql\sqlite3_vtab_distinct`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7029) — Проверить, использует ли запрос виртуальной таблицы `DISTINCT`.
- [`db\sql\sqlite3_vtab_in`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7041) — Распознавать и обрабатывать ограничения `IN` в `xBestIndex`.
- [`db\sql\sqlite3_vtab_in_first`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7055) — Найти все элементы справа от ограничения `IN`.
- [`db\sql\sqlite3_vtab_in_next`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7068)
- [`db\sql\sqlite3_vtab_nochange`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7081) — Определить, связан ли доступ к столбцу виртуальной таблицы с `UPDATE`.
- [`db\sql\sqlite3_vtab_on_conflict`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7093) — Получить политику разрешения конфликтов виртуальной таблицы.

[Все группы операторов](../operators.ru.md)
