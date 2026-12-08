# systems:dyad — method reference

Pinned source version: `915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_68440d9d1f7e342e"></a>
## `dyad_addListener`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `event` | `int` | — |
| `callback` | `dyad_Callback` | — |
| `udata` | `@` | — |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

**Call shape [`dyad_addListener`](../net.lm2#L8049):**

```lm2
net\dyad\dyad_addListener(input_stream input_event input_callback input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:83](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L83) · [echoserv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_addListener](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L83)


<a id="method-capi_ca09e4186464a2bb"></a>
## `dyad_atPanic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `dyad_PanicCallback` | — |

**LMX result type:** `dyad_PanicCallback`.

```c
dyad_PanicCallback dyad_atPanic ( dyad_PanicCallback func )
```

**Native result:** `dyad_PanicCallback`.

**Call shape [`dyad_atPanic`](../net.lm2#L7915):**

```lm2
net\dyad\dyad_atPanic(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:76](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_atPanic](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L76)


<a id="method-capi_8b31b3ea8acb4da9"></a>
## `dyad_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |

```c
void dyad_close ( dyad_Stream * stream )
```

**Native result:** `void`.

**Call shape [`dyad_close`](../net.lm2#L8158):**

```lm2
net\dyad\dyad_close(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:89](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_close](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L89)


<a id="method-capi_630ddf05ab68f9ec"></a>
## `dyad_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `host` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `int`.

```c
int dyad_connect ( dyad_Stream * stream , const char * host , int port )
```

**Native result:** `int`.

**Call shape [`dyad_connect`](../net.lm2#L7949):**

```lm2
net\dyad\dyad_connect(input_stream input_host input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:82](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L82)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_connect](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L82)


<a id="method-capi_5162133b7573cf20"></a>
## `dyad_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; запросы к /, /date, /count или /ip.

**Call shape [`dyad_end`](../net.lm2#L8163):**

```lm2
net\dyad\dyad_end(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:88](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L88) · [httpserv.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/httpserv.c#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_end](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L88)


<a id="method-capi_9017edee0747072a"></a>
## `dyad_getAddress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |

**LMX result type:** `const_char_ptr`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; запросы к /, /date, /count или /ip.

**Call shape [`dyad_getAddress`](../net.lm2#L8117):**

```lm2
net\dyad\dyad_getAddress(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:96](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L96) · [httpserv.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/httpserv.c#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getAddress](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L96)


<a id="method-capi_080bdce2df9904b4"></a>
## `dyad_getBytesReceived`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |

**LMX result type:** `int`.

```c
int dyad_getBytesReceived ( dyad_Stream * stream )
```

**Native result:** `int`.

**Call shape [`dyad_getBytesReceived`](../net.lm2#L8135):**

```lm2
net\dyad\dyad_getBytesReceived(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:99](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getBytesReceived](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L99)


<a id="method-capi_5d416440fd4f8901"></a>
## `dyad_getBytesSent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |

**LMX result type:** `int`.

```c
int dyad_getBytesSent ( dyad_Stream * stream )
```

**Native result:** `int`.

**Call shape [`dyad_getBytesSent`](../net.lm2#L8140):**

```lm2
net\dyad\dyad_getBytesSent(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:98](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getBytesSent](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L98)


<a id="method-capi_f486148b4b283820"></a>
## `dyad_getPort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; запросы к /, /date, /count или /ip.

**Call shape [`dyad_getPort`](../net.lm2#L8145):**

```lm2
net\dyad\dyad_getPort(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:97](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L97) · [httpserv.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/httpserv.c#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getPort](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L97)


<a id="method-capi_bc0802f1d25621ff"></a>
## `dyad_getSocket`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |

**LMX result type:** `dyad_Socket`.

```c
dyad_Socket dyad_getSocket ( dyad_Stream * stream )
```

**Native result:** `dyad_Socket`.

**Call shape [`dyad_getSocket`](../net.lm2#L8126):**

```lm2
net\dyad\dyad_getSocket(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:100](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getSocket](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L100)


<a id="method-capi_eb501fb38ddf8645"></a>
## `dyad_getState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |

**LMX result type:** `int`.

```c
int dyad_getState ( dyad_Stream * stream )
```

**Native result:** `int`.

**Call shape [`dyad_getState`](../net.lm2#L8150):**

```lm2
net\dyad\dyad_getState(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:95](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getState](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L95)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

**Call shape [`dyad_getStreamCount`](../net.lm2#L8082):**

```lm2
net\dyad\dyad_getStreamCount()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dyad.h:73](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L73) · [echoserv.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getStreamCount](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L73)


<a id="method-capi_afb91618be6565a4"></a>
## `dyad_getTime`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
double dyad_getTime ( void )
```

**Native result:** `double`.

**Call shape [`dyad_getTime`](../net.lm2#L8074):**

```lm2
net\dyad\dyad_getTime()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dyad.h:72](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getTime](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L72)


<a id="method-capi_881aefd1e87296ff"></a>
## `dyad_getVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * dyad_getVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`dyad_getVersion`](../net.lm2#L8066):**

```lm2
net\dyad\dyad_getVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dyad.h:71](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getVersion](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L71)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

**Call shape [`dyad_init`](../net.lm2#L8097):**

```lm2
net\dyad\dyad_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dyad.h:68](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L68) · [echoserv.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_init](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L68)


<a id="method-capi_03653648ed0903e6"></a>
## `dyad_listen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

**Call shape [`dyad_listen`](../net.lm2#L8034):**

```lm2
net\dyad\dyad_listen(input_stream input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:79](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L79) · [echoserv.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L28)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_listen](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L79)


<a id="method-capi_790a2019d66ce168"></a>
## `dyad_listenEx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `host` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `backlog` | `int` | — |

**LMX result type:** `int`.

```c
int dyad_listenEx ( dyad_Stream * stream , const char * host , int port , int backlog )
```

**Native result:** `int`.

**Call shape [`dyad_listenEx`](../net.lm2#L7965):**

```lm2
net\dyad\dyad_listenEx(input_stream input_host input_port input_backlog)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:80](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L80)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_listenEx](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L80)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

**Call shape [`dyad_newStream`](../net.lm2#L8090):**

```lm2
net\dyad\dyad_newStream()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dyad.h:78](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L78) · [echoserv.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_newStream](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L78)


<a id="method-capi_d99ba88aa0fa73fb"></a>
## `dyad_removeAllListeners`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `event` | `int` | — |

```c
void dyad_removeAllListeners ( dyad_Stream * stream , int event )
```

**Native result:** `void`.

**Call shape [`dyad_removeAllListeners`](../net.lm2#L8013):**

```lm2
net\dyad\dyad_removeAllListeners(input_stream input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:87](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_removeAllListeners](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L87)


<a id="method-capi_3e7dd30bcd6cc18a"></a>
## `dyad_removeListener`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `event` | `int` | — |
| `callback` | `dyad_Callback` | — |
| `udata` | `@` | — |

```c
void dyad_removeListener ( dyad_Stream * stream , int event , dyad_Callback callback , void * udata )
```

**Native result:** `void`.

**Call shape [`dyad_removeListener`](../net.lm2#L8057):**

```lm2
net\dyad\dyad_removeListener(input_stream input_event input_callback input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:85](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_removeListener](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L85)


<a id="method-capi_38999bb868130675"></a>
## `dyad_setNoDelay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `opt` | `int` | — |

```c
void dyad_setNoDelay ( dyad_Stream * stream , int opt )
```

**Native result:** `void`.

**Call shape [`dyad_setNoDelay`](../net.lm2#L8023):**

```lm2
net\dyad\dyad_setNoDelay(input_stream input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:94](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_setNoDelay](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L94)


<a id="method-capi_fc57773ffeb3deb7"></a>
## `dyad_setTickInterval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seconds` | `double` | — |

```c
void dyad_setTickInterval ( double seconds )
```

**Native result:** `void`.

**Call shape [`dyad_setTickInterval`](../net.lm2#L7880):**

```lm2
net\dyad\dyad_setTickInterval(input_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:74](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_setTickInterval](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L74)


<a id="method-capi_982ae3c518460d9d"></a>
## `dyad_setTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `seconds` | `double` | — |

```c
void dyad_setTimeout ( dyad_Stream * stream , double seconds )
```

**Native result:** `void`.

**Call shape [`dyad_setTimeout`](../net.lm2#L8002):**

```lm2
net\dyad\dyad_setTimeout(input_stream input_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:93](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_setTimeout](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L93)


<a id="method-capi_5b61c4462fba5bdb"></a>
## `dyad_setUpdateTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seconds` | `double` | — |

```c
void dyad_setUpdateTimeout ( double seconds )
```

**Native result:** `void`.

**Call shape [`dyad_setUpdateTimeout`](../net.lm2#L7885):**

```lm2
net\dyad\dyad_setUpdateTimeout(input_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:75](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_setUpdateTimeout](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L75)


<a id="method-capi_ee3b2ae7082936e1"></a>
## `dyad_shutdown`

### Arguments

No arguments.

```c
void dyad_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`dyad_shutdown`](../net.lm2#L8102):**

```lm2
net\dyad\dyad_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dyad.h:70](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_shutdown](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L70)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

**Call shape [`dyad_update`](../net.lm2#L8107):**

```lm2
net\dyad\dyad_update()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dyad.h:69](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L69) · [echoserv.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_update](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L69)


<a id="method-capi_8532646cddeca41c"></a>
## `dyad_vwritef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `fmt` | `const_char_ptr` | — |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

```c
void dyad_vwritef ( dyad_Stream * stream , const char * fmt , va_list args )
```

**Native result:** `void`.

**Call shape [`dyad_vwritef`](../net.lm2#L7978):**

```lm2
net\dyad\dyad_vwritef(input_stream input_fmt input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:91](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_vwritef](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L91)


<a id="method-capi_f98987410de1e9b6"></a>
## `dyad_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `data` | `const_void_ptr` | — |
| `size` | `int` | — |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

**Call shape [`dyad_write`](../net.lm2#L7991):**

```lm2
net\dyad\dyad_write(input_stream input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dyad.h:90](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L90) · [echoserv.c:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L9)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_write](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L90)


<a id="method-capi_0e33c3e6a20bce52"></a>
## `dyad_writef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@dyad_Stream` | — |
| `fmt` | `const_char_ptr` | — |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

Source: [dyad.h:92](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L92) · [echoserv.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L14)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_writef](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L92)
