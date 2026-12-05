# Redis access

Redis access — the Apache APR-util and hiredis libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\redis`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| hiredis | [Help](../../docs/core_catalog/bindings/databases_hiredis.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L20603) | Redis/RESP formatting, incremental parsing and connection helpers. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L20104) | Additional APR services: encoding, containers, XML and data access. |

## Contents

- [Connections and options](#purpose-connection)
- [Commands and arguments](#purpose-commands)
- [Replies and protocol parsing](#purpose-replies)
- [Asynchronous events and callbacks](#purpose-async)
- [Strings and buffers](#purpose-strings)
- [Support operations](#purpose-resources)

<a id="purpose-connection"></a>
## Connections and options

A synchronous context waits for command replies. An asynchronous context attaches to an event loop; callbacks report connection, disconnection and replies.

### Asynchronous connections

| Arguments | Meaning and use |
| --- | --- |
| `ac`, `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `ip`, `port`, `source_addr`, `path` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `tv`, `timeout`, `usec`, `options`, `revents` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `fn`, `userdata` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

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

### Creating and configuring connections

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `ip`, `port`, `source_addr`, `path`, `fd` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/db.lm2#L26026)
- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/db.lm2#L26030)
- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/db.lm2#L26031)
- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/db.lm2#L26032)
- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/db.lm2#L26033)
- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/db.lm2#L26034)
- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L26035)
- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/db.lm2#L26036)
- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/db.lm2#L26038)
- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/db.lm2#L26060) — Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.
- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/db.lm2#L26061) — Initiate SSL on an existing redisContext.
- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/db.lm2#L26157) — Reconnect the given context using the saved information.

### Transport and event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `timeout`, `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Trusted-certificate files, client certificate/key and the server name to verify; error receives TLS-configuration diagnostics. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/db.lm2#L26040)
- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/db.lm2#L26041)
- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/db.lm2#L26042)
- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/db.lm2#L26045)
- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/db.lm2#L26046) — Helper function to initialize an OpenSSL context that can be used to initiate SSL connections.
- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/db.lm2#L26055) — Free a previously created OpenSSL context.
- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L26059) — Helper function to initialize the OpenSSL library.
- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/db.lm2#L26158)
- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/db.lm2#L26243)
- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/db.lm2#L26245)

<a id="purpose-commands"></a>
## Commands and arguments

Supply a command as a format string or an argument array with lengths. Append queues it in the output buffer; Command sends it and receives a reply according to the selected context.

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `fn`, `privdata` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `argc`, `argv`, `argvlen` | argc is the command argument count, argv contains their bytes, and argvlen gives each length. Explicit lengths allow binary values. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | A command format and values, or an already formatted command with its length. In format functions, target receives the allocated command string. |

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
### Example: `db\redis\redisFormatSdsCommandArgv`

Serialize a one-argument PING command and check the exact RESP byte length.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `target` | A writable sds output slot initialized to native null; receives an owned allocated command. |
| `argc` | `1` — Argument count. |
| `argv` | A native pointer array containing one zero-terminated string PING. |
| `argvlen` | A readable native size_t array [4] giving the exact argument byte length. |

Conditions of this example:

- Release the returned command with redisFreeSdsCommand after inspecting it. The example does not open a Redis connection.

The example check expects: `14`.

[LMX example](../../docs/core_catalog/bindings/databases_hiredis.help.lmx#L61) · [LMX test](../../docs/core_catalog/bindings/databases_hiredis.help.lmx#L82)

<a id="purpose-replies"></a>
## Replies and protocol parsing

The RESP parser accepts byte chunks and builds a reply tree. Numeric helpers parse textual numbers; release a reply after reading its fields.

### Parsing textual numbers

| Arguments | Meaning and use |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | The text range to parse, numeric base and result storage. out/outcome report the value and conversion progress; start/end bound the range. |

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

### Incremental RESP parsing

| Arguments | Meaning and use |
| --- | --- |
| `r` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `buf`, `len`, `reply`, `fn` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/db.lm2#L26152)
- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/db.lm2#L26153)
- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/db.lm2#L26154)
- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/db.lm2#L26155)
- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/db.lm2#L26156)

### Replies and input-byte transfer

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `reply`, `buf`, `bufcap` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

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
## Asynchronous events and callbacks

An event-loop adapter registers reads, writes and timers for an asynchronous context. The loop invokes handlers; context cleanup must account for those registrations.

| Arguments | Meaning and use |
| --- | --- |
| `ac`, `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `timeout`, `tv`, `events`, `revents` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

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
## Strings and buffers

SDS strings track length and capacity separately from content. They can grow or shrink; allocation and release must use the selected hiredis allocators.

### Strings with length and capacity

| Arguments | Meaning and use |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | A mutable SDS string, appended data and byte lengths. Retain the returned pointer: changing capacity can relocate the buffer. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Join arguments and a separator with its length; split returns tokens/count. start/end select a range, and from/to specify a character replacement map. |
| `fmt`, `varargs`, `ap`, `value` | A format and values for appending formatted text, or a number to convert to SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/db.lm2#L26199)
- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/db.lm2#L26200)
- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/db.lm2#L26201)
- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/db.lm2#L26202)
- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/db.lm2#L26203)
- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/db.lm2#L26204)
- [`db\redis\sds_free`](../../docs/core_catalog/bindings/db.lm2#L26205)
- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/db.lm2#L26206)
- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/db.lm2#L26207)
- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/db.lm2#L26208) — sdsalloc() = sdsavail() + sdslen()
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

### Allocators and cleanup

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Memory to free/resize, allocation size or element count. ha provides a compatible set of hiredis allocators. |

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

### Connection buffers

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `done` | Receives the completion flag from redisBufferWrite, indicating whether the output buffer has been fully sent. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/db.lm2#L26025)

<a id="purpose-resources"></a>
## Support operations

Support interfaces select servers, manage timers, read statistics and connect clients to external event loops. APR Redis and hiredis retain their own contexts and cleanup rules.

### Servers, keys and counters

| Arguments | Meaning and use |
| --- | --- |
| `rc`, `rs` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `host`, `port` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `flags`, `timeout` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `key`, `data`, `data_len`, `data_size`, `inc`, `new_value`, `values`, `stats` | Key, data and its length; inc adjusts a numeric counter, and new_value receives the updated value. values/stats receives reply collections or statistics. |
| `baton`, `p`, `data_pool`, `temp_pool`, `min`, `smax`, `max`, `ttl` | Memory pools and user state; min/smax/max and ttl bound the connection pool, while rwto sets the read/write timeout. |

- [`db\redis\redis_add_server`](../../docs/core_catalog/bindings/db.lm2#L26163) — Adds a server to a client object
- [`db\redis\redis_create`](../../docs/core_catalog/bindings/db.lm2#L26164) — Creates a new redisd client object
- [`db\redis\redis_decr`](../../docs/core_catalog/bindings/db.lm2#L26165)
- [`db\redis\redis_delete`](../../docs/core_catalog/bindings/db.lm2#L26166) — Deletes a key from a server
- [`db\redis\redis_disable_server`](../../docs/core_catalog/bindings/db.lm2#L26167)
- [`db\redis\redis_enable_server`](../../docs/core_catalog/bindings/db.lm2#L26168) — Enables a Server for use again
- [`db\redis\redis_find_server`](../../docs/core_catalog/bindings/db.lm2#L26169) — Finds a Server object based on a hostname/port pair
- [`db\redis\redis_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L26170) — Picks a server based on a hash
- [`db\redis\redis_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L26171) — server selection compatible with the standard Perl Client.
- [`db\redis\redis_getp`](../../docs/core_catalog/bindings/db.lm2#L26172) — Gets a value from the server, allocating the value out of p
- [`db\redis\redis_hash`](../../docs/core_catalog/bindings/db.lm2#L26173) — Creates a crc32 hash used to split keys between servers
- [`db\redis\redis_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L26174)
- [`db\redis\redis_hash_default`](../../docs/core_catalog/bindings/db.lm2#L26175) — hash compatible with the standard Perl Client.
- [`db\redis\redis_incr`](../../docs/core_catalog/bindings/db.lm2#L26176)
- [`db\redis\redis_info`](../../docs/core_catalog/bindings/db.lm2#L26177) — Query a server's INFO
- [`db\redis\redis_multgetp`](../../docs/core_catalog/bindings/db.lm2#L26178) — Gets multiple values from the server, allocating the values out of p
- [`db\redis\redis_ping`](../../docs/core_catalog/bindings/db.lm2#L26179)
- [`db\redis\redis_server_create`](../../docs/core_catalog/bindings/db.lm2#L26180) — Creates a new Server Object
- [`db\redis\redis_set`](../../docs/core_catalog/bindings/db.lm2#L26181) — Sets a value by key on the server
- [`db\redis\redis_setex`](../../docs/core_catalog/bindings/db.lm2#L26182) — Sets a value by key on the server
- [`db\redis\redis_stats`](../../docs/core_catalog/bindings/db.lm2#L26193) — Query a server for statistics
- [`db\redis\redis_version`](../../docs/core_catalog/bindings/db.lm2#L26194) — Query a server's version

### Parsing numbers from a range

| Arguments | Meaning and use |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end bounds the character range to parse; out receives the resulting float/double. Options controls numeric syntax recognition. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/db.lm2#L25964)
- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/db.lm2#L25965)
- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/db.lm2#L25966)
- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/db.lm2#L25967)

### Event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `loop` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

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

### Context, settings and support operations

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `sockfd`, `fd`, `node`, `service` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | A table key/value, byte range or socket option. Socket options use a level, name, value and value size. |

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

[All operator groups](../operators.en.md)
