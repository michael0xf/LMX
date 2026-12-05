# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\redis`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| hiredis | [Справка](../../docs/core_catalog/bindings/databases_hiredis.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L20603) | Форматирование Redis/RESP, пошаговый разбор и операции соединения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L20104) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `tv`, `timeout`, `usec`, `options`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `fn`, `userdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L26006)
- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L26007)
- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L26008)
- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L26009)
- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L26010)
- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L26011)
- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L26015)
- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L26018)
- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L26019)
- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L26020)
- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26022)
- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L26037)
- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L26039)
- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L26043)
- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26044)
- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26078)
- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L26080)
- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26090)
- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26099)
- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L26100)
- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26109)
- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L26110)
- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26118)
- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L26119)
- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26135)
- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L26137)
- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L26161)
- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L26162)

### Создание и настройка соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path`, `fd` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L26026)
- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L26030)
- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L26031)
- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L26032)
- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L26033)
- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L26034)
- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L26035)
- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L26036)
- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L26038)
- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L26060) — Начать согласование SSL/TLS для заданного объекта OpenSSL SSL.
- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L26061) — Включить SSL для существующего `redisContext`.
- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L26157) — Повторно подключить заданный контекст по сохранённым параметрам.

### Транспорт и привязка к циклу событий

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `timeout`, `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Файлы доверенных сертификатов, сертификат и ключ клиента, проверяемое имя сервера; error принимает диагностический код настройки TLS. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L26040)
- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L26041)
- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L26042)
- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L26045)
- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L26046) — Инициализировать контекст OpenSSL для установления SSL-соединений.
- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L26055) — Освободить ранее созданный контекст OpenSSL.
- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L26059) — Инициализировать библиотеку OpenSSL.
- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L26158)
- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L26243)
- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L26245)

<a id="purpose-commands"></a>
## Команды и аргументы

Команду задают строкой формата или массивом аргументов с длинами. Append добавляет её в выходной буфер, а Command выполняет отправку и получение ответа по контракту выбранного контекста.

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `fn`, `privdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `argc`, `argv`, `argvlen` | argc — число аргументов команды, argv — их байты, argvlen — длина каждого аргумента. Явные длины позволяют передавать двоичные значения. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | Форматируемая команда и её значения либо уже собранная команда с длиной. В функциях format target получает выделенную строку команды. |

- [`db\redis\redisAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L26001)
- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L26002)
- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L26003)
- [`db\redis\redisAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L26004)
- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L26005)
- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L26012)
- [`db\redis\redisCommand`](../../docs/core_catalog/bindings/db.lm2#L26028)
- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L26029)
- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L26049)
- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L26050)
- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L26051)
- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L26053)
- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L26056)
- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L26195)
- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L26196)
- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L26197)
- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L26198)

<a id="example-capi_4a84191e1a0e863d"></a>
### Пример: `db\redis\redisFormatSdsCommandArgv`

Сериализация команды PING из одного аргумента и проверка точного числа байтов RESP.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: db\redis\hiredis\prepared\redisFormatSdsCommandArgv(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/databases_hiredis.help.lmx#L61) · [Тест на LMX](../../docs/core_catalog/bindings/databases_hiredis.help.lmx#L82)

<a id="purpose-replies"></a>
## Ответы и разбор протокола

RESP-парсер принимает порции байтов и собирает дерево ответа. Численные помощники разбирают текстовые числа, а полученный ответ освобождают после чтения его полей.

### Чтение текстовых чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | Разбираемый диапазон текста, основание счисления и место результата. out/outcome возвращают значение и сведения о ходе преобразования; start/end задают границы диапазона. |

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L25968)
- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L25969)
- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L25970)
- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L25971)
- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L25972)
- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L25973)
- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L25974)
- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L25975)
- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L25976)
- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L25977)
- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L25978)
- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L25979)
- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L25980)
- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L25981)

### Потоковый разбор RESP

| Аргументы | Назначение и использование |
| --- | --- |
| `r` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `buf`, `len`, `reply`, `fn` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L26152)
- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L26153)
- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L26154)
- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L26155)
- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L26156)

### Ответы и передача входных байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `reply`, `buf`, `bufcap` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L25983)
- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L25993)
- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L25997)
- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L25999)
- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L26014)
- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L26017)
- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L26024)
- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L26057)
- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L26058)
- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L26062)
- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L26066)
- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L26068)
- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L26071)
- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L26075)
- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L26077)
- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L26082)
- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L26086)
- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L26092)
- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L26096)
- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L26101)
- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L26105)
- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L26111)
- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L26115)
- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L26120)
- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L26125)
- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L26127)
- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L26132)
- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L26134)
- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L26140)
- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L26142)
- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L26146)
- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L26183)
- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L26187)

<a id="purpose-async"></a>
## Асинхронные события и callback

Адаптер цикла событий регистрирует чтение, запись и таймеры для асинхронного контекста. Обработчики вызываются циклом событий, а освобождение контекста должно учитывать зарегистрированные события.

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `timeout`, `tv`, `events`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L25991)
- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L26000)
- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L26013)
- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L26016)
- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L26021)
- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L26023)
- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L26069)
- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L26081)
- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26083)
- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L26084)
- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L26085)
- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26087)
- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L26088)
- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L26089)
- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L26091)
- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L26098)
- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26102)
- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L26103)
- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L26104)
- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26106)
- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L26107)
- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L26108)
- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L26117)
- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L26122)
- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L26138)
- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26143)
- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L26144)
- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L26145)
- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26147)
- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L26148)
- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L26149)
- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L26150)
- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L26151)
- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L26159)
- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L26251)

<a id="purpose-strings"></a>
## Строки и буферы

Строки SDS хранят длину и ёмкость отдельно от содержимого. Их можно расширять и сокращать; функции выделения памяти и освобождения должны соответствовать выбранным аллокаторам hiredis.

### Строки с длиной и ёмкостью

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | Изменяемая SDS-строка, добавляемые данные и длины в байтах. Возвращённый адрес сохраняют: изменение ёмкости может переместить буфер. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Аргументы объединения и разделитель с длиной; split возвращает tokens/count. start/end выбирают диапазон, from/to задают таблицу замены символов. |
| `fmt`, `varargs`, `ap`, `value` | Формат и значения для добавления форматированного текста либо число для преобразования в SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L26199)
- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L26200)
- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L26201)
- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L26202)
- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L26203)
- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L26204)
- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L26205)
- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L26206)
- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L26207)
- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L26208) — Получить общий объём: `sdsalloc() = sdsavail() + sdslen()`.
- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L26209)
- [`db\redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L26210)
- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/db.lm2#L26211)
- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L26212)
- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/db.lm2#L26213)
- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L26214)
- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L26215)
- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L26216)
- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L26217)
- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L26218)
- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L26219)
- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L26220)
- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L26221)
- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L26222)
- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L26223)
- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L26224)
- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L26225)
- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L26226)
- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L26227)
- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L26228)
- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L26229)
- [`db\redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L26230)
- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L26231)
- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L26232)
- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L26233)
- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L26234)
- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L26235)
- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L26236)
- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L26237)
- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L26238)
- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L26239)
- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L26240)
- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L26241)
- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L26242)

### Аллокаторы и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Освобождаемая/изменяемая область, размер выделения или число элементов. ha задаёт набор согласованных аллокаторов hiredis. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L25982)
- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L25984)
- [`db\redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L25985)
- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L25986)
- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L25987)
- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L25988)
- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L25989)
- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L25990)
- [`db\redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L26052)
- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L26054)
- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L26246)

### Буферы соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `done` | Место для признака завершения redisBufferWrite: после вызова показывает, полностью ли отправлен выходной буфер. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L26025)

<a id="purpose-resources"></a>
## Служебные операции

Служебные интерфейсы выбирают сервер, управляют таймерами, читают статистику и связывают клиент с внешним циклом событий. APR Redis и hiredis сохраняют собственные контексты и правила освобождения.

### Серверы, ключи и счётчики

| Аргументы | Назначение и использование |
| --- | --- |
| `rc`, `rs` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `host`, `port` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `flags`, `timeout` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `key`, `data`, `data_len`, `data_size`, `inc`, `new_value`, `values`, `stats` | Ключ, данные и их длина; inc изменяет численный счётчик, new_value получает обновлённое значение. values/stats принимают набор ответов или статистику. |
| `baton`, `p`, `data_pool`, `temp_pool`, `min`, `smax`, `max`, `ttl` | Пулы памяти и пользовательское состояние; min/smax/max и ttl ограничивают пул соединений, rwto задаёт таймаут чтения/записи. |

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L26163) — Добавить сервер в объект клиента.
- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L26164) — Создать объект клиента redisd.
- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L26165)
- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L26166) — Удалить ключ с сервера.
- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L26167)
- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L26168) — Снова разрешить использование сервера.
- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L26169) — Найти объект сервера по имени узла и порту.
- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L26170) — Выбрать сервер по хешу.
- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L26171) — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L26172) — Получить значение с сервера, выделив память в пуле `p`.
- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L26173) — Вычислить хеш CRC32 для распределения ключей между серверами.
- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L26174)
- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L26175) — Вычислить хеш, совместимый со стандартным клиентом Perl.
- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L26176)
- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L26177) — Запросить `INFO` сервера.
- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L26178) — Получить несколько значений с сервера, выделив память в пуле `p`.
- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L26179)
- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L26180) — Создать объект сервера.
- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L26181) — Записать значение по ключу на сервере.
- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L26182) — Записать значение по ключу на сервере.
- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L26193) — Запросить статистику сервера.
- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L26194) — Запросить версию сервера.

### Чтение чисел из диапазона

| Аргументы | Назначение и использование |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end ограничивают читаемый диапазон символов, out получает разобранное число float/double. Options задаёт правила распознавания численной записи. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L25964)
- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L25965)
- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L25966)
- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L25967)

### Интеграция с циклами событий

| Аргументы | Назначение и использование |
| --- | --- |
| `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `loop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L25994)
- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L25995)
- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L25996)
- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L25998)
- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26063)
- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L26064)
- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L26065)
- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26067)
- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26072)
- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L26073)
- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L26074)
- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26076)
- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L26079)
- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26093)
- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L26094)
- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L26095)
- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26097)
- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26112)
- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L26113)
- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L26114)
- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26116)

### Контекст, параметры и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `sockfd`, `fd`, `node`, `service` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | Ключ/значение таблицы, байтовый диапазон либо параметр сокета. Настройку сокета задают уровнем, именем, значением и размером значения. |

- [`db\redis\c99_snprintf`](../../docs/core_catalog/bindings/db.lm2#L25952)
- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L25953)
- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L25954)
- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L25955)
- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L25956)
- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L25957)
- [`db\redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L25958)
- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L25959)
- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L25960)
- [`db\redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L25961)
- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L25962)
- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L25963)
- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L25992)
- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L26027)
- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L26047)
- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L26048)
- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L26070)
- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26121)
- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L26123)
- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L26124)
- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26126)
- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L26128)
- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L26129)
- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L26130)
- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L26131)
- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L26133)
- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L26136)
- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L26139)
- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L26141)
- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L26160)
- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L26184)
- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L26185)
- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L26186)
- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L26188)
- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L26189)
- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L26190)
- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L26191)
- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L26192)
- [`db\redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L26244)
- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L26247)
- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L26248)
- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L26249)
- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L26250)
- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L26252)
- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L26253)
- [`db\redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L26254)
- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L26255)
- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L26256)

[Все группы операторов](../operators.ru.md)
