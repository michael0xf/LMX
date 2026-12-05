# Диагностика и ресурсы

Диагностика и ресурсы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-diagnostics"></a>
## Диагностика и ресурсы

Коды и сообщения ошибок читают из того объекта, где выполнялась операция. Отмена запроса, настройка ресурсов и сведения о версии дополняют диагностику, но не заменяют проверку результата самого вызова.

### Коды, сообщения и статусы

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `conn`, `db`, `cancelConn`, `errnum`, `errcode`, `zErrMsg` | Соединение/объект отмены и диагностика операции. errbuf с errbufsize предоставляет место для текста ошибки отмены. |
| `op`, `pCurrent`, `pHighwater`, `resetFlag`, `status`, `verbosity`, `show_context` | Код измеряемого показателя, места для текущего/пикового значения и флаг сброса пика; verbosity/show_context выбирают подробность сообщения. |

- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1798)
- [`db\sql\PQcancelStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1870)
- [`db\sql\PQerrorMessage`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2291)
- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3072)
- [`db\sql\PQresStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3259)
- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3602)
- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3615)
- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3642)
- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3656)
- [`db\sql\apr_dbd_error`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4131)
- [`db\sql\sqlite3_errcode`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4632) — Получить коды и сообщения ошибок.
- [`db\sql\sqlite3_errmsg`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4644)
- [`db\sql\sqlite3_errmsg16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4656)
- [`db\sql\sqlite3_error_offset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4668)
- [`db\sql\sqlite3_errstr`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4680)
- [`db\sql\sqlite3_extended_errcode`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4732)
- [`db\sql\sqlite3_set_errmsg`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5965) — Задать код и сообщение ошибки.
- [`db\sql\sqlite3_status`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6122) — Получить состояние SQLite во время выполнения.
- [`db\sql\sqlite3_status64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6137)
- [`db\sql\sqlite3_str_errcode`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6325) — Получить состояние динамической строки.

### Отмена и завершение запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conn`, `cancelConn`, `cancel`, `errbuf`, `errbufsize` | Соединение/объект отмены и диагностика операции. errbuf с errbufsize предоставляет место для текста ошибки отмены. |

- [`db\sql\PQcancel`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1760)
- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1774)
- [`db\sql\PQcancelCreate`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1786)
- [`db\sql\PQcancelFinish`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1810)
- [`db\sql\PQcancelPoll`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1822)
- [`db\sql\PQcancelSocket`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1846)
- [`db\sql\PQcancelStart`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1858)
- [`db\sql\PQconsumeInput`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2118)
- [`db\sql\PQflush`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2490)
- [`db\sql\PQfreeCancel`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2559)
- [`db\sql\PQrequestCancel`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3247)
- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3462)
- [`db\sql\sqlite3_interrupt`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4935) — Прервать длительный запрос.
- [`db\sql\sqlite3_is_interrupted`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4947)

### Память и аллокаторы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `varargs`, `arg4`, `ptr`, `resetFlag` | У sqlite3_malloc arg1 — размер, у free — адрес, у realloc arg1/arg2 — адрес и новый размер. В printf-вариантах позиции задают формат, буфер и значения по сигнатуре метода. |

- [`db\sql\PQfreemem`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2571)
- [`db\sql\sqlite3_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4820)
- [`db\sql\sqlite3_free_table`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4844)
- [`db\sql\sqlite3_malloc`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5052) — Управление выделением памяти.
- [`db\sql\sqlite3_malloc64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5064)
- [`db\sql\sqlite3_memory_alarm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5076)
- [`db\sql\sqlite3_memory_highwater`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5090)
- [`db\sql\sqlite3_memory_used`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5102) — Статистика распределителя памяти.
- [`db\sql\sqlite3_mprintf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5113) — Форматировать строку.
- [`db\sql\sqlite3_mutex_alloc`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5138) — Работа с mutex.
- [`db\sql\sqlite3_mutex_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5162)
- [`db\sql\sqlite3_realloc`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5520)
- [`db\sql\sqlite3_realloc64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5533)
- [`db\sql\sqlite3_release_memory`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3231) — Попытаться освободить память в куче.
- [`db\sql\sqlite3_snprintf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6072)
- [`db\sql\sqlite3_str_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6349)
- [`db\sql\sqlite3_vmprintf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6974)
- [`db\sql\sqlite3_vsnprintf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6987)

### Файловая подсистема и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `zDbName`, `op`, `arg4` | В sqlite3_file_control arg1 — соединение, zDbName — база, op — управляющая операция, arg4 — её данные. Mutex-методы принимают mutex в arg1; sqlite3_sleep — число миллисекунд. |

- [`db\sql\sqlite3_file_control`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4757) — Управлять файлами базы данных на низком уровне.
- [`db\sql\sqlite3_mutex_enter`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5150)
- [`db\sql\sqlite3_mutex_held`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5174)
- [`db\sql\sqlite3_mutex_leave`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5186)
- [`db\sql\sqlite3_mutex_notheld`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5198)
- [`db\sql\sqlite3_mutex_try`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5210)
- [`db\sql\sqlite3_sleep`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3250) — Ненадолго приостановить выполнение.

### Подготовка, описание и выполнение запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `handle`, `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `statement`, `sql`, `pStmt`, `zSql` | Текст SQL и подготовленный запрос. SQLite prepare получает nByte байтов, возвращает запрос через ppStmt, а pzTail указывает на оставшийся текст. |
| `res`, `args`, `nrows`, `nargs`, `result_buf`, `result_len`, `result_is_int`, `pazResult` | Аргументы запроса и места для результата: число изменённых строк, объект результата или плоская таблица SQLite с размерами. |
| `random` | Флаги подготовки, обработчик строк и его состояние; errmsg получает текст ошибки. Label именует подготовленный запрос APR, random выбирает способ доступа к строкам. |

- [`db\sql\PQdescribePortal`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2183)
- [`db\sql\PQfn`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2515)
- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3436)
- [`db\sql\apr_dbd_pbquery`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4312)
- [`db\sql\apr_dbd_pbselect`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4329)
- [`db\sql\apr_dbd_pvbquery`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4401)
- [`db\sql\apr_dbd_pvbselect`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4418)
- [`db\sql\apr_dbd_pvquery`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4436)
- [`db\sql\apr_dbd_pvselect`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4453)
- [`db\sql\apr_dbd_select`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4486)
- [`db\sql\sqlite3_complete`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4195) — Проверить завершённость SQL-запроса.
- [`db\sql\sqlite3_complete16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4207)
- [`db\sql\sqlite3_expanded_sql`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4708)
- [`db\sql\sqlite3_expired`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4720)
- [`db\sql\sqlite3_get_table`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4894) — Выполнить запрос и получить таблицу результата.
- [`db\sql\sqlite3_incomplete`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4923)
- [`db\sql\sqlite3_normalized_sql`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5235)
- [`db\sql\sqlite3_sql`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6110) — Получить текст SQL-запроса.

### Строковые буферы, кодировки и вывод

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `encoding`, `s`, `N`, `arg2`, `arg3`, `zIn`, `zFormat` | Строка или builder и формат/шаблон. В sqlite3_str_append arg1 — builder, zIn — добавляемые байты, N — их число; glob/like получают шаблон и сравниваемую строку. |
| `res`, `fout`, `fp`, `fillAlign`, `fieldSep`, `printHeader`, `quiet`, `colWidth` | Результат запроса, выходной файловый поток и настройки табличного вывода: разделитель, заголовок и ширина столбцов. |

- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2209)
- [`db\sql\PQdsplen`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2226)
- [`db\sql\PQenv2encoding`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1693)
- [`db\sql\PQmblen`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2898)
- [`db\sql\PQmblenBounded`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2911)
- [`db\sql\PQprint`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3124)
- [`db\sql\PQprintTuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3138)
- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4152)
- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4164)
- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1726)
- [`db\sql\sqlite3_str_append`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6270)
- [`db\sql\sqlite3_str_appendall`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6284)
- [`db\sql\sqlite3_str_appendchar`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6297)
- [`db\sql\sqlite3_str_appendf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6311) — Добавить содержимое в динамическую строку.
- [`db\sql\sqlite3_str_finish`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6337) — Завершить построение динамической строки.
- [`db\sql\sqlite3_str_length`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6361)
- [`db\sql\sqlite3_str_new`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6373) — Создать объект динамической строки.
- [`db\sql\sqlite3_str_truncate`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6397)
- [`db\sql\sqlite3_str_vappendf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6422)
- [`db\sql\sqlite3_strglob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6436) — Сопоставить строку с шаблоном glob.
- [`db\sql\sqlite3_stricmp`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6449) — Сравнить строки.
- [`db\sql\sqlite3_strlike`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6462) — Сопоставить строку с шаблоном `LIKE`.
- [`db\sql\sqlite3_strnicmp`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6476)

<a id="example-capi_167abcbd36f69441"></a>
#### Пример: `db\sql\PQmblen`

Измерение длины UTF-8-знака евро в начале корректной строки.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_postgresql_postgresql_libpq\capi_167abcbd36f69441(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_s` | Доступная для чтения UTF-8-строка с завершающим NUL, начинающаяся байтами `E2 82 AC` для `U+20AC`. |
| `arg_encoding` | `6` — Закреплённый идентификатор кодировки PostgreSQL `PG_UTF8`. |

Условия примера:

- Передайте корректный полный символ UTF-8. `PQmblen` определяет длину, но не проверяет корректность всей строки.
- Вспомогательная функция заимствует входную строку и не сохраняет указатель.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx#L66)

### Обработчики, пользовательские данные и tracing

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `proc`, `data`, `hook`, `xPreUpdate`, `xProfile`, `xAuth`, `xTrace`, `xCallback` | Обработчик события и его пользовательское состояние. Callback получает сведения об обновлении, авторизации, tracing или разблокировке согласно выбранному hook. |
| `arg1`, `arg3`, `arg2`, `arg4`, `N`, `flags`, `uMask`, `debug_port` | В hook-операциях SQLite arg1 — соединение, последующие позиции — callback и его состояние. Маска flags/uMask выбирает события; N задаёт интервал progress-handler. |

- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2155)
- [`db\sql\PQinstanceData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2848)
- [`db\sql\PQnotifies`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2936)
- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3220)
- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3564)
- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3628)
- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3708)
- [`db\sql\PQtrace`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3857)
- [`db\sql\PQuntrace`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3907)
- [`db\sql\sqlite3_get_auxdata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4868) — Вспомогательные данные SQL-функции.
- [`db\sql\sqlite3_get_clientdata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4881) — Клиентские данные соединения с базой данных.
- [`db\sql\sqlite3_preupdate_hook`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5436)
- [`db\sql\sqlite3_profile`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5478)
- [`db\sql\sqlite3_progress_handler`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5492)
- [`db\sql\sqlite3_rtree_geometry_callback`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5875)
- [`db\sql\sqlite3_set_authorizer`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5921) — Задать callback проверки прав при компиляции SQL.
- [`db\sql\sqlite3_set_auxdata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5935)
- [`db\sql\sqlite3_set_clientdata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5950)
- [`db\sql\sqlite3_trace`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6559)
- [`db\sql\sqlite3_trace_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6573) — Задать обработчик трассировки SQL.
- [`db\sql\sqlite3_unlock_notify`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6614) — Получить уведомление о снятии блокировки.
- [`db\sql\sqlite3_update_hook`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6628) — Задать callback уведомления об изменении данных.
- [`db\sql\sqlite3_user_data`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6696) — Получить пользовательские данные SQL-функции.

### Протокол, pipeline и режим обмена

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conn`, `res`, `field_num`, `buffer`, `nbytes`, `arg` | Соединение и режим обмена; buffer/nbytes передают порцию COPY. res/field_num выбирают поле результата для сведений о его исходной таблице. |

- [`db\sql\PQendcopy`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2267)
- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2279)
- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2440)
- [`db\sql\PQftable`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2596)
- [`db\sql\PQftablecol`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2609)
- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2635)
- [`db\sql\PQisnonblocking`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2873)
- [`db\sql\PQpipelineSync`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3084)
- [`db\sql\PQputnbytes`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3206)
- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3474)
- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3739)

### Сериализация, файлы и состояние транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `db`, `zSchema`, `type`, `zValue`, `mFlags`, `pData`, `szDb`, `szBuf` | Схема базы и её байтовое представление. szDb — размер образа, szBuf — ёмкость буфера, piSize получает размер сериализации; mFlags задаёт режим использования памяти. |

- [`db\sql\sqlite3_autovacuum_pages`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3327) — Задать callback, определяющий объём уплотнения при autovacuum.
- [`db\sql\sqlite3_database_file_object`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4431) — Получить файл базы данных, соответствующий журналу.
- [`db\sql\sqlite3_deserialize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4589) — Десериализовать базу данных.
- [`db\sql\sqlite3_serialize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5906) — Сериализовать базу данных.
- [`db\sql\sqlite3_txn_state`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6601) — Получить состояние транзакции базы данных.
- [`db\sql\sqlite3_win32_set_directory`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7175) — Настройка интерфейса для Win32.
- [`db\sql\sqlite3_win32_set_directory16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7188)
- [`db\sql\sqlite3_win32_set_directory8`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7201)

### Пароли и инициализация TLS

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `user`, `passwd`, `conn`, `algorithm`, `do_init` | Пользователь, пароль и алгоритм для подготовки пароля PostgreSQL. do_init у PQinitSSL выбирает инициализацию TLS библиотекой. |

- [`db\sql\PQchangePassword`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1882)
- [`db\sql\PQencryptPassword`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2239)
- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2252)
- [`db\sql\PQinitSSL`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1707)

### Версия, инициализация и возможности

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `arg2`, `arg3`, `op`, `N`, `P`, `zPassPhrase`, `iErrCode` | Параметры конкретной служебной операции: sqlite3_randomness получает число байтов N и буфер P; keyword_check — текст и длину; log — код ошибки и формат. |

- [`db\sql\PQbackendPID`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1736)
- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1714)
- [`db\sql\PQlibVersion`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1720)
- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3235)
- [`db\sql\apr_dbd_get_driver`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4160)
- [`db\sql\apr_dbd_get_name`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4188)
- [`db\sql\apr_dbd_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4218)
- [`db\sql\apr_dbd_name`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4230)
- [`db\sql\apr_dbd_native_handle`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4242)
- [`db\sql\sqlite3_activate_cerod`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3278)
- [`db\sql\sqlite3_global_recover`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3195)
- [`db\sql\sqlite3_initialize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3201) — Инициализировать библиотеку SQLite.
- [`db\sql\sqlite3_keyword_check`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4959)
- [`db\sql\sqlite3_keyword_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3207) — Проверка ключевых слов SQL.
- [`db\sql\sqlite3_keyword_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4972)
- [`db\sql\sqlite3_libversion`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4998)
- [`db\sql\sqlite3_libversion_number`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3213)
- [`db\sql\sqlite3_log`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5038) — Записать сообщение в журнал ошибок.
- [`db\sql\sqlite3_msize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5126)
- [`db\sql\sqlite3_os_end`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3219)
- [`db\sql\sqlite3_os_init`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3225)
- [`db\sql\sqlite3_preupdate_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5412)
- [`db\sql\sqlite3_preupdate_depth`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5424)
- [`db\sql\sqlite3_preupdate_new`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5450)
- [`db\sql\sqlite3_preupdate_old`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5464)
- [`db\sql\sqlite3_randomness`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5507) — Сгенерировать псевдослучайные числа.
- [`db\sql\sqlite3_shutdown`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3244)
- [`db\sql\sqlite3_sourceid`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6099)
- [`db\sql\sqlite3_system_errno`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6490) — Получить низкоуровневый системный код ошибки.
- [`db\sql\sqlite3_test_control`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6522) — Управление тестированием.
- [`db\sql\sqlite3_thread_cleanup`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3265)
- [`db\sql\sqlite3_threadsafe`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3270) — Проверить поддержку безопасной работы библиотеки из нескольких потоков.

<a id="example-capi_606884d65faa1050"></a>
#### Пример: `db\sql\sqlite3_libversion_number`

Чтение точного номера версии SQLite.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_606884d65faa1050\invoke()
```

В проверке примера ожидается: `3054001`.

[Пример на LMX](../../docs/core_catalog/bindings/base_sqlite3.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/base_sqlite3.help.lmx#L56)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
