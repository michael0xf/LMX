# Работа с Redis

Работа с Redis — библиотеки Apache APR-util и hiredis.

[Все группы операторов](../operators.ru.md)

Группа: `db\redis`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| hiredis | [Справка](../../docs/core_catalog/bindings/databases_hiredis.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_hiredis.lm3) | [Каталог](../../docs/core_catalog/catalog/databases_hiredis.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

## Содержание

- [Соединения и параметры](#purpose-connection)
- [Команды и аргументы](#purpose-commands)
- [Ответы и разбор протокола](#purpose-replies)
- [Асинхронные события и callback](#purpose-async)
- [Строки и буферы](#purpose-strings)
- [Служебные операции](#purpose-resources)

<a id="purpose-connection"></a>
## Соединения и параметры

- [`db\redis\redisAsyncConnect`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L319)
- [`db\redis\redisAsyncConnectBind`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L320)
- [`db\redis\redisAsyncConnectBindWithReuse`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L321)
- [`db\redis\redisAsyncConnectUnix`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L322)
- [`db\redis\redisAsyncConnectWithOptions`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L323)
- [`db\redis\redisAsyncDisconnect`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L324)
- [`db\redis\redisAsyncHandleTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L328)
- [`db\redis\redisAsyncSetConnectCallback`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L332)
- [`db\redis\redisAsyncSetConnectCallbackNC`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L333)
- [`db\redis\redisAsyncSetDisconnectCallback`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L334)
- [`db\redis\redisAsyncSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L336)
- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L341)
- [`db\redis\redisConnect`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L345)
- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L346)
- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L347)
- [`db\redis\redisConnectFd`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L350)
- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L351)
- [`db\redis\redisConnectUnix`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L352)
- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L353)
- [`db\redis\redisConnectUnixWithTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L354)
- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L355)
- [`db\redis\redisConnectWithTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L356)
- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L357)
- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L358)
- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L359)
- [`db\redis\redisContextSetTcpUserTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L360)
- [`db\redis\redisContextSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L361)
- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L362)
- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L363) — Инициализировать контекст OpenSSL для установления SSL-соединений.
- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L373) — Освободить ранее созданный контекст OpenSSL.
- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L377) — Инициализировать библиотеку OpenSSL.
- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L378) — Начать согласование SSL/TLS для заданного объекта OpenSSL SSL.
- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L379) — Включить SSL для существующего `redisContext`.
- [`db\redis\redisLibevSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L397)
- [`db\redis\redisLibevTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L399)
- [`db\redis\redisLibeventSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L409)
- [`db\redis\redisLibhvSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L418)
- [`db\redis\redisLibhvTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L419)
- [`db\redis\redisLibsdeventSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L428)
- [`db\redis\redisLibsdeventTimeoutHandler`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L429)
- [`db\redis\redisLibuvSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L437)
- [`db\redis\redisLibuvTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L438)
- [`db\redis\redisModuleSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L454)
- [`db\redis\redisModuleTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L456)
- [`db\redis\redisReconnect`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L481) — Повторно подключить заданный контекст по сохранённым параметрам.
- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L482)
- [`db\redis\redisSetTcpUserTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L485)
- [`db\redis\redisSetTimeout`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L486)
- [`db\redis\win32_bind`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L559)
- [`db\redis\win32_connect`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L561)

<a id="purpose-commands"></a>
## Команды и аргументы

- [`db\redis\redisAppendCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L314)
- [`db\redis\redisAppendCommandArgv`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L315)
- [`db\redis\redisAppendFormattedCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L316)
- [`db\redis\redisAsyncCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L317)
- [`db\redis\redisAsyncCommandArgv`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L318)
- [`db\redis\redisAsyncFormattedCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L325)
- [`db\redis\redisCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L343)
- [`db\redis\redisCommandArgv`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L344)
- [`db\redis\redisFormatCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L367)
- [`db\redis\redisFormatCommandArgv`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L368)
- [`db\redis\redisFormatSdsCommandArgv`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L369)
- [`db\redis\redisFreeCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L371)
- [`db\redis\redisFreeSdsCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L374)
- [`db\redis\redisvAppendCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L498)
- [`db\redis\redisvAsyncCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L499)
- [`db\redis\redisvCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L500)
- [`db\redis\redisvFormatCommand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L501)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/databases_hiredis.help.lmx)

<a id="purpose-replies"></a>
## Ответы и разбор протокола

- [`db\redis\ffc_parse_double`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L211)
- [`db\redis\ffc_parse_double_simple`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L212)
- [`db\redis\ffc_parse_float`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L216)
- [`db\redis\ffc_parse_float_simple`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L217)
- [`db\redis\ffc_parse_i32`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L219)
- [`db\redis\ffc_parse_i32_simple`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L220)
- [`db\redis\ffc_parse_i64`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L221)
- [`db\redis\ffc_parse_i64_simple`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L222)
- [`db\redis\ffc_parse_json_number`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L225)
- [`db\redis\ffc_parse_options_default`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L229)
- [`db\redis\ffc_parse_u32`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L230)
- [`db\redis\ffc_parse_u32_simple`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L231)
- [`db\redis\ffc_parse_u64`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L232)
- [`db\redis\ffc_parse_u64_simple`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L233)
- [`db\redis\freeReplyObject`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L280)
- [`db\redis\redisAeAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L306)
- [`db\redis\redisAeDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L310)
- [`db\redis\redisAeReadEvent`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L312)
- [`db\redis\redisAsyncHandleRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L327)
- [`db\redis\redisAsyncRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L331)
- [`db\redis\redisBufferRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L338)
- [`db\redis\redisGetReply`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L375)
- [`db\redis\redisGetReplyFromReader`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L376)
- [`db\redis\redisIvykisAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L381)
- [`db\redis\redisIvykisDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L385)
- [`db\redis\redisIvykisReadEvent`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L387)
- [`db\redis\redisLibevAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L390)
- [`db\redis\redisLibevDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L394)
- [`db\redis\redisLibevReadEvent`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L396)
- [`db\redis\redisLibeventAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L401)
- [`db\redis\redisLibeventDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L405)
- [`db\redis\redisLibhvAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L411)
- [`db\redis\redisLibhvDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L415)
- [`db\redis\redisLibsdeventAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L420)
- [`db\redis\redisLibsdeventDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L424)
- [`db\redis\redisLibuvAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L430)
- [`db\redis\redisLibuvDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L434)
- [`db\redis\redisMacOSAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L439)
- [`db\redis\redisMacOSDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L444)
- [`db\redis\redisModuleAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L446)
- [`db\redis\redisModuleDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L451)
- [`db\redis\redisModuleReadEvent`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L453)
- [`db\redis\redisNetRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L459)
- [`db\redis\redisPollAddRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L461)
- [`db\redis\redisPollDelRead`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L465)
- [`db\redis\redisReaderCreate`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L473)
- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L474)
- [`db\redis\redisReaderFeed`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L475)
- [`db\redis\redisReaderFree`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L476)
- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L479)
- [`db\redis\redis_source_add_read`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L488)
- [`db\redis\redis_source_del_read`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L492)

<a id="purpose-async"></a>
## Асинхронные события и callback

- [`db\redis\on_handle_close`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L300)
- [`db\redis\redisAeWriteEvent`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L313)
- [`db\redis\redisAsyncFree`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L326)
- [`db\redis\redisAsyncHandleWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L329)
- [`db\redis\redisAsyncSetPushCallback`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L335)
- [`db\redis\redisAsyncWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L337)
- [`db\redis\redisIvykisWriteEvent`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L388)
- [`db\redis\redisLibevWriteEvent`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L400)
- [`db\redis\redisLibeventAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L402)
- [`db\redis\redisLibeventAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L403)
- [`db\redis\redisLibeventCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L404)
- [`db\redis\redisLibeventDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L406)
- [`db\redis\redisLibeventDestroy`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L407)
- [`db\redis\redisLibeventHandler`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L408)
- [`db\redis\redisLibeventUpdate`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L410)
- [`db\redis\redisLibhvHandleEvents`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L417)
- [`db\redis\redisLibsdeventAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L421)
- [`db\redis\redisLibsdeventAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L422)
- [`db\redis\redisLibsdeventCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L423)
- [`db\redis\redisLibsdeventDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L425)
- [`db\redis\redisLibsdeventDestroy`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L426)
- [`db\redis\redisLibsdeventHandler`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L427)
- [`db\redis\redisLibuvPoll`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L436)
- [`db\redis\redisMacOSAsyncCallback`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L441)
- [`db\redis\redisModuleWriteEvent`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L457)
- [`db\redis\redisPollAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L462)
- [`db\redis\redisPollAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L463)
- [`db\redis\redisPollCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L464)
- [`db\redis\redisPollDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L466)
- [`db\redis\redisPollGetNow`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L467)
- [`db\redis\redisPollScheduleTimer`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L468)
- [`db\redis\redisPollTick`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L469)
- [`db\redis\redisPollTimevalToDouble`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L470)
- [`db\redis\redisSetPushCallback`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L483)
- [`db\redis\win32_poll`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L567)

<a id="purpose-strings"></a>
## Строки и буферы

- [`db\redis\freeRedisRunLoop`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L279)
- [`db\redis\hi_calloc`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L288)
- [`db\redis\hi_free`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L289)
- [`db\redis\hi_malloc`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L290)
- [`db\redis\hi_realloc`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L291)
- [`db\redis\hi_strdup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L292)
- [`db\redis\hiredisResetAllocators`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L293)
- [`db\redis\hiredisSetAllocators`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L294)
- [`db\redis\redisBufferWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L339)
- [`db\redis\redisFree`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L370)
- [`db\redis\redisFreeKeepFd`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L372)
- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L506)
- [`db\redis\sdsAllocSize`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L507)
- [`db\redis\sdsIncrLen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L508)
- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L509)
- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L510)
- [`db\redis\sdsTest`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L511)
- [`db\redis\sds_free`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L512)
- [`db\redis\sds_malloc`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L513)
- [`db\redis\sds_realloc`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L514)
- [`db\redis\sdsalloc`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L515) — Получить общий объём: `sdsalloc() = sdsavail() + sdslen()`.
- [`db\redis\sdsavail`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L516)
- [`db\redis\sdscat`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L517)
- [`db\redis\sdscatfmt`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L518)
- [`db\redis\sdscatlen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L519)
- [`db\redis\sdscatprintf`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L520)
- [`db\redis\sdscatrepr`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L521)
- [`db\redis\sdscatsds`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L522)
- [`db\redis\sdscatvprintf`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L523)
- [`db\redis\sdsclear`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L524)
- [`db\redis\sdscmp`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L525)
- [`db\redis\sdscpy`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L526)
- [`db\redis\sdscpylen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L527)
- [`db\redis\sdsdup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L528)
- [`db\redis\sdsempty`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L529)
- [`db\redis\sdsfree`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L530)
- [`db\redis\sdsfreesplitres`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L531)
- [`db\redis\sdsfromlonglong`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L532)
- [`db\redis\sdsgrowzero`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L533)
- [`db\redis\sdsinclen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L534)
- [`db\redis\sdsjoin`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L535)
- [`db\redis\sdsjoinsds`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L536)
- [`db\redis\sdslen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L537)
- [`db\redis\sdsmapchars`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L538)
- [`db\redis\sdsnew`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L539)
- [`db\redis\sdsnewlen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L540)
- [`db\redis\sdsrange`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L541)
- [`db\redis\sdssetalloc`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L542)
- [`db\redis\sdssetlen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L543)
- [`db\redis\sdssplitargs`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L544)
- [`db\redis\sdssplitlen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L545)
- [`db\redis\sdstolower`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L546)
- [`db\redis\sdstoupper`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L547)
- [`db\redis\sdstrim`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L548)
- [`db\redis\sdsupdatelen`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L549)
- [`db\redis\win32_freeaddrinfo`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L562)

<a id="purpose-resources"></a>
## Служебные операции

- [`db\redis\apr_redis_add_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L355) — Добавить сервер в объект клиента.
- [`db\redis\apr_redis_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L356) — Создать объект клиента redisd.
- [`db\redis\apr_redis_decr`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L357)
- [`db\redis\apr_redis_delete`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L358) — Удалить ключ с сервера.
- [`db\redis\apr_redis_disable_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L359)
- [`db\redis\apr_redis_enable_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L360) — Снова разрешить использование сервера.
- [`db\redis\apr_redis_find_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L361) — Найти объект сервера по имени узла и порту.
- [`db\redis\apr_redis_find_server_hash`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L362) — Выбрать сервер по хешу.
- [`db\redis\apr_redis_find_server_hash_default`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L363) — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- [`db\redis\apr_redis_getp`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L364) — Получить значение с сервера, выделив память в пуле `p`.
- [`db\redis\apr_redis_hash`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L365) — Вычислить хеш CRC32 для распределения ключей между серверами.
- [`db\redis\apr_redis_hash_crc32`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L366)
- [`db\redis\apr_redis_hash_default`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L367) — Вычислить хеш, совместимый со стандартным клиентом Perl.
- [`db\redis\apr_redis_incr`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L369)
- [`db\redis\apr_redis_info`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L370) — Запросить `INFO` сервера.
- [`db\redis\apr_redis_multgetp`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L371) — Получить несколько значений с сервера, выделив память в пуле `p`.
- [`db\redis\apr_redis_ping`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L372)
- [`db\redis\apr_redis_server_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L373) — Создать объект сервера.
- [`db\redis\apr_redis_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L375) — Записать значение по ключу на сервере.
- [`db\redis\apr_redis_setex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L376) — Записать значение по ключу на сервере.
- [`db\redis\apr_redis_stats`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L377) — Запросить статистику сервера.
- [`db\redis\apr_redis_version`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L378) — Запросить версию сервера.
- [`db\redis\c99_snprintf`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L113)
- [`db\redis\c99_vsnprintf`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L114)
- [`db\redis\dictAdd`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L126)
- [`db\redis\dictCreate`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L128)
- [`db\redis\dictDelete`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L129)
- [`db\redis\dictExpand`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L130)
- [`db\redis\dictFind`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L131)
- [`db\redis\dictGenHashFunction`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L134)
- [`db\redis\dictInitIterator`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L138)
- [`db\redis\dictNext`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L139)
- [`db\redis\dictRelease`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L140)
- [`db\redis\dictReplace`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L141)
- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L189)
- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L190)
- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L191)
- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L192)
- [`db\redis\on_timer_close`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L301)
- [`db\redis\redisAeAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L307)
- [`db\redis\redisAeAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L308)
- [`db\redis\redisAeCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L309)
- [`db\redis\redisAeDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L311)
- [`db\redis\redisCheckSocketError`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L342)
- [`db\redis\redisEnableKeepAlive`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L365)
- [`db\redis\redisEnableKeepAliveWithInterval`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L366)
- [`db\redis\redisIvykisAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L382)
- [`db\redis\redisIvykisAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L383)
- [`db\redis\redisIvykisCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L384)
- [`db\redis\redisIvykisDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L386)
- [`db\redis\redisKeepAlive`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L389)
- [`db\redis\redisLibevAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L391)
- [`db\redis\redisLibevAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L392)
- [`db\redis\redisLibevCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L393)
- [`db\redis\redisLibevDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L395)
- [`db\redis\redisLibevStopTimer`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L398)
- [`db\redis\redisLibhvAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L412)
- [`db\redis\redisLibhvAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L413)
- [`db\redis\redisLibhvCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L414)
- [`db\redis\redisLibhvDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L416)
- [`db\redis\redisLibuvAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L431)
- [`db\redis\redisLibuvAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L432)
- [`db\redis\redisLibuvCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L433)
- [`db\redis\redisLibuvDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L435)
- [`db\redis\redisMacOSAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L440)
- [`db\redis\redisMacOSAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L442)
- [`db\redis\redisMacOSCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L443)
- [`db\redis\redisMacOSDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L445)
- [`db\redis\redisModuleAddWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L447)
- [`db\redis\redisModuleAttach`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L448)
- [`db\redis\redisModuleCleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L449)
- [`db\redis\redisModuleCompatibilityCheck`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L450)
- [`db\redis\redisModuleDelWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L452)
- [`db\redis\redisModuleStopTimer`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L455)
- [`db\redis\redisNetClose`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L458)
- [`db\redis\redisNetWrite`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L460)
- [`db\redis\redisSetTcpNoDelay`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L484)
- [`db\redis\redis_source_add_write`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L489)
- [`db\redis\redis_source_check`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L490)
- [`db\redis\redis_source_cleanup`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L491)
- [`db\redis\redis_source_del_write`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L493)
- [`db\redis\redis_source_dispatch`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L494)
- [`db\redis\redis_source_finalize`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L495)
- [`db\redis\redis_source_new`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L496)
- [`db\redis\redis_source_prepare`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L497)
- [`db\redis\win32_close`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L560)
- [`db\redis\win32_gai_strerror`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L563)
- [`db\redis\win32_getaddrinfo`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L564)
- [`db\redis\win32_getsockopt`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L565)
- [`db\redis\win32_ioctl`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L566)
- [`db\redis\win32_recv`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L568)
- [`db\redis\win32_redisKeepAlive`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L569)
- [`db\redis\win32_send`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L570)
- [`db\redis\win32_setsockopt`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L571)
- [`db\redis\win32_socket`](../../docs/core_catalog/catalog/databases_hiredis.lmx#L572)

[Все группы операторов](../operators.ru.md)
