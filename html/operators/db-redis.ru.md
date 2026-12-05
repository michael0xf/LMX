# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `tv`, `timeout`, `usec`, `options`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `fn`, `userdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3273)
- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3286)
- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3300)
- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3314)
- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3326)
- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3338)
- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3390)
- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3426)
- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3439)
- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3452)
- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3478)
- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3672)
- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3697)
- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3756)
- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3769)
- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4198)
- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4223)
- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4348)
- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4460)
- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4473)
- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4585)
- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4598)
- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4699)
- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4712)
- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4901)
- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4926)
- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5223)
- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5236)

### Создание и настройка соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path`, `fd` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3528)
- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3582)
- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3595)
- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3609)
- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3623)
- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3635)
- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3648)
- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3660)
- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3685)
- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3978) — Начать согласование SSL/TLS для заданного объекта OpenSSL SSL.
- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3991) — Включить SSL для существующего `redisContext`.
- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5174) — Повторно подключить заданный контекст по сохранённым параметрам.

### Транспорт и привязка к циклу событий

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `timeout`, `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Файлы доверенных сертификатов, сертификат и ключ клиента, проверяемое имя сервера; error принимает диагностический код настройки TLS. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3711)
- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3727)
- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3742)
- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3782)
- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3799) — Инициализировать контекст OpenSSL для установления SSL-соединений.
- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3917) — Освободить ранее созданный контекст OpenSSL.
- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3967) — Инициализировать библиотеку OpenSSL.
- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5186)
- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5999)
- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6025)

<a id="purpose-commands"></a>
## Команды и аргументы

Команду задают строкой формата или массивом аргументов с длинами. Append добавляет её в выходной буфер, а Command выполняет отправку и получение ответа по контракту выбранного контекста.

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `fn`, `privdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `argc`, `argv`, `argvlen` | argc — число аргументов команды, argv — их байты, argvlen — длина каждого аргумента. Явные длины позволяют передавать двоичные значения. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | Форматируемая команда и её значения либо уже собранная команда с длиной. В функциях format target получает выделенную строку команды. |

- [`db\redis\redisAppendCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3197)
- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3211)
- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3226)
- [`db\redis\redisAsyncCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3240)
- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3256)
- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3350)
- [`db\redis\redisCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3553)
- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3567)
- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3837)
- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3851)
- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3866)
- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3893)
- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3929)
- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5372)
- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5386)
- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5402)
- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5416)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | Разбираемый диапазон текста, основание счисления и место результата. out/outcome возвращают значение и сведения о ходе преобразования; start/end задают границы диапазона. |

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2771)
- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2785)
- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2799)
- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2813)
- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2827)
- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2842)
- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2857)
- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2872)
- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2887)
- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2901)
- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2912)
- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2927)
- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2942)
- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2957)

### Потоковый разбор RESP

| Аргументы | Назначение и использование |
| --- | --- |
| `r` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `buf`, `len`, `reply`, `fn` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5112)
- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5123)
- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5135)
- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5149)
- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5161)

### Ответы и передача входных байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `reply`, `buf`, `bufcap` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2984)
- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3094)
- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3143)
- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3167)
- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3378)
- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3414)
- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3503)
- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3941)
- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3954)
- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4004)
- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4052)
- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4076)
- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4113)
- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4161)
- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4185)
- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4249)
- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4298)
- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4375)
- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4424)
- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4485)
- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4534)
- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4612)
- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4661)
- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4725)
- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4790)
- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4814)
- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4863)
- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4887)
- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4965)
- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4991)
- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5039)
- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5249)
- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5297)

<a id="purpose-async"></a>
## Асинхронные события и callback

Адаптер цикла событий регистрирует чтение, запись и таймеры для асинхронного контекста. Обработчики вызываются циклом событий, а освобождение контекста должно учитывать зарегистрированные события.

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `timeout`, `tv`, `events`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3070)
- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3182)
- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3366)
- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3402)
- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3465)
- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3491)
- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4088)
- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4236)
- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4261)
- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4273)
- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4286)
- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4310)
- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4322)
- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4334)
- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4361)
- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4448)
- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4497)
- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4509)
- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4522)
- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4546)
- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4558)
- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4570)
- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4685)
- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4749)
- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4939)
- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5003)
- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5015)
- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5027)
- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5051)
- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5063)
- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5074)
- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5087)
- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5100)
- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5198)
- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6108)

<a id="purpose-strings"></a>
## Строки и буферы

Строки SDS хранят длину и ёмкость отдельно от содержимого. Их можно расширять и сокращать; функции выделения памяти и освобождения должны соответствовать выбранным аллокаторам hiredis.

### Строки с длиной и ёмкостью

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | Изменяемая SDS-строка, добавляемые данные и длины в байтах. Возвращённый адрес сохраняют: изменение ёмкости может переместить буфер. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Аргументы объединения и разделитель с длиной; split возвращает tokens/count. start/end выбирают диапазон, from/to задают таблицу замены символов. |
| `fmt`, `varargs`, `ap`, `value` | Формат и значения для добавления форматированного текста либо число для преобразования в SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5430)
- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5442)
- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5454)
- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5467)
- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5480)
- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5492)
- [`db\redis\sds_free`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5505)
- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5517)
- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5529)
- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5542) — Получить общий объём: `sdsalloc() = sdsavail() + sdslen()`.
- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5554)
- [`db\redis\sdscat`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5566)
- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5579)
- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5593)
- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5607)
- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5621)
- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5635)
- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5648)
- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5662)
- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5674)
- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5687)
- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5700)
- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5714)
- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5726)
- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5737)
- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5749)
- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5762)
- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5774)
- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5787)
- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5800)
- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5814)
- [`db\redis\sdslen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5829)
- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5841)
- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5856)
- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5868)
- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5881)
- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5895)
- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5908)
- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5921)
- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5934)
- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5950)
- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5962)
- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5974)
- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5987)

### Аллокаторы и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Освобождаемая/изменяемая область, размер выделения или число элементов. ha задаёт набор согласованных аллокаторов hiredis. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2972)
- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2996)
- [`db\redis\hi_free`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3009)
- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3021)
- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3033)
- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3046)
- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2540)
- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3058)
- [`db\redis\redisFree`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3881)
- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3905)
- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6039)

### Буферы соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `done` | Место для признака завершения redisBufferWrite: после вызова показывает, полностью ли отправлен выходной буфер. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3515)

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

- [`db\redis\apr_redis_add_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5640) — Добавить сервер в объект клиента.
- [`db\redis\apr_redis_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5653) — Создать объект клиента redisd.
- [`db\redis\apr_redis_decr`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5668)
- [`db\redis\apr_redis_delete`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5683) — Удалить ключ с сервера.
- [`db\redis\apr_redis_disable_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5697)
- [`db\redis\apr_redis_enable_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5710) — Снова разрешить использование сервера.
- [`db\redis\apr_redis_find_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5723) — Найти объект сервера по имени узла и порту.
- [`db\redis\apr_redis_find_server_hash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5737) — Выбрать сервер по хешу.
- [`db\redis\apr_redis_find_server_hash_default`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5750) — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- [`db\redis\apr_redis_getp`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5764) — Получить значение с сервера, выделив память в пуле `p`.
- [`db\redis\apr_redis_hash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5781) — Вычислить хеш CRC32 для распределения ключей между серверами.
- [`db\redis\apr_redis_hash_crc32`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5795)
- [`db\redis\apr_redis_hash_default`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5809) — Вычислить хеш, совместимый со стандартным клиентом Perl.
- [`db\redis\apr_redis_incr`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5823)
- [`db\redis\apr_redis_info`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5838) — Запросить `INFO` сервера.
- [`db\redis\apr_redis_multgetp`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5852) — Получить несколько значений с сервера, выделив память в пуле `p`.
- [`db\redis\apr_redis_ping`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5867)
- [`db\redis\apr_redis_server_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5879) — Создать объект сервера.
- [`db\redis\apr_redis_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5899) — Записать значение по ключу на сервере.
- [`db\redis\apr_redis_setex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5915) — Записать значение по ключу на сервере.
- [`db\redis\apr_redis_stats`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5932) — Запросить статистику сервера.
- [`db\redis\apr_redis_version`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5946) — Запросить версию сервера.

### Чтение чисел из диапазона

| Аргументы | Назначение и использование |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end ограничивают читаемый диапазон символов, out получает разобранное число float/double. Options задаёт правила распознавания численной записи. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2713)
- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2727)
- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2742)
- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2756)

### Интеграция с циклами событий

| Аргументы | Назначение и использование |
| --- | --- |
| `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `loop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3106)
- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3118)
- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3131)
- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3155)
- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4016)
- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4028)
- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4040)
- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4064)
- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4125)
- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4137)
- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4149)
- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4173)
- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4211)
- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4387)
- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4399)
- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4412)
- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4436)
- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4624)
- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4636)
- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4649)
- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4673)

### Контекст, параметры и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `sockfd`, `fd`, `node`, `service` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | Ключ/значение таблицы, байтовый диапазон либо параметр сокета. Настройку сокета задают уровнем, именем, значением и размером значения. |

- [`db\redis\c99_snprintf`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2553)
- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2568)
- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2583)
- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2597)
- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2610)
- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2623)
- [`db\redis\dictFind`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2636)
- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2649)
- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2662)
- [`db\redis\dictNext`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2675)
- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2687)
- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2699)
- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3082)
- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3541)
- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3812)
- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3824)
- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4100)
- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4737)
- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4765)
- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4778)
- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4802)
- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4826)
- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4838)
- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4851)
- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2545)
- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4875)
- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4914)
- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4953)
- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L4979)
- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5211)
- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5261)
- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5273)
- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5285)
- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5309)
- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5321)
- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5335)
- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5347)
- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5359)
- [`db\redis\win32_close`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6013)
- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6051)
- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6063)
- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6078)
- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6094)
- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6122)
- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6137)
- [`db\redis\win32_send`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6150)
- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6165)
- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6181)

[Все группы операторов](../operators.ru.md)
