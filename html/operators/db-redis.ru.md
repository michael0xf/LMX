# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\redis`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| hiredis | [Справка](../../docs/core_catalog/bindings/databases_hiredis.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L18531) | Форматирование Redis/RESP, пошаговый разбор и операции соединения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L18076) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/bindings/db.lm2#L18938)
- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/bindings/db.lm2#L19048)
- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/bindings/db.lm2#L19053)
- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L20454)
- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20428)
- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/bindings/db.lm2#L19947)
- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/bindings/db.lm2#L19962)
- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/bindings/db.lm2#L19174)
- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/bindings/db.lm2#L19179)
- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/bindings/db.lm2#L19184)
- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19273)
- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L19311)
- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/bindings/db.lm2#L19023)
- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L19642)
- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19284)
- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19322)
- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/bindings/db.lm2#L18959)
- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19327)
- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19332)
- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/bindings/db.lm2#L20823)
- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19353)
- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/bindings/db.lm2#L19618)
- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19337)
- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/bindings/db.lm2#L18970)
- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19342)
- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/bindings/db.lm2#L20219)
- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/bindings/db.lm2#L19647)
- [`db\redis\redisSetTimeout`](../../docs/core_catalog/bindings/db.lm2#L19289)

### Создание и настройка соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `ip`, `port`, `source_addr`, `path`, `fd` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L20122)
- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L18943)
- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L19058)
- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L19063)
- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L19844)
- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L18948)
- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L20459)
- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L20464)
- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20433)
- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L20183) — Начать согласование SSL/TLS для заданного объекта OpenSSL SSL.
- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L20156) — Включить SSL для существующего `redisContext`.
- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L20106) — Повторно подключить заданный контекст по сохранённым параметрам.

### Транспорт и привязка к циклу событий

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `redis_ssl_ctx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `timeout`, `options` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Файлы доверенных сертификатов, сертификат и ключ клиента, проверяемое имя сервера; error принимает диагностический код настройки TLS. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L19436)
- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L19450)
- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L20145)
- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L20198)
- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L20444) — Инициализировать контекст OpenSSL для установления SSL-соединений.
- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L20735) — Освободить ранее созданный контекст OpenSSL.
- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L19768) — Инициализировать библиотеку OpenSSL.
- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L19834)
- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L18744)
- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L18749)

<a id="purpose-commands"></a>
## Команды и аргументы

Команду задают строкой формата или массивом аргументов с длинами. Append добавляет её в выходной буфер, а Command выполняет отправку и получение ответа по контракту выбранного контекста.

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `fn`, `privdata` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `argc`, `argv`, `argvlen` | argc — число аргументов команды, argv — их байты, argvlen — длина каждого аргумента. Явные длины позволяют передавать двоичные значения. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | Форматируемая команда и её значения либо уже собранная команда с длиной. В функциях format target получает выделенную строку команды. |

- [`db\redis\redisAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L19404)
- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L19111)
- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L19524)
- [`db\redis\redisAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L19230)
- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L19261)
- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/bindings/db.lm2#L19245)
- [`db\redis\redisCommand`](../../docs/core_catalog/bindings/db.lm2#L19409)
- [`db\redis\redisCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L19116)
- [`db\redis\redisFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L19421)
- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L19129)
- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/bindings/db.lm2#L19134)
- [`db\redis\redisFreeCommand`](../../docs/core_catalog/bindings/db.lm2#L20208)
- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/bindings/db.lm2#L19794)
- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/bindings/db.lm2#L19463)
- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/bindings/db.lm2#L19215)
- [`db\redis\redisvCommand`](../../docs/core_catalog/bindings/db.lm2#L19468)
- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/bindings/db.lm2#L19480)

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

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/bindings/db.lm2#L19717)
- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/bindings/db.lm2#L19729)
- [`db\redis\ffc_parse_float`](../../docs/core_catalog/bindings/db.lm2#L19741)
- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/bindings/db.lm2#L19753)
- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/bindings/db.lm2#L19661)
- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/bindings/db.lm2#L19689)
- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/bindings/db.lm2#L19666)
- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/bindings/db.lm2#L19694)
- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/bindings/db.lm2#L20803)
- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/bindings/db.lm2#L19763)
- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/bindings/db.lm2#L19671)
- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/bindings/db.lm2#L19699)
- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/bindings/db.lm2#L19676)
- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/bindings/db.lm2#L19704)

### Потоковый разбор RESP

| Аргументы | Назначение и использование |
| --- | --- |
| `r` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `buf`, `len`, `reply`, `fn` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L19778)
- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L20274)
- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L19536)
- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L20704)
- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L20715)

### Ответы и передача входных байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `reply`, `buf`, `bufcap` | Порция входных байтов с длиной; reply принимает сформированный ответ. fn задаёт фабрику объектов ответа, bufcap ограничивает доступный буфер. |

- [`db\redis\freeReplyObject`](../../docs/core_catalog/bindings/db.lm2#L20745)
- [`db\redis\redisAeAddRead`](../../docs/core_catalog/bindings/db.lm2#L20474)
- [`db\redis\redisAeDelRead`](../../docs/core_catalog/bindings/db.lm2#L20489)
- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/bindings/db.lm2#L19077)
- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/bindings/db.lm2#L19957)
- [`db\redis\redisAsyncRead`](../../docs/core_catalog/bindings/db.lm2#L19972)
- [`db\redis\redisBufferRead`](../../docs/core_catalog/bindings/db.lm2#L20071)
- [`db\redis\redisGetReply`](../../docs/core_catalog/bindings/db.lm2#L20167)
- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/bindings/db.lm2#L20172)
- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/bindings/db.lm2#L20499)
- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/bindings/db.lm2#L20514)
- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/bindings/db.lm2#L20056)
- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/bindings/db.lm2#L20524)
- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/bindings/db.lm2#L20539)
- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18992)
- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L20554)
- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L20569)
- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/bindings/db.lm2#L20579)
- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/bindings/db.lm2#L20594)
- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/bindings/db.lm2#L20854)
- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/bindings/db.lm2#L20869)
- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/bindings/db.lm2#L20604)
- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/bindings/db.lm2#L20619)
- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/bindings/db.lm2#L20629)
- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/bindings/db.lm2#L20644)
- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/bindings/db.lm2#L20654)
- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/bindings/db.lm2#L20669)
- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/bindings/db.lm2#L18585)
- [`db\redis\redisNetRead`](../../docs/core_catalog/bindings/db.lm2#L19512)
- [`db\redis\redisPollAddRead`](../../docs/core_catalog/bindings/db.lm2#L20229)
- [`db\redis\redisPollDelRead`](../../docs/core_catalog/bindings/db.lm2#L20244)
- [`db\redis\redis_source_add_read`](../../docs/core_catalog/bindings/db.lm2#L19804)
- [`db\redis\redis_source_del_read`](../../docs/core_catalog/bindings/db.lm2#L19819)

<a id="purpose-async"></a>
## Асинхронные события и callback

Адаптер цикла событий регистрирует чтение, запись и таймеры для асинхронного контекста. Обработчики вызываются циклом событий, а освобождение контекста должно учитывать зарегистрированные события.

| Аргументы | Назначение и использование |
| --- | --- |
| `ac`, `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `timeout`, `tv`, `events`, `revents` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\on_handle_close`](../../docs/core_catalog/bindings/db.lm2#L20294)
- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L19082)
- [`db\redis\redisAsyncFree`](../../docs/core_catalog/bindings/db.lm2#L19952)
- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/bindings/db.lm2#L19967)
- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L19189)
- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/bindings/db.lm2#L19977)
- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L20061)
- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18997)
- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20559)
- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/bindings/db.lm2#L20008)
- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L20564)
- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20574)
- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20259)
- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/bindings/db.lm2#L18824)
- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/bindings/db.lm2#L19549)
- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/bindings/db.lm2#L20362)
- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20859)
- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/bindings/db.lm2#L20019)
- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/bindings/db.lm2#L20864)
- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20874)
- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/bindings/db.lm2#L20264)
- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/bindings/db.lm2#L19162)
- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/bindings/db.lm2#L19010)
- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/bindings/db.lm2#L18671)
- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/bindings/db.lm2#L18590)
- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20234)
- [`db\redis\redisPollAttach`](../../docs/core_catalog/bindings/db.lm2#L19992)
- [`db\redis\redisPollCleanup`](../../docs/core_catalog/bindings/db.lm2#L20239)
- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20249)
- [`db\redis\redisPollGetNow`](../../docs/core_catalog/bindings/db.lm2#L19773)
- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/bindings/db.lm2#L19300)
- [`db\redis\redisPollTick`](../../docs/core_catalog/bindings/db.lm2#L18899)
- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/bindings/db.lm2#L20833)
- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/bindings/db.lm2#L19200)
- [`db\redis\win32_poll`](../../docs/core_catalog/bindings/db.lm2#L19378)

<a id="purpose-strings"></a>
## Строки и буферы

Строки SDS хранят длину и ёмкость отдельно от содержимого. Их можно расширять и сокращать; функции выделения памяти и освобождения должны соответствовать выбранным аллокаторам hiredis.

### Строки с длиной и ёмкостью

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | Изменяемая SDS-строка, добавляемые данные и длины в байтах. Возвращённый адрес сохраняют: изменение ёмкости может переместить буфер. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Аргументы объединения и разделитель с длиной; split возвращает tokens/count. start/end выбирают диапазон, from/to задают таблицу замены символов. |
| `fmt`, `varargs`, `ap`, `value` | Формат и значения для добавления форматированного текста либо число для преобразования в SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L19859)
- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L19864)
- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L18602)
- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L18836)
- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L19869)
- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L18572)
- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L20694)
- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L20901)
- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L19577)
- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L19874) — Получить общий объём: `sdsalloc() = sdsavail() + sdslen()`.
- [`db\redis\sdsavail`](../../docs/core_catalog/bindings/db.lm2#L19879)
- [`db\redis\sdscat`](../../docs/core_catalog/bindings/db.lm2#L18694)
- [`db\redis\sdscatfmt`](../../docs/core_catalog/bindings/db.lm2#L18712)
- [`db\redis\sdscatlen`](../../docs/core_catalog/bindings/db.lm2#L18787)
- [`db\redis\sdscatprintf`](../../docs/core_catalog/bindings/db.lm2#L18717)
- [`db\redis\sdscatrepr`](../../docs/core_catalog/bindings/db.lm2#L18775)
- [`db\redis\sdscatsds`](../../docs/core_catalog/bindings/db.lm2#L19936)
- [`db\redis\sdscatvprintf`](../../docs/core_catalog/bindings/db.lm2#L18762)
- [`db\redis\sdsclear`](../../docs/core_catalog/bindings/db.lm2#L19884)
- [`db\redis\sdscmp`](../../docs/core_catalog/bindings/db.lm2#L19925)
- [`db\redis\sdscpy`](../../docs/core_catalog/bindings/db.lm2#L18699)
- [`db\redis\sdscpylen`](../../docs/core_catalog/bindings/db.lm2#L18792)
- [`db\redis\sdsdup`](../../docs/core_catalog/bindings/db.lm2#L19889)
- [`db\redis\sdsempty`](../../docs/core_catalog/bindings/db.lm2#L19783)
- [`db\redis\sdsfree`](../../docs/core_catalog/bindings/db.lm2#L19894)
- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/bindings/db.lm2#L18981)
- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/bindings/db.lm2#L18560)
- [`db\redis\sdsgrowzero`](../../docs/core_catalog/bindings/db.lm2#L18858)
- [`db\redis\sdsinclen`](../../docs/core_catalog/bindings/db.lm2#L18847)
- [`db\redis\sdsjoin`](../../docs/core_catalog/bindings/db.lm2#L19036)
- [`db\redis\sdsjoinsds`](../../docs/core_catalog/bindings/db.lm2#L19148)
- [`db\redis\sdslen`](../../docs/core_catalog/bindings/db.lm2#L19899)
- [`db\redis\sdsmapchars`](../../docs/core_catalog/bindings/db.lm2#L18731)
- [`db\redis\sdsnew`](../../docs/core_catalog/bindings/db.lm2#L20352)
- [`db\redis\sdsnewlen`](../../docs/core_catalog/bindings/db.lm2#L19561)
- [`db\redis\sdsrange`](../../docs/core_catalog/bindings/db.lm2#L18656)
- [`db\redis\sdssetalloc`](../../docs/core_catalog/bindings/db.lm2#L18869)
- [`db\redis\sdssetlen`](../../docs/core_catalog/bindings/db.lm2#L18874)
- [`db\redis\sdssplitargs`](../../docs/core_catalog/bindings/db.lm2#L20394)
- [`db\redis\sdssplitlen`](../../docs/core_catalog/bindings/db.lm2#L19097)
- [`db\redis\sdstolower`](../../docs/core_catalog/bindings/db.lm2#L19904)
- [`db\redis\sdstoupper`](../../docs/core_catalog/bindings/db.lm2#L19909)
- [`db\redis\sdstrim`](../../docs/core_catalog/bindings/db.lm2#L18683)
- [`db\redis\sdsupdatelen`](../../docs/core_catalog/bindings/db.lm2#L19914)

### Аллокаторы и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Освобождаемая/изменяемая область, размер выделения или число элементов. ha задаёт набор согласованных аллокаторов hiredis. |

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/bindings/db.lm2#L20725)
- [`db\redis\hi_calloc`](../../docs/core_catalog/bindings/db.lm2#L20886)
- [`db\redis\hi_free`](../../docs/core_catalog/bindings/db.lm2#L20689)
- [`db\redis\hi_malloc`](../../docs/core_catalog/bindings/db.lm2#L20896)
- [`db\redis\hi_realloc`](../../docs/core_catalog/bindings/db.lm2#L19572)
- [`db\redis\hi_strdup`](../../docs/core_catalog/bindings/db.lm2#L20813)
- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/bindings/db.lm2#L20914)
- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/bindings/db.lm2#L20284)
- [`db\redis\redisFree`](../../docs/core_catalog/bindings/db.lm2#L20086)
- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/bindings/db.lm2#L20091)
- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L20755)

### Буферы соединения

| Аргументы | Назначение и использование |
| --- | --- |
| `c` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `done` | Место для признака завершения redisBufferWrite: после вызова показывает, полностью ли отправлен выходной буфер. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L20133)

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

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L18275) — Добавить сервер в объект клиента.
- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L18097) — Создать объект клиента redisd.
- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L18227)
- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L18163) — Удалить ключ с сервера.
- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L18259)
- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L18264) — Снова разрешить использование сервера.
- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L18151) — Найти объект сервера по имени узла и порту.
- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L18083) — Выбрать сервер по хешу.
- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L18127) — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L18248) — Получить значение с сервера, выделив память в пуле `p`.
- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L18139) — Вычислить хеш CRC32 для распределения ключей между серверами.
- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L18110)
- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L18115) — Вычислить хеш, совместимый со стандартным клиентом Perl.
- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L18232)
- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L18310) — Запросить `INFO` сервера.
- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L18288) — Получить несколько значений с сервера, выделив память в пуле `p`.
- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L18298)
- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L18197) — Создать объект сервера.
- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L18178) — Записать значение по ключу на сервере.
- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L18213) — Записать значение по ключу на сервере.
- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L18327) — Запросить статистику сервера.
- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L18315) — Запросить версию сервера.

### Чтение чисел из диапазона

| Аргументы | Назначение и использование |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end ограничивают читаемый диапазон символов, out получает разобранное число float/double. Options задаёт правила распознавания численной записи. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L20793)
- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L19494)
- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L20798)
- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L19499)

### Интеграция с циклами событий

| Аргументы | Назначение и использование |
| --- | --- |
| `ac` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `privdata`, `loop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |

- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20479)
- [`db\redis\redisAeAttach`](../../docs/core_catalog/bindings/db.lm2#L20405)
- [`db\redis\redisAeCleanup`](../../docs/core_catalog/bindings/db.lm2#L20484)
- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20494)
- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20504)
- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/bindings/db.lm2#L19982)
- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/bindings/db.lm2#L20509)
- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20519)
- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20529)
- [`db\redis\redisLibevAttach`](../../docs/core_catalog/bindings/db.lm2#L19987)
- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/bindings/db.lm2#L20534)
- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20544)
- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/bindings/db.lm2#L20549)
- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20584)
- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/bindings/db.lm2#L20030)
- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/bindings/db.lm2#L20589)
- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20599)
- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20609)
- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/bindings/db.lm2#L20035)
- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/bindings/db.lm2#L20614)
- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20624)

### Контекст, параметры и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | Объект выбранного API: синхронный/асинхронный клиент, RESP-reader, клиент/сервер APR Redis или итератор. Он хранит состояние между вызовами. |
| `sockfd`, `fd`, `node`, `service` | Адрес сервера, локальный адрес или путь Unix-сокета. fd/sockfd передают уже открытый сокет; addrlen задаёт размер структуры адреса. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Настройки соединения и ожидания. tv/timeout используют предусмотренную API структуру времени, interval_ms — миллисекунды, usec — микросекунды; маски событий выбирают чтение/запись. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | Callback, его пользовательские данные и цикл событий. Асинхронный клиент вызывает обработчик после события или получения ответа. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | Ключ/значение таблицы, байтовый диапазон либо параметр сокета. Настройку сокета задают уровнем, именем, значением и размером значения. |

- [`db\redis\c99_snprintf`](../../docs/core_catalog/bindings/db.lm2#L19591)
- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L19605)
- [`db\redis\dictAdd`](../../docs/core_catalog/bindings/db.lm2#L20337)
- [`db\redis\dictCreate`](../../docs/core_catalog/bindings/db.lm2#L20844)
- [`db\redis\dictDelete`](../../docs/core_catalog/bindings/db.lm2#L20320)
- [`db\redis\dictExpand`](../../docs/core_catalog/bindings/db.lm2#L19630)
- [`db\redis\dictFind`](../../docs/core_catalog/bindings/db.lm2#L20325)
- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/bindings/db.lm2#L18911)
- [`db\redis\dictInitIterator`](../../docs/core_catalog/bindings/db.lm2#L20383)
- [`db\redis\dictNext`](../../docs/core_catalog/bindings/db.lm2#L20372)
- [`db\redis\dictRelease`](../../docs/core_catalog/bindings/db.lm2#L20309)
- [`db\redis\dictReplace`](../../docs/core_catalog/bindings/db.lm2#L20342)
- [`db\redis\on_timer_close`](../../docs/core_catalog/bindings/db.lm2#L20299)
- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/bindings/db.lm2#L20076)
- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L20081)
- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/bindings/db.lm2#L18922)
- [`db\redis\redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18927)
- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20634)
- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/bindings/db.lm2#L19365)
- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/bindings/db.lm2#L20639)
- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20649)
- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/bindings/db.lm2#L20659)
- [`db\redis\redisModuleAttach`](../../docs/core_catalog/bindings/db.lm2#L20046)
- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/bindings/db.lm2#L20664)
- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/bindings/db.lm2#L20910)
- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/bindings/db.lm2#L20674)
- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/bindings/db.lm2#L20679)
- [`db\redis\redisNetClose`](../../docs/core_catalog/bindings/db.lm2#L20096)
- [`db\redis\redisNetWrite`](../../docs/core_catalog/bindings/db.lm2#L20101)
- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/bindings/db.lm2#L20111)
- [`db\redis\redis_source_add_write`](../../docs/core_catalog/bindings/db.lm2#L19809)
- [`db\redis\redis_source_check`](../../docs/core_catalog/bindings/db.lm2#L20765)
- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/bindings/db.lm2#L19814)
- [`db\redis\redis_source_del_write`](../../docs/core_catalog/bindings/db.lm2#L19824)
- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/bindings/db.lm2#L19391)
- [`db\redis\redis_source_finalize`](../../docs/core_catalog/bindings/db.lm2#L20770)
- [`db\redis\redis_source_new`](../../docs/core_catalog/bindings/db.lm2#L19997)
- [`db\redis\redis_source_prepare`](../../docs/core_catalog/bindings/db.lm2#L20781)
- [`db\redis\win32_close`](../../docs/core_catalog/bindings/db.lm2#L19849)
- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/bindings/db.lm2#L18549)
- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/bindings/db.lm2#L20418)
- [`db\redis\win32_getsockopt`](../../docs/core_catalog/bindings/db.lm2#L18628)
- [`db\redis\win32_ioctl`](../../docs/core_catalog/bindings/db.lm2#L18887)
- [`db\redis\win32_recv`](../../docs/core_catalog/bindings/db.lm2#L18806)
- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/bindings/db.lm2#L18613)
- [`db\redis\win32_send`](../../docs/core_catalog/bindings/db.lm2#L18811)
- [`db\redis\win32_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L18643)
- [`db\redis\win32_socket`](../../docs/core_catalog/bindings/db.lm2#L18539)

[Все группы операторов](../operators.ru.md)
