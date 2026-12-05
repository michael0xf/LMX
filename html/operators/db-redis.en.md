# Redis access

Redis access — the Apache APR-util and hiredis libraries.

[All operator groups](../operators.en.md)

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

### Creating and configuring connections

- `db\redis\redisCheckConnectDone`
- `db\redis\redisConnect`
- `db\redis\redisConnectBindNonBlock`
- `db\redis\redisConnectBindNonBlockWithReuse`
- `db\redis\redisConnectFd`
- `db\redis\redisConnectNonBlock`
- `db\redis\redisConnectUnix`
- `db\redis\redisConnectUnixNonBlock`
- `db\redis\redisConnectWithOptions`
- `db\redis\redisInitiateSSL` — Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.
- `db\redis\redisInitiateSSLWithContext` — Initiate SSL on an existing redisContext.
- `db\redis\redisReconnect` — Reconnect the given context using the saved information.

### Transport and event-loop integration

- `db\redis\redisContextConnectBindTcp`
- `db\redis\redisContextConnectTcp`
- `db\redis\redisContextConnectUnix`
- `db\redis\redisCreateSSLContext`
- `db\redis\redisCreateSSLContextWithOptions` — Helper function to initialize an OpenSSL context that can be used to initiate SSL connections.
- `db\redis\redisFreeSSLContext` — Free a previously created OpenSSL context.
- `db\redis\redisInitOpenSSL` — Helper function to initialize the OpenSSL library.
- `db\redis\redisSSLContextGetError`
- `db\redis\win32_bind`
- `db\redis\win32_connect`

<a id="purpose-commands"></a>
## Commands and arguments

Supply a command as a format string or an argument array with lengths. Append queues it in the output buffer; Command sends it and receives a reply according to the selected context.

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

### Incremental RESP parsing

- `db\redis\redisReaderCreate`
- `db\redis\redisReaderCreateWithFunctions`
- `db\redis\redisReaderFeed`
- `db\redis\redisReaderFree`
- `db\redis\redisReaderGetReply`

### Replies and input-byte transfer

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
## Asynchronous events and callbacks

An event-loop adapter registers reads, writes and timers for an asynchronous context. The loop invokes handlers; context cleanup must account for those registrations.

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
## Strings and buffers

SDS strings track length and capacity separately from content. They can grow or shrink; allocation and release must use the selected hiredis allocators.

### Strings with length and capacity

- `db\redis\sdsAllocPtr`
- `db\redis\sdsAllocSize`
- `db\redis\sdsIncrLen`
- `db\redis\sdsMakeRoomFor`
- `db\redis\sdsRemoveFreeSpace`
- `db\redis\sdsTest`
- `db\redis\sds_free`
- `db\redis\sds_malloc`
- `db\redis\sds_realloc`
- `db\redis\sdsalloc` — sdsalloc() = sdsavail() + sdslen()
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

### Allocators and cleanup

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

### Connection buffers

- `db\redis\redisBufferWrite`

<a id="purpose-resources"></a>
## Support operations

Support interfaces select servers, manage timers, read statistics and connect clients to external event loops. APR Redis and hiredis retain their own contexts and cleanup rules.

### Servers, keys and counters

- `db\redis\apr_redis_add_server` — Adds a server to a client object
- `db\redis\apr_redis_create` — Creates a new redisd client object
- `db\redis\apr_redis_decr`
- `db\redis\apr_redis_delete` — Deletes a key from a server
- `db\redis\apr_redis_disable_server`
- `db\redis\apr_redis_enable_server` — Enables a Server for use again
- `db\redis\apr_redis_find_server` — Finds a Server object based on a hostname/port pair
- `db\redis\apr_redis_find_server_hash` — Picks a server based on a hash
- `db\redis\apr_redis_find_server_hash_default` — server selection compatible with the standard Perl Client.
- `db\redis\apr_redis_getp` — Gets a value from the server, allocating the value out of p
- `db\redis\apr_redis_hash` — Creates a crc32 hash used to split keys between servers
- `db\redis\apr_redis_hash_crc32`
- `db\redis\apr_redis_hash_default` — hash compatible with the standard Perl Client.
- `db\redis\apr_redis_incr`
- `db\redis\apr_redis_info` — Query a server's INFO
- `db\redis\apr_redis_multgetp` — Gets multiple values from the server, allocating the values out of p
- `db\redis\apr_redis_ping`
- `db\redis\apr_redis_server_create` — Creates a new Server Object
- `db\redis\apr_redis_set` — Sets a value by key on the server
- `db\redis\apr_redis_setex` — Sets a value by key on the server
- `db\redis\apr_redis_stats` — Query a server for statistics
- `db\redis\apr_redis_version` — Query a server's version

### Number formatting and conversion errors

- `db\redis\ffc_from_chars_double`
- `db\redis\ffc_from_chars_double_options`
- `db\redis\ffc_from_chars_float`
- `db\redis\ffc_from_chars_float_options`

### Event-loop integration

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

### Context, settings and support operations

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

[All operator groups](../operators.en.md)
