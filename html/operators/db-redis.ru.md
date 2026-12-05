# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

Группа: `db\redis`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| hiredis | [Справка](../../docs/core_catalog/bindings/databases_hiredis.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_hiredis.lm3) | Форматирование Redis/RESP, пошаговый разбор и операции соединения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

## Содержание

- [Соединения и параметры](#purpose-connection)
- [Команды и аргументы](#purpose-commands)
- [Ответы и разбор протокола](#purpose-replies)
- [Асинхронные события и callback](#purpose-async)
- [Строки и буферы](#purpose-strings)
- [Служебные операции](#purpose-resources)

<a id="purpose-connection"></a>
## Соединения и параметры

Синхронный контекст выполняет команды с ожиданием ответа. Асинхронный контекст подключают к циклу событий; callbacks сообщают о подключении, отключении и ответах.

### Асинхронное подключение

- `db\redis\redisAsyncConnect`
- `db\redis\redisAsyncConnectBind`
- `db\redis\redisAsyncConnectBindWithReuse`
- `db\redis\redisAsyncConnectUnix`
- `db\redis\redisAsyncConnectWithOptions`
- `db\redis\redisAsyncDisconnect`
- `db\redis\redisAsyncHandleTimeout`
- `db\redis\redisAsyncSetConnectCallback`
- `db\redis\redisAsyncSetConnectCallbackNC`
- `db\redis\redisAsyncSetDisconnectCallback`
- `db\redis\redisAsyncSetTimeout`
- `db\redis\redisConnectUnixWithTimeout`
- `db\redis\redisConnectWithTimeout`
- `db\redis\redisContextSetTcpUserTimeout`
- `db\redis\redisContextSetTimeout`
- `db\redis\redisLibevSetTimeout`
- `db\redis\redisLibevTimeout`
- `db\redis\redisLibeventSetTimeout`
- `db\redis\redisLibhvSetTimeout`
- `db\redis\redisLibhvTimeout`
- `db\redis\redisLibsdeventSetTimeout`
- `db\redis\redisLibsdeventTimeoutHandler`
- `db\redis\redisLibuvSetTimeout`
- `db\redis\redisLibuvTimeout`
- `db\redis\redisModuleSetTimeout`
- `db\redis\redisModuleTimeout`
- `db\redis\redisSetTcpUserTimeout`
- `db\redis\redisSetTimeout`

### Создание и настройка соединения

- `db\redis\redisCheckConnectDone`
- `db\redis\redisConnect`
- `db\redis\redisConnectBindNonBlock`
- `db\redis\redisConnectBindNonBlockWithReuse`
- `db\redis\redisConnectFd`
- `db\redis\redisConnectNonBlock`
- `db\redis\redisConnectUnix`
- `db\redis\redisConnectUnixNonBlock`
- `db\redis\redisConnectWithOptions`
- `db\redis\redisInitiateSSL` — Начать согласование SSL/TLS для заданного объекта OpenSSL SSL.
- `db\redis\redisInitiateSSLWithContext` — Включить SSL для существующего `redisContext`.
- `db\redis\redisReconnect` — Повторно подключить заданный контекст по сохранённым параметрам.

### Транспорт и привязка к циклу событий

- `db\redis\redisContextConnectBindTcp`
- `db\redis\redisContextConnectTcp`
- `db\redis\redisContextConnectUnix`
- `db\redis\redisCreateSSLContext`
- `db\redis\redisCreateSSLContextWithOptions` — Инициализировать контекст OpenSSL для установления SSL-соединений.
- `db\redis\redisFreeSSLContext` — Освободить ранее созданный контекст OpenSSL.
- `db\redis\redisInitOpenSSL` — Инициализировать библиотеку OpenSSL.
- `db\redis\redisSSLContextGetError`
- `db\redis\win32_bind`
- `db\redis\win32_connect`

<a id="purpose-commands"></a>
## Команды и аргументы

Команду задают строкой формата или массивом аргументов с длинами. Append добавляет её в выходной буфер, а Command выполняет отправку и получение ответа по контракту выбранного контекста.

- `db\redis\redisAppendCommand`
- `db\redis\redisAppendCommandArgv`
- `db\redis\redisAppendFormattedCommand`
- `db\redis\redisAsyncCommand`
- `db\redis\redisAsyncCommandArgv`
- `db\redis\redisAsyncFormattedCommand`
- `db\redis\redisCommand`
- `db\redis\redisCommandArgv`
- `db\redis\redisFormatCommand`
- `db\redis\redisFormatCommandArgv`
- `db\redis\redisFormatSdsCommandArgv`
- `db\redis\redisFreeCommand`
- `db\redis\redisFreeSdsCommand`
- `db\redis\redisvAppendCommand`
- `db\redis\redisvAsyncCommand`
- `db\redis\redisvCommand`
- `db\redis\redisvFormatCommand`

<a id="example-capi_4a84191e1a0e863d"></a>
### Пример: `db\redis\redisFormatSdsCommandArgv`

Сериализация команды PING из одного аргумента и проверка точного числа байтов RESP.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_databases_hiredis\capi_4a84191e1a0e863d(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `target` | Доступная для записи выходная ячейка `sds`, первоначально равная нативный `null`; получает выделенную команду с передачей владения. |
| `argc` | `1` — Число аргументов. |
| `argv` | Нативный массив указателей с одной строкой `PING`, завершённой нулём. |
| `argvlen` | Доступный для чтения нативный массив `size_t` `[4]` с точной длиной аргумента в байтах. |

Условия примера:

- После просмотра команды освободите её через `redisFreeSdsCommand`. Пример не открывает соединение Redis.

В проверке примера ожидается: `14`.

[Пример на LMX](../../docs/core_catalog/bindings/databases_hiredis.help.lmx#L59) · [Тест на LMX](../../docs/core_catalog/bindings/databases_hiredis.help.lmx#L81)

<a id="purpose-replies"></a>
## Ответы и разбор протокола

RESP-парсер принимает порции байтов и собирает дерево ответа. Численные помощники разбирают текстовые числа, а полученный ответ освобождают после чтения его полей.

### Чтение текстовых чисел

- `db\redis\ffc_parse_double`
- `db\redis\ffc_parse_double_simple`
- `db\redis\ffc_parse_float`
- `db\redis\ffc_parse_float_simple`
- `db\redis\ffc_parse_i32`
- `db\redis\ffc_parse_i32_simple`
- `db\redis\ffc_parse_i64`
- `db\redis\ffc_parse_i64_simple`
- `db\redis\ffc_parse_json_number`
- `db\redis\ffc_parse_options_default`
- `db\redis\ffc_parse_u32`
- `db\redis\ffc_parse_u32_simple`
- `db\redis\ffc_parse_u64`
- `db\redis\ffc_parse_u64_simple`

### Потоковый разбор RESP

- `db\redis\redisReaderCreate`
- `db\redis\redisReaderCreateWithFunctions`
- `db\redis\redisReaderFeed`
- `db\redis\redisReaderFree`
- `db\redis\redisReaderGetReply`

### Ответы и передача входных байтов

- `db\redis\freeReplyObject`
- `db\redis\redisAeAddRead`
- `db\redis\redisAeDelRead`
- `db\redis\redisAeReadEvent`
- `db\redis\redisAsyncHandleRead`
- `db\redis\redisAsyncRead`
- `db\redis\redisBufferRead`
- `db\redis\redisGetReply`
- `db\redis\redisGetReplyFromReader`
- `db\redis\redisIvykisAddRead`
- `db\redis\redisIvykisDelRead`
- `db\redis\redisIvykisReadEvent`
- `db\redis\redisLibevAddRead`
- `db\redis\redisLibevDelRead`
- `db\redis\redisLibevReadEvent`
- `db\redis\redisLibeventAddRead`
- `db\redis\redisLibeventDelRead`
- `db\redis\redisLibhvAddRead`
- `db\redis\redisLibhvDelRead`
- `db\redis\redisLibsdeventAddRead`
- `db\redis\redisLibsdeventDelRead`
- `db\redis\redisLibuvAddRead`
- `db\redis\redisLibuvDelRead`
- `db\redis\redisMacOSAddRead`
- `db\redis\redisMacOSDelRead`
- `db\redis\redisModuleAddRead`
- `db\redis\redisModuleDelRead`
- `db\redis\redisModuleReadEvent`
- `db\redis\redisNetRead`
- `db\redis\redisPollAddRead`
- `db\redis\redisPollDelRead`
- `db\redis\redis_source_add_read`
- `db\redis\redis_source_del_read`

<a id="purpose-async"></a>
## Асинхронные события и callback

Адаптер цикла событий регистрирует чтение, запись и таймеры для асинхронного контекста. Обработчики вызываются циклом событий, а освобождение контекста должно учитывать зарегистрированные события.

- `db\redis\on_handle_close`
- `db\redis\redisAeWriteEvent`
- `db\redis\redisAsyncFree`
- `db\redis\redisAsyncHandleWrite`
- `db\redis\redisAsyncSetPushCallback`
- `db\redis\redisAsyncWrite`
- `db\redis\redisIvykisWriteEvent`
- `db\redis\redisLibevWriteEvent`
- `db\redis\redisLibeventAddWrite`
- `db\redis\redisLibeventAttach`
- `db\redis\redisLibeventCleanup`
- `db\redis\redisLibeventDelWrite`
- `db\redis\redisLibeventDestroy`
- `db\redis\redisLibeventHandler`
- `db\redis\redisLibeventUpdate`
- `db\redis\redisLibhvHandleEvents`
- `db\redis\redisLibsdeventAddWrite`
- `db\redis\redisLibsdeventAttach`
- `db\redis\redisLibsdeventCleanup`
- `db\redis\redisLibsdeventDelWrite`
- `db\redis\redisLibsdeventDestroy`
- `db\redis\redisLibsdeventHandler`
- `db\redis\redisLibuvPoll`
- `db\redis\redisMacOSAsyncCallback`
- `db\redis\redisModuleWriteEvent`
- `db\redis\redisPollAddWrite`
- `db\redis\redisPollAttach`
- `db\redis\redisPollCleanup`
- `db\redis\redisPollDelWrite`
- `db\redis\redisPollGetNow`
- `db\redis\redisPollScheduleTimer`
- `db\redis\redisPollTick`
- `db\redis\redisPollTimevalToDouble`
- `db\redis\redisSetPushCallback`
- `db\redis\win32_poll`

<a id="purpose-strings"></a>
## Строки и буферы

Строки SDS хранят длину и ёмкость отдельно от содержимого. Их можно расширять и сокращать; функции выделения памяти и освобождения должны соответствовать выбранным аллокаторам hiredis.

### Строки с длиной и ёмкостью

- `db\redis\sdsAllocPtr`
- `db\redis\sdsAllocSize`
- `db\redis\sdsIncrLen`
- `db\redis\sdsMakeRoomFor`
- `db\redis\sdsRemoveFreeSpace`
- `db\redis\sdsTest`
- `db\redis\sds_free`
- `db\redis\sds_malloc`
- `db\redis\sds_realloc`
- `db\redis\sdsalloc` — Получить общий объём: `sdsalloc() = sdsavail() + sdslen()`.
- `db\redis\sdsavail`
- `db\redis\sdscat`
- `db\redis\sdscatfmt`
- `db\redis\sdscatlen`
- `db\redis\sdscatprintf`
- `db\redis\sdscatrepr`
- `db\redis\sdscatsds`
- `db\redis\sdscatvprintf`
- `db\redis\sdsclear`
- `db\redis\sdscmp`
- `db\redis\sdscpy`
- `db\redis\sdscpylen`
- `db\redis\sdsdup`
- `db\redis\sdsempty`
- `db\redis\sdsfree`
- `db\redis\sdsfreesplitres`
- `db\redis\sdsfromlonglong`
- `db\redis\sdsgrowzero`
- `db\redis\sdsinclen`
- `db\redis\sdsjoin`
- `db\redis\sdsjoinsds`
- `db\redis\sdslen`
- `db\redis\sdsmapchars`
- `db\redis\sdsnew`
- `db\redis\sdsnewlen`
- `db\redis\sdsrange`
- `db\redis\sdssetalloc`
- `db\redis\sdssetlen`
- `db\redis\sdssplitargs`
- `db\redis\sdssplitlen`
- `db\redis\sdstolower`
- `db\redis\sdstoupper`
- `db\redis\sdstrim`
- `db\redis\sdsupdatelen`

### Аллокаторы и освобождение

- `db\redis\freeRedisRunLoop`
- `db\redis\hi_calloc`
- `db\redis\hi_free`
- `db\redis\hi_malloc`
- `db\redis\hi_realloc`
- `db\redis\hi_strdup`
- `db\redis\hiredisResetAllocators`
- `db\redis\hiredisSetAllocators`
- `db\redis\redisFree`
- `db\redis\redisFreeKeepFd`
- `db\redis\win32_freeaddrinfo`

### Буферы соединения

- `db\redis\redisBufferWrite`

<a id="purpose-resources"></a>
## Служебные операции

Служебные интерфейсы выбирают сервер, управляют таймерами, читают статистику и связывают клиент с внешним циклом событий. APR Redis и hiredis сохраняют собственные контексты и правила освобождения.

### Серверы, ключи и счётчики

- `db\redis\apr_redis_add_server` — Добавить сервер в объект клиента.
- `db\redis\apr_redis_create` — Создать объект клиента redisd.
- `db\redis\apr_redis_decr`
- `db\redis\apr_redis_delete` — Удалить ключ с сервера.
- `db\redis\apr_redis_disable_server`
- `db\redis\apr_redis_enable_server` — Снова разрешить использование сервера.
- `db\redis\apr_redis_find_server` — Найти объект сервера по имени узла и порту.
- `db\redis\apr_redis_find_server_hash` — Выбрать сервер по хешу.
- `db\redis\apr_redis_find_server_hash_default` — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- `db\redis\apr_redis_getp` — Получить значение с сервера, выделив память в пуле `p`.
- `db\redis\apr_redis_hash` — Вычислить хеш CRC32 для распределения ключей между серверами.
- `db\redis\apr_redis_hash_crc32`
- `db\redis\apr_redis_hash_default` — Вычислить хеш, совместимый со стандартным клиентом Perl.
- `db\redis\apr_redis_incr`
- `db\redis\apr_redis_info` — Запросить `INFO` сервера.
- `db\redis\apr_redis_multgetp` — Получить несколько значений с сервера, выделив память в пуле `p`.
- `db\redis\apr_redis_ping`
- `db\redis\apr_redis_server_create` — Создать объект сервера.
- `db\redis\apr_redis_set` — Записать значение по ключу на сервере.
- `db\redis\apr_redis_setex` — Записать значение по ключу на сервере.
- `db\redis\apr_redis_stats` — Запросить статистику сервера.
- `db\redis\apr_redis_version` — Запросить версию сервера.

### Запись чисел и ошибки преобразования

- `db\redis\ffc_from_chars_double`
- `db\redis\ffc_from_chars_double_options`
- `db\redis\ffc_from_chars_float`
- `db\redis\ffc_from_chars_float_options`

### Интеграция с циклами событий

- `db\redis\redisAeAddWrite`
- `db\redis\redisAeAttach`
- `db\redis\redisAeCleanup`
- `db\redis\redisAeDelWrite`
- `db\redis\redisIvykisAddWrite`
- `db\redis\redisIvykisAttach`
- `db\redis\redisIvykisCleanup`
- `db\redis\redisIvykisDelWrite`
- `db\redis\redisLibevAddWrite`
- `db\redis\redisLibevAttach`
- `db\redis\redisLibevCleanup`
- `db\redis\redisLibevDelWrite`
- `db\redis\redisLibevStopTimer`
- `db\redis\redisLibhvAddWrite`
- `db\redis\redisLibhvAttach`
- `db\redis\redisLibhvCleanup`
- `db\redis\redisLibhvDelWrite`
- `db\redis\redisLibuvAddWrite`
- `db\redis\redisLibuvAttach`
- `db\redis\redisLibuvCleanup`
- `db\redis\redisLibuvDelWrite`

### Контекст, параметры и вспомогательные операции

- `db\redis\c99_snprintf`
- `db\redis\c99_vsnprintf`
- `db\redis\dictAdd`
- `db\redis\dictCreate`
- `db\redis\dictDelete`
- `db\redis\dictExpand`
- `db\redis\dictFind`
- `db\redis\dictGenHashFunction`
- `db\redis\dictInitIterator`
- `db\redis\dictNext`
- `db\redis\dictRelease`
- `db\redis\dictReplace`
- `db\redis\on_timer_close`
- `db\redis\redisCheckSocketError`
- `db\redis\redisEnableKeepAlive`
- `db\redis\redisEnableKeepAliveWithInterval`
- `db\redis\redisKeepAlive`
- `db\redis\redisMacOSAddWrite`
- `db\redis\redisMacOSAttach`
- `db\redis\redisMacOSCleanup`
- `db\redis\redisMacOSDelWrite`
- `db\redis\redisModuleAddWrite`
- `db\redis\redisModuleAttach`
- `db\redis\redisModuleCleanup`
- `db\redis\redisModuleCompatibilityCheck`
- `db\redis\redisModuleDelWrite`
- `db\redis\redisModuleStopTimer`
- `db\redis\redisNetClose`
- `db\redis\redisNetWrite`
- `db\redis\redisSetTcpNoDelay`
- `db\redis\redis_source_add_write`
- `db\redis\redis_source_check`
- `db\redis\redis_source_cleanup`
- `db\redis\redis_source_del_write`
- `db\redis\redis_source_dispatch`
- `db\redis\redis_source_finalize`
- `db\redis\redis_source_new`
- `db\redis\redis_source_prepare`
- `db\redis\win32_close`
- `db\redis\win32_gai_strerror`
- `db\redis\win32_getaddrinfo`
- `db\redis\win32_getsockopt`
- `db\redis\win32_ioctl`
- `db\redis\win32_recv`
- `db\redis\win32_redisKeepAlive`
- `db\redis\win32_send`
- `db\redis\win32_setsockopt`
- `db\redis\win32_socket`

[Все группы операторов](../operators.ru.md)
