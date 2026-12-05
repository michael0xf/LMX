# dyad

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

<a id="library-systems-dyad"></a>
## dyad

Asynchronous event-driven TCP streams maintain byte counters independently of user callbacks.

[Library help](../../docs/core_catalog/bindings/systems_dyad.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/systems_dyad.lm3) · [Operation catalog](../../docs/core_catalog/catalog/systems_dyad.lmx)

### Example

Read the sent-byte counter from a newly allocated stream before any connection or write.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_dyad\capi_5d416440fd4f8901(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_stream` | A nonnull stream returned by dyad\_newStream in an initialized fixture, with no connect, listen or write operation performed. |

Conditions of this example:

- Run this fixture in an isolated dyad lifecycle and check stream allocation.
- The fixture closes the stream and performs the library's normal cleanup; the counter accessor does not take ownership.

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/systems_dyad.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`net\dyad_addListener`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L83) | `void dyad_addListener ( dyad_Stream * stream , int event , dyad_Callback callback , void * udata )` |
| [`net\dyad_atPanic`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L76) | `dyad_PanicCallback dyad_atPanic ( dyad_PanicCallback func )` |
| [`net\dyad_close`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L89) | `void dyad_close ( dyad_Stream * stream )` |
| [`net\dyad_connect`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L82) | `int dyad_connect ( dyad_Stream * stream , const char * host , int port )` |
| [`net\dyad_end`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L88) | `void dyad_end ( dyad_Stream * stream )` |
| [`net\dyad_getAddress`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L96) | `const char * dyad_getAddress ( dyad_Stream * stream )` |
| [`net\dyad_getBytesReceived`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L99) | `int dyad_getBytesReceived ( dyad_Stream * stream )` |
| [`net\dyad_getBytesSent`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L98) | `int dyad_getBytesSent ( dyad_Stream * stream )` |
| [`net\dyad_getPort`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L97) | `int dyad_getPort ( dyad_Stream * stream )` |
| [`net\dyad_getSocket`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L100) | `dyad_Socket dyad_getSocket ( dyad_Stream * stream )` |
| [`net\dyad_getState`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L95) | `int dyad_getState ( dyad_Stream * stream )` |
| [`net\dyad_getStreamCount`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L73) | `int dyad_getStreamCount ( void )` |
| [`net\dyad_getTime`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L72) | `double dyad_getTime ( void )` |
| [`net\dyad_getVersion`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L71) | `const char * dyad_getVersion ( void )` |
| [`net\dyad_init`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L68) | `void dyad_init ( void )` |
| [`net\dyad_listen`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L79) | `int dyad_listen ( dyad_Stream * stream , int port )` |
| [`net\dyad_listenEx`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L80) | `int dyad_listenEx ( dyad_Stream * stream , const char * host , int port , int backlog )` |
| [`net\dyad_newStream`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L78) | `dyad_Stream * dyad_newStream ( void )` |
| [`net\dyad_removeAllListeners`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L87) | `void dyad_removeAllListeners ( dyad_Stream * stream , int event )` |
| [`net\dyad_removeListener`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L85) | `void dyad_removeListener ( dyad_Stream * stream , int event , dyad_Callback callback , void * udata )` |
| [`net\dyad_setNoDelay`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L94) | `void dyad_setNoDelay ( dyad_Stream * stream , int opt )` |
| [`net\dyad_setTickInterval`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L74) | `void dyad_setTickInterval ( double seconds )` |
| [`net\dyad_setTimeout`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L93) | `void dyad_setTimeout ( dyad_Stream * stream , double seconds )` |
| [`net\dyad_setUpdateTimeout`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L75) | `void dyad_setUpdateTimeout ( double seconds )` |
| [`net\dyad_shutdown`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L70) | `void dyad_shutdown ( void )` |
| [`net\dyad_update`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L69) | `void dyad_update ( void )` |
| [`net\dyad_vwritef`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L91) | `void dyad_vwritef ( dyad_Stream * stream , const char * fmt , va_list args )` |
| [`net\dyad_write`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L90) | `void dyad_write ( dyad_Stream * stream , const void * data , int size )` |
| [`net\dyad_writef`](../../third_party/lmx_c99_compact/vendor/dyad/src/dyad.h#L92) | `void dyad_writef ( dyad_Stream * stream , const char * fmt , ... )` |

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
