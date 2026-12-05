# Redis access

Redis access — the Apache APR-util and hiredis libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\redis`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| hiredis | [Help](../../docs/core_catalog/bindings/databases_hiredis.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_hiredis.lm3) | Redis/RESP formatting, incremental parsing and connection helpers. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |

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

### Creating and configuring connections

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `ip`, `port`, `source_addr`, `path`, `fd` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |

- [`db\redis\redisCheckConnectDone`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3528)
- [`db\redis\redisConnect`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3582)
- [`db\redis\redisConnectBindNonBlock`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3595)
- [`db\redis\redisConnectBindNonBlockWithReuse`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3609)
- [`db\redis\redisConnectFd`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3623)
- [`db\redis\redisConnectNonBlock`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3635)
- [`db\redis\redisConnectUnix`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3648)
- [`db\redis\redisConnectUnixNonBlock`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3660)
- [`db\redis\redisConnectWithOptions`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3685)
- [`db\redis\redisInitiateSSL`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3978) — Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.
- [`db\redis\redisInitiateSSLWithContext`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3991) — Initiate SSL on an existing redisContext.
- [`db\redis\redisReconnect`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5174) — Reconnect the given context using the saved information.

### Transport and event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `c`, `redis_ssl_ctx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `addr`, `port`, `sockfd`, `addrlen`, `source_addr`, `path` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `timeout`, `options` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `error`, `cacert_filename`, `capath`, `cert_filename`, `private_key_filename`, `server_name` | Trusted-certificate files, client certificate/key and the server name to verify; error receives TLS-configuration diagnostics. |

- [`db\redis\redisContextConnectBindTcp`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3711)
- [`db\redis\redisContextConnectTcp`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3727)
- [`db\redis\redisContextConnectUnix`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3742)
- [`db\redis\redisCreateSSLContext`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3782)
- [`db\redis\redisCreateSSLContextWithOptions`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3799) — Helper function to initialize an OpenSSL context that can be used to initiate SSL connections.
- [`db\redis\redisFreeSSLContext`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3917) — Free a previously created OpenSSL context.
- [`db\redis\redisInitOpenSSL`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3967) — Helper function to initialize the OpenSSL library.
- [`db\redis\redisSSLContextGetError`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5186)
- [`db\redis\win32_bind`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5999)
- [`db\redis\win32_connect`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L6025)

<a id="purpose-commands"></a>
## Commands and arguments

Supply a command as a format string or an argument array with lengths. Append queues it in the output buffer; Command sends it and receives a reply according to the selected context.

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `fn`, `privdata` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `argc`, `argv`, `argvlen` | argc is the command argument count, argv contains their bytes, and argvlen gives each length. Explicit lengths allow binary values. |
| `format`, `varargs`, `ap`, `cmd`, `target`, `len` | A command format and values, or an already formatted command with its length. In format functions, target receives the allocated command string. |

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
### Example: `db\redis\redisFormatSdsCommandArgv`

Serialize a one-argument PING command and check the exact RESP byte length.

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

[LMX example](../../docs/core_catalog/bindings/databases_hiredis.help.lmx#L59) · [LMX test](../../docs/core_catalog/bindings/databases_hiredis.help.lmx#L81)

<a id="purpose-replies"></a>
## Replies and protocol parsing

The RESP parser accepts byte chunks and builds a reply tree. Numeric helpers parse textual numbers; release a reply after reading its fields.

### Parsing textual numbers

| Arguments | Meaning and use |
| --- | --- |
| `len`, `input`, `base`, `out`, `outcome`, `s`, `start`, `end` | The text range to parse, numeric base and result storage. out/outcome report the value and conversion progress; start/end bound the range. |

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

### Incremental RESP parsing

| Arguments | Meaning and use |
| --- | --- |
| `r` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `buf`, `len`, `reply`, `fn` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

- [`db\redis\redisReaderCreate`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5112)
- [`db\redis\redisReaderCreateWithFunctions`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5123)
- [`db\redis\redisReaderFeed`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5135)
- [`db\redis\redisReaderFree`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5149)
- [`db\redis\redisReaderGetReply`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5161)

### Replies and input-byte transfer

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `data`, `userdata`, `arg`, `watcher`, `el` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `reply`, `buf`, `bufcap` | An input-byte chunk with its length; reply receives the assembled response. fn supplies reply-object factories, while bufcap bounds a provided buffer. |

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
## Asynchronous events and callbacks

An event-loop adapter registers reads, writes and timers for an asynchronous context. The loop invokes handlers; context cleanup must account for those registrations.

| Arguments | Meaning and use |
| --- | --- |
| `ac`, `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `timeout`, `tv`, `events`, `revents` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `data`, `userdata`, `fn`, `arg`, `watcher`, `el`, `base` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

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
## Strings and buffers

SDS strings track length and capacity separately from content. They can grow or shrink; allocation and release must use the selected hiredis allocators.

### Strings with length and capacity

| Arguments | Meaning and use |
| --- | --- |
| `s`, `t`, `len`, `init`, `ptr`, `newlen`, `size`, `s1` | A mutable SDS string, appended data and byte lengths. Retain the returned pointer: changing capacity can relocate the buffer. |
| `argc`, `argv`, `sep`, `seplen`, `count`, `tokens`, `start`, `end` | Join arguments and a separator with its length; split returns tokens/count. start/end select a range, and from/to specify a character replacement map. |
| `fmt`, `varargs`, `ap`, `value` | A format and values for appending formatted text, or a number to convert to SDS. |

- [`db\redis\sdsAllocPtr`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5430)
- [`db\redis\sdsAllocSize`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5442)
- [`db\redis\sdsIncrLen`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5454)
- [`db\redis\sdsMakeRoomFor`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5467)
- [`db\redis\sdsRemoveFreeSpace`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5480)
- [`db\redis\sdsTest`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5492)
- [`db\redis\sds_free`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5505)
- [`db\redis\sds_malloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5517)
- [`db\redis\sds_realloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5529)
- [`db\redis\sdsalloc`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L5542) — sdsalloc() = sdsavail() + sdslen()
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

### Allocators and cleanup

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `size`, `ptr`, `nmemb`, `str`, `ha`, `res` | Memory to free/resize, allocation size or element count. ha provides a compatible set of hiredis allocators. |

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

### Connection buffers

| Arguments | Meaning and use |
| --- | --- |
| `c` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `done` | Receives the completion flag from redisBufferWrite, indicating whether the output buffer has been fully sent. |

- [`db\redis\redisBufferWrite`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L3515)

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

- [`db\redis\apr_redis_add_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5640) — Adds a server to a client object
- [`db\redis\apr_redis_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5653) — Creates a new redisd client object
- [`db\redis\apr_redis_decr`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5668)
- [`db\redis\apr_redis_delete`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5683) — Deletes a key from a server
- [`db\redis\apr_redis_disable_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5697)
- [`db\redis\apr_redis_enable_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5710) — Enables a Server for use again
- [`db\redis\apr_redis_find_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5723) — Finds a Server object based on a hostname/port pair
- [`db\redis\apr_redis_find_server_hash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5737) — Picks a server based on a hash
- [`db\redis\apr_redis_find_server_hash_default`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5750) — server selection compatible with the standard Perl Client.
- [`db\redis\apr_redis_getp`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5764) — Gets a value from the server, allocating the value out of p
- [`db\redis\apr_redis_hash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5781) — Creates a crc32 hash used to split keys between servers
- [`db\redis\apr_redis_hash_crc32`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5795)
- [`db\redis\apr_redis_hash_default`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5809) — hash compatible with the standard Perl Client.
- [`db\redis\apr_redis_incr`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5823)
- [`db\redis\apr_redis_info`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5838) — Query a server's INFO
- [`db\redis\apr_redis_multgetp`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5852) — Gets multiple values from the server, allocating the values out of p
- [`db\redis\apr_redis_ping`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5867)
- [`db\redis\apr_redis_server_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5879) — Creates a new Server Object
- [`db\redis\apr_redis_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5899) — Sets a value by key on the server
- [`db\redis\apr_redis_setex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5915) — Sets a value by key on the server
- [`db\redis\apr_redis_stats`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5932) — Query a server for statistics
- [`db\redis\apr_redis_version`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5946) — Query a server's version

### Parsing numbers from a range

| Arguments | Meaning and use |
| --- | --- |
| `start`, `end`, `out`, `options` | Start/end bounds the character range to parse; out receives the resulting float/double. Options controls numeric syntax recognition. |

- [`db\redis\ffc_from_chars_double`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2713)
- [`db\redis\ffc_from_chars_double_options`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2727)
- [`db\redis\ffc_from_chars_float`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2742)
- [`db\redis\ffc_from_chars_float_options`](../../docs/core_catalog/bindings/databases_hiredis.lm3#L2756)

### Event-loop integration

| Arguments | Meaning and use |
| --- | --- |
| `ac` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `privdata`, `loop` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |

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

### Context, settings and support operations

| Arguments | Meaning and use |
| --- | --- |
| `c`, `ht`, `ac`, `iter`, `redisAsyncCtx` | The selected API object: synchronous/asynchronous client, RESP reader, APR Redis client/server or iterator. It retains state between calls. |
| `sockfd`, `fd`, `node`, `service` | A server/local address or Unix-socket path. fd/sockfd supplies an open socket; addrlen specifies the address-structure size. |
| `interval`, `flags`, `interval_ms`, `timeout_` | Connection/wait settings. tv/timeout uses the time representation defined by the API, interval_ms uses milliseconds and usec uses microseconds; event masks select reads/writes. |
| `privdata`, `data`, `callback`, `privDataPtr`, `user_data`, `runLoop` | A callback, its user data and the event loop. The asynchronous client invokes the handler after an event or reply. |
| `key`, `source`, `buf`, `size`, `len`, `str`, `val`, `type` | A table key/value, byte range or socket option. Socket options use a level, name, value and value size. |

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

[All operator groups](../operators.en.md)
