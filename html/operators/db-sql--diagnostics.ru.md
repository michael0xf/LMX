# Диагностика и ресурсы

Диагностика и ресурсы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L30562) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L26258) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L27009) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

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

- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L37572)
- [`db\sql\PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L37578)
- [`db\sql\PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L37612)
- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L37676)
- [`db\sql\PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L37690)
- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L37716)
- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L37717)
- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L37719)
- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L37720)
- [`db\sql\dbd_error`](../../docs/core_catalog/bindings/db.lm2#L37838)
- [`db\sql\errcode`](../../docs/core_catalog/bindings/db.lm2#L37872) — Получить коды и сообщения ошибок.
- [`db\sql\errmsg`](../../docs/core_catalog/bindings/db.lm2#L37873)
- [`db\sql\errmsg16`](../../docs/core_catalog/bindings/db.lm2#L37874)
- [`db\sql\error_offset`](../../docs/core_catalog/bindings/db.lm2#L37875)
- [`db\sql\errstr`](../../docs/core_catalog/bindings/db.lm2#L37876)
- [`db\sql\extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L37880)
- [`db\sql\set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L37999) — Задать код и сообщение ошибки.
- [`db\sql\status`](../../docs/core_catalog/bindings/db.lm2#L38073) — Получить состояние SQLite во время выполнения.
- [`db\sql\status64`](../../docs/core_catalog/bindings/db.lm2#L38074)
- [`db\sql\str_errcode`](../../docs/core_catalog/bindings/db.lm2#L38088) — Получить состояние динамической строки.

### Отмена и завершение запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conn`, `cancelConn`, `cancel`, `errbuf`, `errbufsize` | Соединение/объект отмены и диагностика операции. errbuf с errbufsize предоставляет место для текста ошибки отмены. |

- [`db\sql\PQcancel`](../../docs/core_catalog/bindings/db.lm2#L37569)
- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L37570)
- [`db\sql\PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L37571)
- [`db\sql\PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L37573)
- [`db\sql\PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L37574)
- [`db\sql\PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L37576)
- [`db\sql\PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L37577)
- [`db\sql\PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L37598)
- [`db\sql\PQflush`](../../docs/core_catalog/bindings/db.lm2#L37626)
- [`db\sql\PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L37631)
- [`db\sql\PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L37689)
- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L37706)
- [`db\sql\interrupt`](../../docs/core_catalog/bindings/db.lm2#L37898) — Прервать длительный запрос.
- [`db\sql\is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L37899)

### Память и аллокаторы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `varargs`, `arg4`, `ptr`, `resetFlag` | У sqlite3_malloc arg1 — размер, у free — адрес, у realloc arg1/arg2 — адрес и новый размер. В printf-вариантах позиции задают формат, буфер и значения по сигнатуре метода. |

- [`db\sql\PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L37632)
- [`db\sql\free`](../../docs/core_catalog/bindings/db.lm2#L37887)
- [`db\sql\free_table`](../../docs/core_catalog/bindings/db.lm2#L37889)
- [`db\sql\malloc`](../../docs/core_catalog/bindings/db.lm2#L37925) — Управление выделением памяти.
- [`db\sql\malloc64`](../../docs/core_catalog/bindings/db.lm2#L37926)
- [`db\sql\memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L37927)
- [`db\sql\memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L37928)
- [`db\sql\memory_used`](../../docs/core_catalog/bindings/db.lm2#L37929) — Статистика распределителя памяти.
- [`db\sql\mprintf`](../../docs/core_catalog/bindings/db.lm2#L37930) — Форматировать строку.
- [`db\sql\mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L37932) — Работа с mutex.
- [`db\sql\mutex_free`](../../docs/core_catalog/bindings/db.lm2#L37934)
- [`db\sql\realloc`](../../docs/core_catalog/bindings/db.lm2#L37965)
- [`db\sql\realloc64`](../../docs/core_catalog/bindings/db.lm2#L37966)
- [`db\sql\release_memory`](../../docs/core_catalog/bindings/db.lm2#L37967) — Попытаться освободить память в куче.
- [`db\sql\snprintf`](../../docs/core_catalog/bindings/db.lm2#L38009)
- [`db\sql\str_free`](../../docs/core_catalog/bindings/db.lm2#L38090)
- [`db\sql\vmprintf`](../../docs/core_catalog/bindings/db.lm2#L38141)
- [`db\sql\vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L38142)

### Файловая подсистема и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `zDbName`, `op`, `arg4` | В sqlite3_file_control arg1 — соединение, zDbName — база, op — управляющая операция, arg4 — её данные. Mutex-методы принимают mutex в arg1; sqlite3_sleep — число миллисекунд. |

- [`db\sql\file_control`](../../docs/core_catalog/bindings/db.lm2#L37882) — Управлять файлами базы данных на низком уровне.
- [`db\sql\mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L37933)
- [`db\sql\mutex_held`](../../docs/core_catalog/bindings/db.lm2#L37935)
- [`db\sql\mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L37936)
- [`db\sql\mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L37937)
- [`db\sql\mutex_try`](../../docs/core_catalog/bindings/db.lm2#L37938)
- [`db\sql\sleep`](../../docs/core_catalog/bindings/db.lm2#L38003) — Ненадолго приостановить выполнение.

### Подготовка, описание и выполнение запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `handle`, `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `statement`, `sql`, `pStmt`, `zSql` | Текст SQL и подготовленный запрос. SQLite prepare получает nByte байтов, возвращает запрос через ppStmt, а pzTail указывает на оставшийся текст. |
| `res`, `args`, `nrows`, `nargs`, `result_buf`, `result_len`, `result_is_int`, `pazResult` | Аргументы запроса и места для результата: число изменённых строк, объект результата или плоская таблица SQLite с размерами. |
| `random` | Флаги подготовки, обработчик строк и его состояние; errmsg получает текст ошибки. Label именует подготовленный запрос APR, random выбирает способ доступа к строкам. |

- [`db\sql\PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L37603)
- [`db\sql\PQfn`](../../docs/core_catalog/bindings/db.lm2#L37628)
- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L37704)
- [`db\sql\dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L37851)
- [`db\sql\dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L37852)
- [`db\sql\dbd_pvbquery`](../../docs/core_catalog/bindings/db.lm2#L37856)
- [`db\sql\dbd_pvbselect`](../../docs/core_catalog/bindings/db.lm2#L37857)
- [`db\sql\dbd_pvquery`](../../docs/core_catalog/bindings/db.lm2#L37858)
- [`db\sql\dbd_pvselect`](../../docs/core_catalog/bindings/db.lm2#L37859)
- [`db\sql\dbd_select`](../../docs/core_catalog/bindings/db.lm2#L37861)
- [`db\sql\complete`](../../docs/core_catalog/bindings/db.lm2#L37809) — Проверить завершённость SQL-запроса.
- [`db\sql\complete16`](../../docs/core_catalog/bindings/db.lm2#L37810)
- [`db\sql\expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L37878)
- [`db\sql\expired`](../../docs/core_catalog/bindings/db.lm2#L37879)
- [`db\sql\get_table`](../../docs/core_catalog/bindings/db.lm2#L37893) — Выполнить запрос и получить таблицу результата.
- [`db\sql\incomplete`](../../docs/core_catalog/bindings/db.lm2#L37896)
- [`db\sql\normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L37940)
- [`db\sql\sql`](../../docs/core_catalog/bindings/db.lm2#L38013) — Получить текст SQL-запроса.

### Строковые буферы, кодировки и вывод

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `encoding`, `s`, `N`, `arg2`, `arg3`, `zIn`, `zFormat` | Строка или builder и формат/шаблон. В sqlite3_str_append arg1 — builder, zIn — добавляемые байты, N — их число; glob/like получают шаблон и сравниваемую строку. |
| `res`, `fout`, `fp`, `fillAlign`, `fieldSep`, `printHeader`, `quiet`, `colWidth` | Результат запроса, выходной файловый поток и настройки табличного вывода: разделитель, заголовок и ширина столбцов. |

- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L37605)
- [`db\sql\PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L37606)
- [`db\sql\PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L37611)
- [`db\sql\PQmblen`](../../docs/core_catalog/bindings/db.lm2#L37662)
- [`db\sql\PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L37663)
- [`db\sql\PQprint`](../../docs/core_catalog/bindings/db.lm2#L37680)
- [`db\sql\PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L37681)
- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L37947)
- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L37948)
- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L37949)
- [`db\sql\str_append`](../../docs/core_catalog/bindings/db.lm2#L38084)
- [`db\sql\str_appendall`](../../docs/core_catalog/bindings/db.lm2#L38085)
- [`db\sql\str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L38086)
- [`db\sql\str_appendf`](../../docs/core_catalog/bindings/db.lm2#L38087) — Добавить содержимое в динамическую строку.
- [`db\sql\str_finish`](../../docs/core_catalog/bindings/db.lm2#L38089) — Завершить построение динамической строки.
- [`db\sql\str_length`](../../docs/core_catalog/bindings/db.lm2#L38091)
- [`db\sql\str_new`](../../docs/core_catalog/bindings/db.lm2#L38092) — Создать объект динамической строки.
- [`db\sql\str_truncate`](../../docs/core_catalog/bindings/db.lm2#L38094)
- [`db\sql\str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L38096)
- [`db\sql\strglob`](../../docs/core_catalog/bindings/db.lm2#L38097) — Сопоставить строку с шаблоном glob.
- [`db\sql\stricmp`](../../docs/core_catalog/bindings/db.lm2#L38098) — Сравнить строки.
- [`db\sql\strlike`](../../docs/core_catalog/bindings/db.lm2#L38099) — Сопоставить строку с шаблоном `LIKE`.
- [`db\sql\strnicmp`](../../docs/core_catalog/bindings/db.lm2#L38100)

<a id="example-capi_167abcbd36f69441"></a>
#### Пример: `db\sql\PQmblen`

Измерение длины UTF-8-знака евро в начале корректной строки.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: db\sql\postgresql_libpq\prepared\PQmblen(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx#L67)

### Обработчики, пользовательские данные и tracing

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `proc`, `data`, `hook`, `xPreUpdate`, `xProfile`, `xAuth`, `xTrace`, `xCallback` | Обработчик события и его пользовательское состояние. Callback получает сведения об обновлении, авторизации, tracing или разблокировке согласно выбранному hook. |
| `arg1`, `arg3`, `arg2`, `arg4`, `N`, `flags`, `uMask`, `debug_port` | В hook-операциях SQLite arg1 — соединение, последующие позиции — callback и его состояние. Маска flags/uMask выбирает события; N задаёт интервал progress-handler. |

- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L37601)
- [`db\sql\PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L37656)
- [`db\sql\PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L37665)
- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L37687)
- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L37713)
- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L37718)
- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L37724)
- [`db\sql\PQtrace`](../../docs/core_catalog/bindings/db.lm2#L37735)
- [`db\sql\PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L37739)
- [`db\sql\get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L37891) — Вспомогательные данные SQL-функции.
- [`db\sql\get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L37892) — Клиентские данные соединения с базой данных.
- [`db\sql\preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L37959)
- [`db\sql\profile`](../../docs/core_catalog/bindings/db.lm2#L37962)
- [`db\sql\progress_handler`](../../docs/core_catalog/bindings/db.lm2#L37963)
- [`db\sql\rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L37993)
- [`db\sql\set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L37996) — Задать callback проверки прав при компиляции SQL.
- [`db\sql\set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L37997)
- [`db\sql\set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L37998)
- [`db\sql\trace`](../../docs/core_catalog/bindings/db.lm2#L38108)
- [`db\sql\trace_v2`](../../docs/core_catalog/bindings/db.lm2#L38109) — Задать обработчик трассировки SQL.
- [`db\sql\unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L38112) — Получить уведомление о снятии блокировки.
- [`db\sql\update_hook`](../../docs/core_catalog/bindings/db.lm2#L38113) — Задать callback уведомления об изменении данных.
- [`db\sql\user_data`](../../docs/core_catalog/bindings/db.lm2#L38118) — Получить пользовательские данные SQL-функции.

### Протокол, pipeline и режим обмена

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conn`, `res`, `field_num`, `buffer`, `nbytes`, `arg` | Соединение и режим обмена; buffer/nbytes передают порцию COPY. res/field_num выбирают поле результата для сведений о его исходной таблице. |

- [`db\sql\PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L37609)
- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L37610)
- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L37622)
- [`db\sql\PQftable`](../../docs/core_catalog/bindings/db.lm2#L37634)
- [`db\sql\PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L37635)
- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L37637)
- [`db\sql\PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L37658)
- [`db\sql\PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L37677)
- [`db\sql\PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L37686)
- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L37707)
- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L37726)

### Сериализация, файлы и состояние транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `db`, `zSchema`, `type`, `zValue`, `mFlags`, `pData`, `szDb`, `szBuf` | Схема базы и её байтовое представление. szDb — размер образа, szBuf — ёмкость буфера, piSize получает размер сериализации; mFlags задаёт режим использования памяти. |

- [`db\sql\autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L37745) — Задать callback, определяющий объём уплотнения при autovacuum.
- [`db\sql\database_file_object`](../../docs/core_catalog/bindings/db.lm2#L37824) — Получить файл базы данных, соответствующий журналу.
- [`db\sql\deserialize`](../../docs/core_catalog/bindings/db.lm2#L37868) — Десериализовать базу данных.
- [`db\sql\serialize`](../../docs/core_catalog/bindings/db.lm2#L37995) — Сериализовать базу данных.
- [`db\sql\txn_state`](../../docs/core_catalog/bindings/db.lm2#L38111) — Получить состояние транзакции базы данных.
- [`db\sql\win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L38156) — Настройка интерфейса для Win32.
- [`db\sql\win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L38157)
- [`db\sql\win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L38158)

### Пароли и инициализация TLS

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `user`, `passwd`, `conn`, `algorithm`, `do_init` | Пользователь, пароль и алгоритм для подготовки пароля PostgreSQL. do_init у PQinitSSL выбирает инициализацию TLS библиотекой. |

- [`db\sql\PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L37579)
- [`db\sql\PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L37607)
- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L37608)
- [`db\sql\PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L37655)

### Версия, инициализация и возможности

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `arg2`, `arg3`, `op`, `N`, `P`, `zPassPhrase`, `iErrCode` | Параметры конкретной служебной операции: sqlite3_randomness получает число байтов N и буфер P; keyword_check — текст и длину; log — код ошибки и формат. |

- [`db\sql\PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L37567)
- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L37659)
- [`db\sql\PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L37660)
- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L37688)
- [`db\sql\dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L37840)
- [`db\sql\dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L37842)
- [`db\sql\dbd_init`](../../docs/core_catalog/bindings/db.lm2#L37844)
- [`db\sql\dbd_name`](../../docs/core_catalog/bindings/db.lm2#L37845)
- [`db\sql\dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L37846)
- [`db\sql\activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L37741)
- [`db\sql\global_recover`](../../docs/core_catalog/bindings/db.lm2#L37894)
- [`db\sql\initialize`](../../docs/core_catalog/bindings/db.lm2#L37897) — Инициализировать библиотеку SQLite.
- [`db\sql\keyword_check`](../../docs/core_catalog/bindings/db.lm2#L37900)
- [`db\sql\keyword_count`](../../docs/core_catalog/bindings/db.lm2#L37901) — Проверка ключевых слов SQL.
- [`db\sql\keyword_name`](../../docs/core_catalog/bindings/db.lm2#L37902)
- [`db\sql\libversion`](../../docs/core_catalog/bindings/db.lm2#L37904)
- [`db\sql\libversion_number`](../../docs/core_catalog/bindings/db.lm2#L37905)
- [`db\sql\log`](../../docs/core_catalog/bindings/db.lm2#L37924) — Записать сообщение в журнал ошибок.
- [`db\sql\msize`](../../docs/core_catalog/bindings/db.lm2#L37931)
- [`db\sql\os_end`](../../docs/core_catalog/bindings/db.lm2#L37944)
- [`db\sql\os_init`](../../docs/core_catalog/bindings/db.lm2#L37945)
- [`db\sql\preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L37957)
- [`db\sql\preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L37958)
- [`db\sql\preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L37960)
- [`db\sql\preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L37961)
- [`db\sql\randomness`](../../docs/core_catalog/bindings/db.lm2#L37964) — Сгенерировать псевдослучайные числа.
- [`db\sql\shutdown`](../../docs/core_catalog/bindings/db.lm2#L38002)
- [`db\sql\sourceid`](../../docs/core_catalog/bindings/db.lm2#L38012)
- [`db\sql\system_errno`](../../docs/core_catalog/bindings/db.lm2#L38101) — Получить низкоуровневый системный код ошибки.
- [`db\sql\test_control`](../../docs/core_catalog/bindings/db.lm2#L38103) — Управление тестированием.
- [`db\sql\thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L38104)
- [`db\sql\threadsafe`](../../docs/core_catalog/bindings/db.lm2#L38105) — Проверить поддержку безопасной работы библиотеки из нескольких потоков.

<a id="example-capi_606884d65faa1050"></a>
#### Пример: `db\sql\libversion_number`

Чтение точного номера версии SQLite.

```lmx
Examples:
    usage:
        return: int
        run:
            return: db\sql\libversion_number()
```

В проверке примера ожидается: `3054001`.

[Пример на LMX](../../docs/core_catalog/bindings/base_sqlite3.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/base_sqlite3.help.lmx#L58)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
