# systems:dyad — method reference

Pinned source version: `915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac`. License: MIT.

<a id="example"></a>
## LMX example · `dyad_getBytesSent`

Read the sent-byte count immediately after `dyad_newStream`, before connecting or writing.

```lm2
NewStreamBytes:
    @net\dyad\dyad_Stream: stream
    return: int
    run:
        return: net\dyad\dyad_getBytesSent(stream)
```

The count is 0. It can serve as the starting point for measuring a later transfer.

[`dyad_getBytesSent`](#method-capi_5d416440fd4f8901)

## Practical examples

- [Remove a listener before a Dyad stream is destroyed](#scenario-more_systems_dyad_listener_lifetime)

## Function examples

[`dyad_getTime`](#worked-capi_afb91618be6565a4)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_68440d9d1f7e342e"></a>
## `dyad_addListener`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `event` | `int` | DYAD_EVENT_* event kind whose listener registration is added or removed. † |
| `callback` | `dyad_Callback` | Listener function invoked with the selected stream event. † |
| `udata` | `@` | Application data stored with this listener and exposed in its dyad event. † |

```c
void dyad_addListener ( dyad_Stream * stream , int event , dyad_Callback callback , void * udata )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
static void onData(dyad_Event *e) {
  dyad_write(e->stream, e->data, e->size);
}

static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
  dyad_writef(e->remote, "echo server\r\n");
}

static void onError(dyad_Event *e) {
  printf("server error: %s\n", e->msg);
}

```

The server uses TCP port 8000 until stopped. Example license — MIT.

**Call shape [`dyad_addListener`](../net.lm2#L8066):**

```lm2
net\dyad\dyad_addListener(input_stream input_event input_callback input_udata)
```

**C implementation:** [dyad.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-884)

Source: [dyad.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-83) · [LMX adapter: net.lm2:8055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8055) · [echoserv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-13)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:83 (dyad: dyad_addListener)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-83) · [LMX adapter: net.lm2:8055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8055)


<a id="method-capi_ca09e4186464a2bb"></a>
## `dyad_atPanic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `dyad_PanicCallback` | Handler invoked when dyad reports a fatal panic condition. † |

**LMX result type:** `dyad_PanicCallback`.

```c
dyad_PanicCallback dyad_atPanic ( dyad_PanicCallback func )
```

**Native result:** `dyad_PanicCallback`.

**Call shape [`dyad_atPanic`](../net.lm2#L7923):**

```lm2
net\dyad\dyad_atPanic(input_func)
```

**C implementation:** [dyad.c:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-859)

Source: [dyad.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-76) · [LMX adapter: net.lm2:7918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7918)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:76 (dyad: dyad_atPanic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-76) · [LMX adapter: net.lm2:7918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7918)


<a id="method-capi_8b31b3ea8acb4da9"></a>
## `dyad_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |

```c
void dyad_close ( dyad_Stream * stream )
```

**Native result:** `void`.

**Call shape [`dyad_close`](../net.lm2#L8183):**

```lm2
net\dyad\dyad_close(input_stream)
```

**C implementation:** [dyad.c:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-922)

Source: [dyad.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-89) · [LMX adapter: net.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8178)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:89 (dyad: dyad_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-89) · [LMX adapter: net.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8178)


<a id="method-capi_630ddf05ab68f9ec"></a>
## `dyad_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `host` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `int`.

```c
int dyad_connect ( dyad_Stream * stream , const char * host , int port )
```

**Native result:** `int`.

**Call shape [`dyad_connect`](../net.lm2#L7958):**

```lm2
net\dyad\dyad_connect(input_stream input_host input_port)
```

**C implementation:** [dyad.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1010)

Source: [dyad.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-82) · [LMX adapter: net.lm2:7948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7948)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:82 (dyad: dyad_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-82) · [LMX adapter: net.lm2:7948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7948)


<a id="method-capi_5162133b7573cf20"></a>
## `dyad_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |

```c
void dyad_end ( dyad_Stream * stream )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

    } else {
      dyad_writef(e->stream, "bad request '%s'", path);
    }
    /* Close stream when all data has been sent */
    dyad_end(e->stream);
  }
}

static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_LINE, onLine, NULL);
}

```

The server needs TCP port 8000. Try paths `/`, `/date`, `/count` and `/ip`. Example license — MIT.

**Call shape [`dyad_end`](../net.lm2#L8189):**

```lm2
net\dyad\dyad_end(input_stream)
```

**C implementation:** [dyad.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-941)

Source: [dyad.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-88) · [LMX adapter: net.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8178) · [httpserv.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=en#line-42)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:88 (dyad: dyad_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-88) · [LMX adapter: net.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8178)


<a id="method-capi_9017edee0747072a"></a>
## `dyad_getAddress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |

**LMX result type:** `const: @char`.

```c
const char * dyad_getAddress ( dyad_Stream * stream )
```

**Native result:** `const char *`.

**Upstream usage excerpt:**

```c

static void onLine(dyad_Event *e) {
  char path[128];
  if (sscanf(e->data, "GET %127s", path) == 1) {
    /* Print request */
    printf("%s %s\n", dyad_getAddress(e->stream), path);
    /* Send header */
    dyad_writef(e->stream, "HTTP/1.1 200 OK\r\n\r\n");
    /* Handle request */
    if (!strcmp(path, "/")) {
      dyad_writef(e->stream, "<html><body><pre>"
                             "<a href='/date'>date</a><br>"
                             "<a href='/count'>count</a><br>"
```

The server needs TCP port 8000. Try paths `/`, `/date`, `/count` and `/ip`. Example license — MIT.

**Call shape [`dyad_getAddress`](../net.lm2#L8136):**

```lm2
net\dyad\dyad_getAddress(input_stream)
```

**C implementation:** [dyad.c:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1134)

Source: [dyad.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-96) · [LMX adapter: net.lm2:8130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8130) · [httpserv.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=en#line-17)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:96 (dyad: dyad_getAddress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-96) · [LMX adapter: net.lm2:8130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8130)


<a id="method-capi_080bdce2df9904b4"></a>
## `dyad_getBytesReceived`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |

**LMX result type:** `int`.

```c
int dyad_getBytesReceived ( dyad_Stream * stream )
```

**Native result:** `int`.

**Call shape [`dyad_getBytesReceived`](../net.lm2#L8156):**

```lm2
net\dyad\dyad_getBytesReceived(input_stream)
```

**C implementation:** [dyad.c:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1149)

Source: [dyad.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-99) · [LMX adapter: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:99 (dyad: dyad_getBytesReceived)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-99) · [LMX adapter: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)


<a id="method-capi_5d416440fd4f8901"></a>
## `dyad_getBytesSent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |

**LMX result type:** `int`.

```c
int dyad_getBytesSent ( dyad_Stream * stream )
```

**Native result:** `int`.

**Call shape [`dyad_getBytesSent`](../net.lm2#L8162):**

```lm2
net\dyad\dyad_getBytesSent(input_stream)
```

**C implementation:** [dyad.c:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1144)

Source: [dyad.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-98) · [LMX adapter: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:98 (dyad: dyad_getBytesSent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-98) · [LMX adapter: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)


<a id="method-capi_f486148b4b283820"></a>
## `dyad_getPort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |

**LMX result type:** `int`.

```c
int dyad_getPort ( dyad_Stream * stream )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_LINE, onLine, NULL);
}

static void onListen(dyad_Event *e) {
  printf("server listening: http://localhost:%d\n", dyad_getPort(e->stream));
}

static void onError(dyad_Event *e) {
  printf("server error: %s\n", e->msg);
}


```

The server needs TCP port 8000. Try paths `/`, `/date`, `/count` and `/ip`. Example license — MIT.

**Call shape [`dyad_getPort`](../net.lm2#L8168):**

```lm2
net\dyad\dyad_getPort(input_stream)
```

**C implementation:** [dyad.c:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1139)

Source: [dyad.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-97) · [LMX adapter: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150) · [httpserv.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=en#line-51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:97 (dyad: dyad_getPort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-97) · [LMX adapter: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)


<a id="method-capi_bc0802f1d25621ff"></a>
## `dyad_getSocket`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |

**LMX result type:** `dyad_Socket`.

```c
dyad_Socket dyad_getSocket ( dyad_Stream * stream )
```

**Native result:** `dyad_Socket`.

**Call shape [`dyad_getSocket`](../net.lm2#L8146):**

```lm2
net\dyad\dyad_getSocket(input_stream)
```

**C implementation:** [dyad.c:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1154)

Source: [dyad.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-100) · [LMX adapter: net.lm2:8140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:100 (dyad: dyad_getSocket)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-100) · [LMX adapter: net.lm2:8140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8140)


<a id="method-capi_eb501fb38ddf8645"></a>
## `dyad_getState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |

**LMX result type:** `int`.

```c
int dyad_getState ( dyad_Stream * stream )
```

**Native result:** `int`.

**Call shape [`dyad_getState`](../net.lm2#L8174):**

```lm2
net\dyad\dyad_getState(input_stream)
```

**C implementation:** [dyad.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1129)

Source: [dyad.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-95) · [LMX adapter: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:95 (dyad: dyad_getState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-95) · [LMX adapter: net.lm2:8150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)


<a id="method-capi_c4c65c183a0edbeb"></a>
## `dyad_getStreamCount`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int dyad_getStreamCount ( void )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
  s = dyad_newStream();
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
    dyad_update();
  }

  return 0;
}
```

The server uses TCP port 8000 until stopped. Example license — MIT.

**Call shape [`dyad_getStreamCount`](../net.lm2#L8100):**

```lm2
net\dyad\dyad_getStreamCount()
```

**C implementation:** [dyad.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-844)

Source: [dyad.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-73) · [LMX adapter: net.lm2:8095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8095) · [echoserv.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-30)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:73 (dyad: dyad_getStreamCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-73) · [LMX adapter: net.lm2:8095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8095)


<a id="method-capi_afb91618be6565a4"></a>
## `dyad_getTime`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
double dyad_getTime ( void )
```

**Native result:** `double`.

**Call shape [`dyad_getTime`](../net.lm2#L8092):**

```lm2
net\dyad\dyad_getTime()
```

<a id="worked-capi_afb91618be6565a4"></a>
**LMX example · `dyad_getTime`**

Measure how far the result of `dyad_getTime` lies from `reference`.

```lm2
double: observed := net\dyad\dyad_getTime()
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [dyad.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-831)

Source: [dyad.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-72) · [LMX adapter: net.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8087)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:72 (dyad: dyad_getTime)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-72) · [LMX adapter: net.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8087)


<a id="method-capi_881aefd1e87296ff"></a>
## `dyad_getVersion`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * dyad_getVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`dyad_getVersion`](../net.lm2#L8084):**

```lm2
net\dyad\dyad_getVersion()
```

**C implementation:** [dyad.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-826)

Source: [dyad.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-71) · [LMX adapter: net.lm2:8079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8079)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:71 (dyad: dyad_getVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-71) · [LMX adapter: net.lm2:8079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8079)


<a id="method-capi_f3883e3d797134ff"></a>
## `dyad_init`

### Arguments

No arguments.

```c
void dyad_init ( void )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  printf("server error: %s\n", e->msg);
}

int main(void) {
  dyad_Stream *s;
  dyad_init();

  s = dyad_newStream();
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
```

The server uses TCP port 8000 until stopped. Example license — MIT.

**Call shape [`dyad_init`](../net.lm2#L8115):**

```lm2
net\dyad\dyad_init()
```

**C implementation:** [dyad.c:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-798)

Source: [dyad.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-68) · [LMX adapter: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111) · [echoserv.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-23)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:68 (dyad: dyad_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-68) · [LMX adapter: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111)

<a id="scenario-more_systems_dyad_listener_lifetime"></a>
**Remove a listener before a Dyad stream is destroyed**

Create two unconnected streams and attach a destruction listener to each. Remove the second stream’s listener before running the event loop.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/systems_dyad.lm2"

MoreSystemsDyadListenerLifetime:
    return: int
    run:
        int: destroyed := 0
        net\dyad\dyad_init()
        net\dyad\dyad_setUpdateTimeout(0)
        @net\dyad\dyad_Stream: first := net\dyad\dyad_newStream()
        @net\dyad\dyad_Stream: second := net\dyad\dyad_newStream()
        Standard\assert(first != 0 && second != 0 && net\dyad\dyad_getStreamCount() = 2)
        net\dyad\dyad_addListener(first DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
        net\dyad\dyad_addListener(second DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
        net\dyad\dyad_removeListener(second DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
        net\dyad\dyad_update()
        Standard\assert(net\dyad\dyad_getStreamCount() = 0 && destroyed = 1)
        net\dyad\dyad_shutdown()
        Standard\puts("Dyad: 2 streams released, 1 listener called")
        return: 0
```

The loop releases both closed streams but increments the callback counter only once. Listener registration and stream lifetime are managed separately.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.lm3&lang=en&ref=main#line-1)


<a id="method-capi_03653648ed0903e6"></a>
## `dyad_listen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `int`.

```c
int dyad_listen ( dyad_Stream * stream , int port )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
  dyad_init();

  s = dyad_newStream();
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
    dyad_update();
  }

  return 0;
}
```

The server uses TCP port 8000 until stopped. Example license — MIT.

**Call shape [`dyad_listen`](../net.lm2#L8050):**

```lm2
net\dyad\dyad_listen(input_stream input_port)
```

**C implementation:** [dyad.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1005)

Source: [dyad.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-79) · [LMX adapter: net.lm2:8042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8042) · [echoserv.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-28)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:79 (dyad: dyad_listen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-79) · [LMX adapter: net.lm2:8042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8042)


<a id="method-capi_790a2019d66ce168"></a>
## `dyad_listenEx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `host` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `backlog` | `int` | Maximum pending-connection backlog requested for the listening socket. † |

**LMX result type:** `int`.

```c
int dyad_listenEx ( dyad_Stream * stream , const char * host , int port , int backlog )
```

**Native result:** `int`.

**Call shape [`dyad_listenEx`](../net.lm2#L7975):**

```lm2
net\dyad\dyad_listenEx(input_stream input_host input_port input_backlog)
```

**C implementation:** [dyad.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-951)

Source: [dyad.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-80) · [LMX adapter: net.lm2:7963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7963)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:80 (dyad: dyad_listenEx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-80) · [LMX adapter: net.lm2:7963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7963)


<a id="method-capi_82f44c29c13d60b5"></a>
## `dyad_newStream`

### Arguments

No arguments.

**LMX result type:** `@dyad_Stream`.

```c
dyad_Stream * dyad_newStream ( void )
```

**Native result:** `dyad_Stream *`.

**Upstream usage excerpt:**

```c

int main(void) {
  dyad_Stream *s;
  dyad_init();

  s = dyad_newStream();
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
    dyad_update();
  }
```

The server uses TCP port 8000 until stopped. Example license — MIT.

**Call shape [`dyad_newStream`](../net.lm2#L8108):**

```lm2
net\dyad\dyad_newStream()
```

**C implementation:** [dyad.c:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-870)

Source: [dyad.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-78) · [LMX adapter: net.lm2:8103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8103) · [echoserv.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-25)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:78 (dyad: dyad_newStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-78) · [LMX adapter: net.lm2:8103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8103)


<a id="method-capi_d99ba88aa0fa73fb"></a>
## `dyad_removeAllListeners`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `event` | `int` | DYAD_EVENT_* event kind whose listener registration is added or removed. † |

```c
void dyad_removeAllListeners ( dyad_Stream * stream , int event )
```

**Native result:** `void`.

**Call shape [`dyad_removeAllListeners`](../net.lm2#L8027):**

```lm2
net\dyad\dyad_removeAllListeners(input_stream input_event)
```

**C implementation:** [dyad.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-908)

Source: [dyad.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-87) · [LMX adapter: net.lm2:8020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8020)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:87 (dyad: dyad_removeAllListeners)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-87) · [LMX adapter: net.lm2:8020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8020)


<a id="method-capi_3e7dd30bcd6cc18a"></a>
## `dyad_removeListener`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `event` | `int` | DYAD_EVENT_* event kind whose listener registration is added or removed. † |
| `callback` | `dyad_Callback` | Listener function invoked with the selected stream event. † |
| `udata` | `@` | Application data stored with this listener and exposed in its dyad event. † |

```c
void dyad_removeListener ( dyad_Stream * stream , int event , dyad_Callback callback , void * udata )
```

**Native result:** `void`.

**Call shape [`dyad_removeListener`](../net.lm2#L8075):**

```lm2
net\dyad\dyad_removeListener(input_stream input_event input_callback input_udata)
```

**C implementation:** [dyad.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-895)

Source: [dyad.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-85) · [LMX adapter: net.lm2:8055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8055)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:85 (dyad: dyad_removeListener)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-85) · [LMX adapter: net.lm2:8055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8055)


<a id="method-capi_38999bb868130675"></a>
## `dyad_setNoDelay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `opt` | `int` | Whether to enable TCP_NODELAY and disable Nagle buffering for this stream. † |

```c
void dyad_setNoDelay ( dyad_Stream * stream , int opt )
```

**Native result:** `void`.

**Call shape [`dyad_setNoDelay`](../net.lm2#L8038):**

```lm2
net\dyad\dyad_setNoDelay(input_stream input_opt)
```

**C implementation:** [dyad.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1123)

Source: [dyad.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-94) · [LMX adapter: net.lm2:8031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8031)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:94 (dyad: dyad_setNoDelay)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-94) · [LMX adapter: net.lm2:8031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8031)


<a id="method-capi_fc57773ffeb3deb7"></a>
## `dyad_setTickInterval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seconds` | `double` | Interval in seconds between periodic tick events. † |

```c
void dyad_setTickInterval ( double seconds )
```

**Native result:** `void`.

**Call shape [`dyad_setTickInterval`](../net.lm2#L7888):**

```lm2
net\dyad\dyad_setTickInterval(input_seconds)
```

**C implementation:** [dyad.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-849)

Source: [dyad.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-74) · [LMX adapter: net.lm2:7884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7884)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:74 (dyad: dyad_setTickInterval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-74) · [LMX adapter: net.lm2:7884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7884)


<a id="method-capi_982ae3c518460d9d"></a>
## `dyad_setTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `seconds` | `double` | Stream inactivity timeout in seconds. † |

```c
void dyad_setTimeout ( dyad_Stream * stream , double seconds )
```

**Native result:** `void`.

**Call shape [`dyad_setTimeout`](../net.lm2#L8015):**

```lm2
net\dyad\dyad_setTimeout(input_stream input_seconds)
```

**C implementation:** [dyad.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1118)

Source: [dyad.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-93) · [LMX adapter: net.lm2:8008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8008)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:93 (dyad: dyad_setTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-93) · [LMX adapter: net.lm2:8008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8008)


<a id="method-capi_5b61c4462fba5bdb"></a>
## `dyad_setUpdateTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seconds` | `double` | Maximum wait duration in seconds used by the update event loop. † |

```c
void dyad_setUpdateTimeout ( double seconds )
```

**Native result:** `void`.

**Call shape [`dyad_setUpdateTimeout`](../net.lm2#L7893):**

```lm2
net\dyad\dyad_setUpdateTimeout(input_seconds)
```

**C implementation:** [dyad.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-854)

Source: [dyad.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-75) · [LMX adapter: net.lm2:7884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7884)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:75 (dyad: dyad_setUpdateTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-75) · [LMX adapter: net.lm2:7884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7884)


<a id="method-capi_ee3b2ae7082936e1"></a>
## `dyad_shutdown`

### Arguments

No arguments.

```c
void dyad_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`dyad_shutdown`](../net.lm2#L8120):**

```lm2
net\dyad\dyad_shutdown()
```

**C implementation:** [dyad.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-812)

Source: [dyad.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-70) · [LMX adapter: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:70 (dyad: dyad_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-70) · [LMX adapter: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111)


<a id="method-capi_3b09078e8b02fff1"></a>
## `dyad_update`

### Arguments

No arguments.

```c
void dyad_update ( void )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
  dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
  dyad_listen(s, 8000);

  while (dyad_getStreamCount() > 0) {
    dyad_update();
  }

  return 0;
}
```

The server uses TCP port 8000 until stopped. Example license — MIT.

**Call shape [`dyad_update`](../net.lm2#L8125):**

```lm2
net\dyad\dyad_update()
```

**C implementation:** [dyad.c:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-677)

Source: [dyad.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-69) · [LMX adapter: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111) · [echoserv.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-31)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:69 (dyad: dyad_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-69) · [LMX adapter: net.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111)


<a id="method-capi_8532646cddeca41c"></a>
## `dyad_vwritef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `fmt` | `const: @char` | Printf-style format used to construct text queued for network transmission. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

```c
void dyad_vwritef ( dyad_Stream * stream , const char * fmt , va_list args )
```

**Native result:** `void`.

**Call shape [`dyad_vwritef`](../net.lm2#L7989):**

```lm2
net\dyad\dyad_vwritef(input_stream input_fmt input_args)
```

**C implementation:** [dyad.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1048)

Source: [dyad.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-91) · [LMX adapter: net.lm2:7980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7980)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:91 (dyad: dyad_vwritef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-91) · [LMX adapter: net.lm2:7980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7980)


<a id="method-capi_f98987410de1e9b6"></a>
## `dyad_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `data` | `const: @` | Source bytes queued for transmission through the stream. † |
| `size` | `int` | Number of source bytes queued for transmission. † |

```c
void dyad_write ( dyad_Stream * stream , const void * data , int size )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
#include "dyad.h"

/* An echo server: Echos any data received by a client back to the client */

static void onData(dyad_Event *e) {
  dyad_write(e->stream, e->data, e->size);
}

static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
  dyad_writef(e->remote, "echo server\r\n");
}

```

The server uses TCP port 8000 until stopped. Example license — MIT.

**Call shape [`dyad_write`](../net.lm2#L8003):**

```lm2
net\dyad\dyad_write(input_stream input_data input_size)
```

**C implementation:** [dyad.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1039)

Source: [dyad.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-90) · [LMX adapter: net.lm2:7994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7994) · [echoserv.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-9)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:90 (dyad: dyad_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-90) · [LMX adapter: net.lm2:7994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7994)


<a id="method-capi_0e33c3e6a20bce52"></a>
## `dyad_writef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | Network stream state containing its socket, connection state, input/output buffers and registered event listeners. † |
| `fmt` | `const: @char` | Printf-style format used to construct text queued for network transmission. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void dyad_writef ( dyad_Stream * stream , const char * fmt , ... )
```

**Native result:** `void`.

**Call form `dyad_writef`:** variadic arguments require a finite typed specialization

**Upstream usage excerpt:**

```c
  dyad_write(e->stream, e->data, e->size);
}

static void onAccept(dyad_Event *e) {
  dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
  dyad_writef(e->remote, "echo server\r\n");
}

static void onError(dyad_Event *e) {
  printf("server error: %s\n", e->msg);
}

int main(void) {
```

The server uses TCP port 8000 until stopped. Example license — MIT.

**C implementation:** [dyad.c:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1110)

Source: [dyad.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-92) · [LMX description: systems_dyad.lmx:71](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_dyad.lmx&lang=en#line-71) · [echoserv.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-14)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:92 (dyad: dyad_writef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-92) · [LMX description: systems_dyad.lmx:71](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_dyad.lmx&lang=en#line-71)
