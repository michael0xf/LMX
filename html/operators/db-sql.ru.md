# Базы данных SQL

Базы данных SQL — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L27482) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L23622) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24309) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Сохранение графа в каталоге SQLite](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lm2#L4)
- [Сохранение графа из текста LMX в каталоге SQLite](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lm2#L16)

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

- [`db\sql\PQcancelReset`](../../docs/core_catalog/bindings/db.lm2#L25208)
- [`db\sql\PQclosePrepared`](../../docs/core_catalog/bindings/db.lm2#L25626)
- [`db\sql\PQdescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L25631)
- [`db\sql\PQexec`](../../docs/core_catalog/bindings/db.lm2#L25599)
- [`db\sql\PQexecPrepared`](../../docs/core_catalog/bindings/db.lm2#L24983)
- [`db\sql\PQprepare`](../../docs/core_catalog/bindings/db.lm2#L25031)
- [`db\sql\PQsendClosePrepared`](../../docs/core_catalog/bindings/db.lm2#L25636)
- [`db\sql\PQsendDescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L25641)
- [`db\sql\PQsendPrepare`](../../docs/core_catalog/bindings/db.lm2#L25036)
- [`db\sql\PQsendQuery`](../../docs/core_catalog/bindings/db.lm2#L25604)
- [`db\sql\PQsendQueryPrepared`](../../docs/core_catalog/bindings/db.lm2#L24988)
- [`db\sql\dbd_pquery`](../../docs/core_catalog/bindings/db.lm2#L23774)
- [`db\sql\dbd_prepare`](../../docs/core_catalog/bindings/db.lm2#L23901)
- [`db\sql\dbd_pselect`](../../docs/core_catalog/bindings/db.lm2#L23699)
- [`db\sql\dbd_query`](../../docs/core_catalog/bindings/db.lm2#L23846)
- [`db\sql\exec`](../../docs/core_catalog/bindings/db.lm2#L29371) — Выполнить запрос за один вызов.
- [`db\sql\finalize`](../../docs/core_catalog/bindings/db.lm2#L30500) — Удалить объект подготовленного SQL-запроса.
- [`db\sql\next_stmt`](../../docs/core_catalog/bindings/db.lm2#L30337) — Найти следующий подготовленный SQL-запрос.
- [`db\sql\prepare`](../../docs/core_catalog/bindings/db.lm2#L29148) — Скомпилировать SQL-запрос.
- [`db\sql\prepare16`](../../docs/core_catalog/bindings/db.lm2#L29153)
- [`db\sql\prepare16_v2`](../../docs/core_catalog/bindings/db.lm2#L29158)
- [`db\sql\prepare16_v3`](../../docs/core_catalog/bindings/db.lm2#L29276)
- [`db\sql\prepare_v2`](../../docs/core_catalog/bindings/db.lm2#L29163)
- [`db\sql\prepare_v3`](../../docs/core_catalog/bindings/db.lm2#L29281)
- [`db\sql\reset`](../../docs/core_catalog/bindings/db.lm2#L30510) — Сбросить объект подготовленного SQL-запроса.
- [`db\sql\rtree_query_callback`](../../docs/core_catalog/bindings/db.lm2#L29417)
- [`db\sql\step`](../../docs/core_catalog/bindings/db.lm2#L29837) — Выполнить шаг SQL-запроса.
- [`db\sql\stmt_busy`](../../docs/core_catalog/bindings/db.lm2#L29842) — Проверить, был ли сброшен подготовленный SQL-запрос.
- [`db\sql\stmt_explain`](../../docs/core_catalog/bindings/db.lm2#L28063) — Изменить настройку `EXPLAIN` подготовленного SQL-запроса.
- [`db\sql\stmt_isexplain`](../../docs/core_catalog/bindings/db.lm2#L30520) — Получить настройку `EXPLAIN` подготовленного SQL-запроса.
- [`db\sql\stmt_readonly`](../../docs/core_catalog/bindings/db.lm2#L30525) — Проверить, изменяет ли SQL-запрос базу данных.
- [`db\sql\stmt_scanstatus`](../../docs/core_catalog/bindings/db.lm2#L28253) — Получить состояние сканирования подготовленного SQL-запроса.
- [`db\sql\stmt_scanstatus_reset`](../../docs/core_catalog/bindings/db.lm2#L29847) — Обнулить счётчики состояния сканирования.
- [`db\sql\stmt_scanstatus_v2`](../../docs/core_catalog/bindings/db.lm2#L28225)
- [`db\sql\stmt_status`](../../docs/core_catalog/bindings/db.lm2#L28196) — Получить состояние подготовленного SQL-запроса.
- [`db\sql\str_reset`](../../docs/core_catalog/bindings/db.lm2#L29877)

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

- [`db\sql\PQconnectStartParams`](../../docs/core_catalog/bindings/db.lm2#L24902)
- [`db\sql\PQconnectdbParams`](../../docs/core_catalog/bindings/db.lm2#L24907)
- [`db\sql\PQescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L25105)
- [`db\sql\PQescapeByteaConn`](../../docs/core_catalog/bindings/db.lm2#L25080)
- [`db\sql\PQescapeIdentifier`](../../docs/core_catalog/bindings/db.lm2#L25049)
- [`db\sql\PQescapeLiteral`](../../docs/core_catalog/bindings/db.lm2#L25054)
- [`db\sql\PQescapeString`](../../docs/core_catalog/bindings/db.lm2#L25066)
- [`db\sql\PQescapeStringConn`](../../docs/core_catalog/bindings/db.lm2#L25016)
- [`db\sql\PQexecParams`](../../docs/core_catalog/bindings/db.lm2#L24945)
- [`db\sql\PQnparams`](../../docs/core_catalog/bindings/db.lm2#L25800)
- [`db\sql\PQparameterStatus`](../../docs/core_catalog/bindings/db.lm2#L25549)
- [`db\sql\PQparamtype`](../../docs/core_catalog/bindings/db.lm2#L24471)
- [`db\sql\PQpingParams`](../../docs/core_catalog/bindings/db.lm2#L24912)
- [`db\sql\PQsendQueryParams`](../../docs/core_catalog/bindings/db.lm2#L24950)
- [`db\sql\PQunescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L25852)
- [`db\sql\dbd_escape`](../../docs/core_catalog/bindings/db.lm2#L23954)
- [`db\sql\bind_blob`](../../docs/core_catalog/bindings/db.lm2#L28527)
- [`db\sql\bind_blob64`](../../docs/core_catalog/bindings/db.lm2#L28619)
- [`db\sql\bind_double`](../../docs/core_catalog/bindings/db.lm2#L28118)
- [`db\sql\bind_int`](../../docs/core_catalog/bindings/db.lm2#L28131)
- [`db\sql\bind_int64`](../../docs/core_catalog/bindings/db.lm2#L28300)
- [`db\sql\bind_null`](../../docs/core_catalog/bindings/db.lm2#L27822)
- [`db\sql\bind_parameter_count`](../../docs/core_catalog/bindings/db.lm2#L29652) — Получить число параметров SQL.
- [`db\sql\bind_parameter_index`](../../docs/core_catalog/bindings/db.lm2#L30094) — Получить индекс параметра с заданным именем.
- [`db\sql\bind_parameter_name`](../../docs/core_catalog/bindings/db.lm2#L27827) — Получить имя параметра SQL-запроса.
- [`db\sql\bind_pointer`](../../docs/core_catalog/bindings/db.lm2#L28604)
- [`db\sql\bind_text`](../../docs/core_catalog/bindings/db.lm2#L28508)
- [`db\sql\bind_text16`](../../docs/core_catalog/bindings/db.lm2#L28513)
- [`db\sql\bind_text64`](../../docs/core_catalog/bindings/db.lm2#L28558)
- [`db\sql\bind_value`](../../docs/core_catalog/bindings/db.lm2#L28318)
- [`db\sql\bind_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L28148)
- [`db\sql\bind_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28305)
- [`db\sql\carray_bind`](../../docs/core_catalog/bindings/db.lm2#L28493)
- [`db\sql\carray_bind_v2`](../../docs/core_catalog/bindings/db.lm2#L28477) — Привязать значения массива к табличной функции `CARRAY`.
- [`db\sql\clear_bindings`](../../docs/core_catalog/bindings/db.lm2#L29677) — Сбросить привязки всех параметров подготовленного SQL-запроса.
- [`db\sql\transfer_bindings`](../../docs/core_catalog/bindings/db.lm2#L30043)
- [`db\sql\uri_parameter`](../../docs/core_catalog/bindings/db.lm2#L27734) — Получить значения параметров URI.
- [`db\sql\value_frombind`](../../docs/core_catalog/bindings/db.lm2#L29942)

<a id="purpose-large-objects"></a>
## Большие объекты и потоковые данные

Большой объект PostgreSQL открывают и обрабатывают через отдельный дескриптор. COPY передаёт поток строк или блоков и имеет собственные операции завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `fd`, `lobjId`, `filename`, `mode` | Идентификатор большого объекта PostgreSQL и дескриптор после lo_open; mode задаёт доступ, filename — файл импорта или экспорта. |
| `len`, `buf`, `offset`, `whence`, `buffer`, `nbytes`, `errormsg` | Данные и размер порции для lo/COPY; offset и whence задают перемещение. При завершении COPY errormsg передаёт серверу причину прекращения передачи. |

- [`db\sql\PQputCopyData`](../../docs/core_catalog/bindings/db.lm2#L24885)
- [`db\sql\PQputCopyEnd`](../../docs/core_catalog/bindings/db.lm2#L25527)
- [`db\sql\PQputline`](../../docs/core_catalog/bindings/db.lm2#L25652)
- [`db\sql\lo_close`](../../docs/core_catalog/bindings/db.lm2#L24376)
- [`db\sql\lo_creat`](../../docs/core_catalog/bindings/db.lm2#L24408)
- [`db\sql\lo_create`](../../docs/core_catalog/bindings/db.lm2#L24747)
- [`db\sql\lo_export`](../../docs/core_catalog/bindings/db.lm2#L24824)
- [`db\sql\lo_import`](../../docs/core_catalog/bindings/db.lm2#L25538)
- [`db\sql\lo_import_with_oid`](../../docs/core_catalog/bindings/db.lm2#L25001)
- [`db\sql\lo_lseek`](../../docs/core_catalog/bindings/db.lm2#L24567)
- [`db\sql\lo_lseek64`](../../docs/core_catalog/bindings/db.lm2#L24530)
- [`db\sql\lo_open`](../../docs/core_catalog/bindings/db.lm2#L24798)
- [`db\sql\lo_read`](../../docs/core_catalog/bindings/db.lm2#L24638)
- [`db\sql\lo_tell`](../../docs/core_catalog/bindings/db.lm2#L24381)
- [`db\sql\lo_tell64`](../../docs/core_catalog/bindings/db.lm2#L24386)
- [`db\sql\lo_truncate`](../../docs/core_catalog/bindings/db.lm2#L24656)
- [`db\sql\lo_truncate64`](../../docs/core_catalog/bindings/db.lm2#L24516)
- [`db\sql\lo_unlink`](../../docs/core_catalog/bindings/db.lm2#L24752)
- [`db\sql\lo_write`](../../docs/core_catalog/bindings/db.lm2#L24643)

<a id="purpose-extensions"></a>
## Пользовательские функции и расширения

Расширение SQLite регистрирует функции, агрегаты, правила сравнения или виртуальные таблицы. Обработчик получает контекст вызова и аргументы, а результат передаёт через API SQLite.

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `eTextRep`, `zName`, `nArg`, `zFunctionName`, `pApp`, `pArg`, `pClientData`, `zFuncName` | Имя функции/сравнения, число аргументов, кодировка и пользовательское состояние, доступное обработчикам SQLite. |
| `xStep`, `xFinal`, `xDestroy`, `xFunc`, `xCompare`, `xEntryPoint`, `xValue`, `xInverse` | Обработчики scalar/aggregate/window-функции, сравнения и освобождения состояния; xEntryPoint задаёт точку входа расширения. |
| `zFile`, `zProc`, `pzErrMsg`, `zVfsName`, `makeDflt`, `onoff` | Имя библиотеки/точки входа и место для текста ошибки, либо имя VFS и признак выбора его по умолчанию. onoff включает соответствующую возможность. |

- [`db\sql\aggregate_context`](../../docs/core_catalog/bindings/db.lm2#L27992) — Получить контекст агрегатной функции.
- [`db\sql\aggregate_count`](../../docs/core_catalog/bindings/db.lm2#L29647)
- [`db\sql\auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29585)
- [`db\sql\cancel_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29590)
- [`db\sql\collation_needed`](../../docs/core_catalog/bindings/db.lm2#L29294) — Задать callback запроса недостающих правил сравнения строк.
- [`db\sql\collation_needed16`](../../docs/core_catalog/bindings/db.lm2#L29299)
- [`db\sql\create_collation`](../../docs/core_catalog/bindings/db.lm2#L29194) — Задать новые правила сравнения строк.
- [`db\sql\create_collation16`](../../docs/core_catalog/bindings/db.lm2#L29199)
- [`db\sql\create_collation_v2`](../../docs/core_catalog/bindings/db.lm2#L29179)
- [`db\sql\create_function`](../../docs/core_catalog/bindings/db.lm2#L29114) — Создать или переопределить SQL-функции.
- [`db\sql\create_function16`](../../docs/core_catalog/bindings/db.lm2#L29119)
- [`db\sql\create_function_v2`](../../docs/core_catalog/bindings/db.lm2#L29076)
- [`db\sql\create_module`](../../docs/core_catalog/bindings/db.lm2#L30235) — Зарегистрировать реализацию виртуальной таблицы.
- [`db\sql\create_module_v2`](../../docs/core_catalog/bindings/db.lm2#L29341)
- [`db\sql\create_window_function`](../../docs/core_catalog/bindings/db.lm2#L29096)
- [`db\sql\declare_vtab`](../../docs/core_catalog/bindings/db.lm2#L30105) — Объявить схему виртуальной таблицы.
- [`db\sql\drop_modules`](../../docs/core_catalog/bindings/db.lm2#L30147) — Удалить ненужные реализации виртуальных таблиц.
- [`db\sql\enable_load_extension`](../../docs/core_catalog/bindings/db.lm2#L28030) — Разрешить или запретить загрузку расширений.
- [`db\sql\load_extension`](../../docs/core_catalog/bindings/db.lm2#L30222) — Загрузить расширение.
- [`db\sql\overload_function`](../../docs/core_catalog/bindings/db.lm2#L29018) — Перегрузить функцию для виртуальной таблицы.
- [`db\sql\reset_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L30675) — Сбросить автоматическую загрузку расширений.
- [`db\sql\vfs_find`](../../docs/core_catalog/bindings/db.lm2#L30632) — Работа с объектами виртуальной файловой системы.
- [`db\sql\vfs_register`](../../docs/core_catalog/bindings/db.lm2#L27959)
- [`db\sql\vfs_unregister`](../../docs/core_catalog/bindings/db.lm2#L29997)
- [`db\sql\vtab_collation`](../../docs/core_catalog/bindings/db.lm2#L27892) — Получить правила сравнения строк для ограничения виртуальной таблицы.
- [`db\sql\vtab_config`](../../docs/core_catalog/bindings/db.lm2#L28092) — Настроить интерфейс виртуальной таблицы.
- [`db\sql\vtab_distinct`](../../docs/core_catalog/bindings/db.lm2#L30002) — Проверить, использует ли запрос виртуальной таблицы `DISTINCT`.
- [`db\sql\vtab_in`](../../docs/core_catalog/bindings/db.lm2#L28160) — Распознавать и обрабатывать ограничения `IN` в `xBestIndex`.
- [`db\sql\vtab_in_first`](../../docs/core_catalog/bindings/db.lm2#L30536) — Найти все элементы справа от ограничения `IN`.
- [`db\sql\vtab_in_next`](../../docs/core_catalog/bindings/db.lm2#L30541)
- [`db\sql\vtab_nochange`](../../docs/core_catalog/bindings/db.lm2#L30007) — Определить, связан ли доступ к столбцу виртуальной таблицы с `UPDATE`.
- [`db\sql\vtab_on_conflict`](../../docs/core_catalog/bindings/db.lm2#L30012) — Получить политику разрешения конфликтов виртуальной таблицы.

[Все группы операторов](../operators.ru.md)
