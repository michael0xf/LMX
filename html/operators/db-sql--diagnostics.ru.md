# Диагностика и ресурсы

Диагностика и ресурсы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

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

- `db\sql\PQcancelErrorMessage`
- `db\sql\PQcancelStatus`
- `db\sql\PQerrorMessage`
- `db\sql\PQpipelineStatus`
- `db\sql\PQresStatus`
- `db\sql\PQsetErrorContextVisibility`
- `db\sql\PQsetErrorVerbosity`
- `db\sql\PQsetNoticeProcessor`
- `db\sql\PQsetNoticeReceiver`
- `db\sql\apr_dbd_error`
- `db\sql\sqlite3_errcode` — Получить коды и сообщения ошибок.
- `db\sql\sqlite3_errmsg`
- `db\sql\sqlite3_errmsg16`
- `db\sql\sqlite3_error_offset`
- `db\sql\sqlite3_errstr`
- `db\sql\sqlite3_extended_errcode`
- `db\sql\sqlite3_set_errmsg` — Задать код и сообщение ошибки.
- `db\sql\sqlite3_status` — Получить состояние SQLite во время выполнения.
- `db\sql\sqlite3_status64`
- `db\sql\sqlite3_str_errcode` — Получить состояние динамической строки.

### Отмена и завершение запроса

- `db\sql\PQcancel`
- `db\sql\PQcancelBlocking`
- `db\sql\PQcancelCreate`
- `db\sql\PQcancelFinish`
- `db\sql\PQcancelPoll`
- `db\sql\PQcancelSocket`
- `db\sql\PQcancelStart`
- `db\sql\PQconsumeInput`
- `db\sql\PQflush`
- `db\sql\PQfreeCancel`
- `db\sql\PQrequestCancel`
- `db\sql\PQsendFlushRequest`
- `db\sql\sqlite3_interrupt` — Прервать длительный запрос.
- `db\sql\sqlite3_is_interrupted`

### Память и аллокаторы

- `db\sql\PQfreemem`
- `db\sql\sqlite3_free`
- `db\sql\sqlite3_free_table`
- `db\sql\sqlite3_malloc` — Управление выделением памяти.
- `db\sql\sqlite3_malloc64`
- `db\sql\sqlite3_memory_alarm`
- `db\sql\sqlite3_memory_highwater`
- `db\sql\sqlite3_memory_used` — Статистика распределителя памяти.
- `db\sql\sqlite3_mprintf` — Форматировать строку.
- `db\sql\sqlite3_mutex_alloc` — Работа с mutex.
- `db\sql\sqlite3_mutex_free`
- `db\sql\sqlite3_realloc`
- `db\sql\sqlite3_realloc64`
- `db\sql\sqlite3_release_memory` — Попытаться освободить память в куче.
- `db\sql\sqlite3_snprintf`
- `db\sql\sqlite3_str_free`
- `db\sql\sqlite3_vmprintf`
- `db\sql\sqlite3_vsnprintf`

### Файловая подсистема и синхронизация

- `db\sql\sqlite3_file_control` — Управлять файлами базы данных на низком уровне.
- `db\sql\sqlite3_mutex_enter`
- `db\sql\sqlite3_mutex_held`
- `db\sql\sqlite3_mutex_leave`
- `db\sql\sqlite3_mutex_notheld`
- `db\sql\sqlite3_mutex_try`
- `db\sql\sqlite3_sleep` — Ненадолго приостановить выполнение.

### Подготовка, описание и выполнение запроса

- `db\sql\PQdescribePortal`
- `db\sql\PQfn`
- `db\sql\PQsendDescribePortal`
- `db\sql\apr_dbd_pbquery`
- `db\sql\apr_dbd_pbselect`
- `db\sql\apr_dbd_pvbquery`
- `db\sql\apr_dbd_pvbselect`
- `db\sql\apr_dbd_pvquery`
- `db\sql\apr_dbd_pvselect`
- `db\sql\apr_dbd_select`
- `db\sql\sqlite3_complete` — Проверить завершённость SQL-запроса.
- `db\sql\sqlite3_complete16`
- `db\sql\sqlite3_expanded_sql`
- `db\sql\sqlite3_expired`
- `db\sql\sqlite3_get_table` — Выполнить запрос и получить таблицу результата.
- `db\sql\sqlite3_incomplete`
- `db\sql\sqlite3_normalized_sql`
- `db\sql\sqlite3_sql` — Получить текст SQL-запроса.

### Строковые буферы, кодировки и вывод

- `db\sql\PQdisplayTuples`
- `db\sql\PQdsplen`
- `db\sql\PQenv2encoding`
- `db\sql\PQmblen`
- `db\sql\PQmblenBounded`
- `db\sql\PQprint`
- `db\sql\PQprintTuples`
- `db\sql\pg_char_to_encoding`
- `db\sql\pg_encoding_to_char`
- `db\sql\pg_valid_server_encoding_id`
- `db\sql\sqlite3_str_append`
- `db\sql\sqlite3_str_appendall`
- `db\sql\sqlite3_str_appendchar`
- `db\sql\sqlite3_str_appendf` — Добавить содержимое в динамическую строку.
- `db\sql\sqlite3_str_finish` — Завершить построение динамической строки.
- `db\sql\sqlite3_str_length`
- `db\sql\sqlite3_str_new` — Создать объект динамической строки.
- `db\sql\sqlite3_str_truncate`
- `db\sql\sqlite3_str_vappendf`
- `db\sql\sqlite3_strglob` — Сопоставить строку с шаблоном glob.
- `db\sql\sqlite3_stricmp` — Сравнить строки.
- `db\sql\sqlite3_strlike` — Сопоставить строку с шаблоном `LIKE`.
- `db\sql\sqlite3_strnicmp`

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

- `db\sql\PQdefaultAuthDataHook`
- `db\sql\PQinstanceData`
- `db\sql\PQnotifies`
- `db\sql\PQregisterEventProc`
- `db\sql\PQsetAuthDataHook`
- `db\sql\PQsetInstanceData`
- `db\sql\PQsetTraceFlags`
- `db\sql\PQtrace`
- `db\sql\PQuntrace`
- `db\sql\sqlite3_get_auxdata` — Вспомогательные данные SQL-функции.
- `db\sql\sqlite3_get_clientdata` — Клиентские данные соединения с базой данных.
- `db\sql\sqlite3_preupdate_hook`
- `db\sql\sqlite3_profile`
- `db\sql\sqlite3_progress_handler`
- `db\sql\sqlite3_rtree_geometry_callback`
- `db\sql\sqlite3_set_authorizer` — Задать callback проверки прав при компиляции SQL.
- `db\sql\sqlite3_set_auxdata`
- `db\sql\sqlite3_set_clientdata`
- `db\sql\sqlite3_trace`
- `db\sql\sqlite3_trace_v2` — Задать обработчик трассировки SQL.
- `db\sql\sqlite3_unlock_notify` — Получить уведомление о снятии блокировки.
- `db\sql\sqlite3_update_hook` — Задать callback уведомления об изменении данных.
- `db\sql\sqlite3_user_data` — Получить пользовательские данные SQL-функции.

### Протокол, pipeline и режим обмена

- `db\sql\PQendcopy`
- `db\sql\PQenterPipelineMode`
- `db\sql\PQexitPipelineMode`
- `db\sql\PQftable`
- `db\sql\PQftablecol`
- `db\sql\PQfullProtocolVersion`
- `db\sql\PQisnonblocking`
- `db\sql\PQpipelineSync`
- `db\sql\PQputnbytes`
- `db\sql\PQsendPipelineSync`
- `db\sql\PQsetnonblocking`

### Сериализация, файлы и состояние транзакции

- `db\sql\sqlite3_autovacuum_pages` — Задать callback, определяющий объём уплотнения при autovacuum.
- `db\sql\sqlite3_database_file_object` — Получить файл базы данных, соответствующий журналу.
- `db\sql\sqlite3_deserialize` — Десериализовать базу данных.
- `db\sql\sqlite3_serialize` — Сериализовать базу данных.
- `db\sql\sqlite3_txn_state` — Получить состояние транзакции базы данных.
- `db\sql\sqlite3_win32_set_directory` — Настройка интерфейса для Win32.
- `db\sql\sqlite3_win32_set_directory16`
- `db\sql\sqlite3_win32_set_directory8`

### Пароли и инициализация TLS

- `db\sql\PQchangePassword`
- `db\sql\PQencryptPassword`
- `db\sql\PQencryptPasswordConn`
- `db\sql\PQinitSSL`

### Версия, инициализация и возможности

- `db\sql\PQbackendPID`
- `db\sql\PQisthreadsafe`
- `db\sql\PQlibVersion`
- `db\sql\PQregisterThreadLock`
- `db\sql\apr_dbd_get_driver`
- `db\sql\apr_dbd_get_name`
- `db\sql\apr_dbd_init`
- `db\sql\apr_dbd_name`
- `db\sql\apr_dbd_native_handle`
- `db\sql\sqlite3_activate_cerod`
- `db\sql\sqlite3_global_recover`
- `db\sql\sqlite3_initialize` — Инициализировать библиотеку SQLite.
- `db\sql\sqlite3_keyword_check`
- `db\sql\sqlite3_keyword_count` — Проверка ключевых слов SQL.
- `db\sql\sqlite3_keyword_name`
- `db\sql\sqlite3_libversion`
- `db\sql\sqlite3_libversion_number`
- `db\sql\sqlite3_log` — Записать сообщение в журнал ошибок.
- `db\sql\sqlite3_msize`
- `db\sql\sqlite3_os_end`
- `db\sql\sqlite3_os_init`
- `db\sql\sqlite3_preupdate_count`
- `db\sql\sqlite3_preupdate_depth`
- `db\sql\sqlite3_preupdate_new`
- `db\sql\sqlite3_preupdate_old`
- `db\sql\sqlite3_randomness` — Сгенерировать псевдослучайные числа.
- `db\sql\sqlite3_shutdown`
- `db\sql\sqlite3_sourceid`
- `db\sql\sqlite3_system_errno` — Получить низкоуровневый системный код ошибки.
- `db\sql\sqlite3_test_control` — Управление тестированием.
- `db\sql\sqlite3_thread_cleanup`
- `db\sql\sqlite3_threadsafe` — Проверить поддержку безопасной работы библиотеки из нескольких потоков.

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
