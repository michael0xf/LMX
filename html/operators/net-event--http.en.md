# HTTP servers and requests

HTTP servers and requests — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

An HTTP server connects a listening address with path handlers. A client creates a connection and a request; headers and body are populated separately. URI operations split a request address into its components.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9942) | Portable event dispatch and buffered I/O. |

<a id="purpose-http"></a>
## HTTP servers and requests

### Server request handling

Bind a server to an address and install handlers; a response contains a status, headers and a body.

| Arguments | Purpose and use |
| --- | --- |
| `http`, `base`, `fd`, `listener`, `bound_socket`, `bound`, `address`, `port` | Http is the server and base its loop. Accept/bind takes an existing fd/listener or local address/port. Bound_socket/bound selects a registered listener. |
| `alias`, `pattern`, `vhost`, `uri`, `path`, `headers` | Alias/pattern selects a hostname; vhost serves matching names. Path/uri selects a route. Parse_query writes parsed pairs into headers. |
| `req`, `error`, `code`, `reason`, `databuf` | Req is the request being answered. Error/code and reason set the HTTP status. Databuf supplies the body/chunk; sending drains its data. |
| `cb`, `arg`, `cb_arg`, `function`, `argument` | Set_cb/gencb installs request handlers; bevcb creates a bufferevent. The chunk callback reports completion of a reply chunk. Foreach invokes function with argument for listeners. |
| `methods`, `content_type`, `flags`, `max_body_size`, `timeout_in_secs`, `tv` | Methods is the allowed HTTP-method mask; content_type is the default MIME type. Max_body_size limits body bytes; flags selects server behavior. Timeout uses seconds or timeval. |

- [`net\event\evhttp_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14473)

  Makes an HTTP server accept connections on the specified socket.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evhttp_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14473):**

  ```lm2
  net\event\libevent\evhttp_accept_socket(input_http input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3750)

  Source: [http.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L117) · [http.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5c55989ab83d6f48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14486)

  Like evhttp_accept_socket(), but returns a handle for referencing the socket.

  **Result:** Handle for the socket on success, NULL on failure.

  **Call shape [`evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14486):**

  ```lm2
  net\event\libevent\evhttp_accept_socket_with_handle(input_http input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3771)

  Source: [http.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L136) · [http.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5bb74b73b35094a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_add_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14309)

  Add a server alias to an http object. The http object can be a virtual host or the main server.

  **Call shape [`evhttp_add_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14309):**

  ```lm2
  net\event\libevent\evhttp_add_server_alias(input_http input_alias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3972)

  Source: [http.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L338) · [http.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2bd6e4f6532a56b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_add_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L14395)

  Adds a virtual host to the http server.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_add_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L14395):**

  ```lm2
  net\event\libevent\evhttp_add_virtual_host(input_http input_pattern input_vhost)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3940)

  Source: [http.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L301) · [http.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bde3e99fb7c38eaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_listener`](../../docs/core_catalog/bindings/net.lm2#L14552)

  The most low-level evhttp_bind/accept method: takes an evconnlistener, and returns an evhttp_bound_socket. The listener will be freed when the bound socket is freed.

  **Call shape [`evhttp_bind_listener`](../../docs/core_catalog/bindings/net.lm2#L14552):**

  ```lm2
  net\event\libevent\evhttp_bind_listener(input_http input_listener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3794)

  Source: [http.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L149) · [http.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eabf091a57387b23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_socket`](../../docs/core_catalog/bindings/net.lm2#L14344)

  Binds an HTTP server on the specified address and port.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evhttp_bind_socket`](../../docs/core_catalog/bindings/net.lm2#L14344):**

  ```lm2
  net\event\libevent\evhttp_bind_socket(input_http input_address input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3711)

  Source: [http.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L88) · [http.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ca643d15856b170c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14359)

  Like evhttp_bind_socket(), but returns a handle for referencing the socket.

  **Result:** Handle for the socket on success, NULL on failure.

  **Call shape [`evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14359):**

  ```lm2
  net\event\libevent\evhttp_bind_socket_with_handle(input_http input_address input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3721)

  Source: [http.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L103) · [http.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a2a01e26d3708aa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/net.lm2#L16333)

  Get the raw file descriptor referenced by an evhttp_bound_socket.

  **Result:** the file descriptor used by the bound socket

  **Call shape [`evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/net.lm2#L16333):**

  ```lm2
  net\event\libevent\evhttp_bound_socket_get_fd(input_bound_socket)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3810)

  Source: [http.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L197) · [http.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d025311c594369c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/net.lm2#L16343)

  Return the listener used to implement a bound socket.

  **Call shape [`evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/net.lm2#L16343):**

  ```lm2
  net\event\libevent\evhttp_bound_socket_get_listener(input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3816)

  Source: [http.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L157) · [http.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c2a93e7f95d112a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_del_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14564)

  Makes an HTTP server stop accepting connections on the specified socket

  **Call shape [`evhttp_del_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14564):**

  ```lm2
  net\event\libevent\evhttp_del_accept_socket(input_http input_bound_socket)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3822)

  Source: [http.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L177) · [http.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_30afa1f6ae05543a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_del_cb`](../../docs/core_catalog/bindings/net.lm2#L14297)

  Removes the callback for a specified URI

  **Call shape [`evhttp_del_cb`](../../docs/core_catalog/bindings/net.lm2#L14297):**

  ```lm2
  net\event\libevent\evhttp_del_cb(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4106)

  Source: [http.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L264) · [http.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1f3cd0042ad3460d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/net.lm2#L14538)

  Applies the function specified in the first argument to all evhttp_bound_sockets associated with "http". The user must not attempt to free or remove any connections, sockets or listeners in the callback "function".

  **Call shape [`evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/net.lm2#L14538):**

  ```lm2
  net\event\libevent\evhttp_foreach_bound_socket(input_http input_function input_argument)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3760)

  Source: [http.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L164) · [http.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c26ff7340a8e52d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_free`](../../docs/core_catalog/bindings/net.lm2#L16297)

  Free the previously created HTTP server.

  **Call shape [`evhttp_free`](../../docs/core_catalog/bindings/net.lm2#L16297):**

  ```lm2
  net\event\libevent\evhttp_free(input_http)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3893)

  Source: [http.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L207) · [http.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a1c4b0d22b097ff1).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_new`](../../docs/core_catalog/bindings/net.lm2#L16254)

  Create a new HTTP server.

  **Result:** a pointer to a newly initialized evhttp server structure or NULL
  on error

  **Call shape [`evhttp_new`](../../docs/core_catalog/bindings/net.lm2#L16254):**

  ```lm2
  net\event\libevent\evhttp_new(input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3860)

  Source: [http.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L77) · [http.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_572f1648d8ca40a0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_parse_query`](../../docs/core_catalog/bindings/net.lm2#L11322)

  Helper function to parse out arguments in a query.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_parse_query`](../../docs/core_catalog/bindings/net.lm2#L11322):**

  ```lm2
  net\event\libevent\evhttp_parse_query(input_uri input_headers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3486)

  Source: [http.h:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L967) · [http.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L987)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2f15a2a0fee8a0fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_parse_query_str`](../../docs/core_catalog/bindings/net.lm2#L11330)

  Helper function to parse out arguments from the query portion of an HTTP URI.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_parse_query_str`](../../docs/core_catalog/bindings/net.lm2#L11330):**

  ```lm2
  net\event\libevent\evhttp_parse_query_str(input_uri input_headers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3491)

  Source: [http.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L989) · [http.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1007)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f00fc103fd28b9a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14316)

  Remove a server alias from an http object.

  **Call shape [`evhttp_remove_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14316):**

  ```lm2
  net\event\libevent\evhttp_remove_server_alias(input_http input_alias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3992)

  Source: [http.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L349) · [http.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f873a67c69bb23c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L16310)

  Removes a virtual host from the http server.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L16310):**

  ```lm2
  net\event\libevent\evhttp_remove_virtual_host(input_http input_vhost)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3958)

  Source: [http.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L327) · [http.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d307ed394366d75a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_error`](../../docs/core_catalog/bindings/net.lm2#L14646)

  Send an HTML error message to the client.

  **Call shape [`evhttp_send_error`](../../docs/core_catalog/bindings/net.lm2#L14646):**

  ```lm2
  net\event\libevent\evhttp_send_error(input_req input_error input_reason)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2967)

  Source: [http.c:2962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2962) · [http.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f7ca4e19496bb2a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply`](../../docs/core_catalog/bindings/net.lm2#L14662)

  Send an HTML reply to the client.

  **Call shape [`evhttp_send_reply`](../../docs/core_catalog/bindings/net.lm2#L14662):**

  ```lm2
  net\event\libevent\evhttp_send_reply(input_req input_code input_reason input_databuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3024)

  Source: [http.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L404) · [http.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ce9357ef813eeca1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/net.lm2#L14674)

  Send another data chunk as part of an ongoing chunked reply.

  **Call shape [`evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/net.lm2#L14674):**

  ```lm2
  net\event\libevent\evhttp_send_reply_chunk(input_req input_databuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3087)

  Source: [http.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L441) · [http.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b835b94b91ad8ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/net.lm2#L14690)

  Send another data chunk as part of an ongoing chunked reply.

  **Call shape [`evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/net.lm2#L14690):**

  ```lm2
  net\event\libevent\evhttp_send_reply_chunk_with_cb(input_arg1 input_arg2 input_cb input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3060)

  Source: [http.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L456) · [http.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d9e629ddcc3bd2c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_end`](../../docs/core_catalog/bindings/net.lm2#L16493)

  Complete a chunked reply, freeing the request as appropriate.

  **Call shape [`evhttp_send_reply_end`](../../docs/core_catalog/bindings/net.lm2#L16493):**

  ```lm2
  net\event\libevent\evhttp_send_reply_end(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3092)

  Source: [http.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L473) · [http.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cc453a7502d3306f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_start`](../../docs/core_catalog/bindings/net.lm2#L14632)

  Initiate a reply that uses Transfer-Encoding chunked.

  **Call shape [`evhttp_send_reply_start`](../../docs/core_catalog/bindings/net.lm2#L14632):**

  ```lm2
  net\event\libevent\evhttp_send_reply_start(input_req input_code input_reason)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3033)

  Source: [http.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L423) · [http.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0b514b3eebfc27a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/net.lm2#L14430)

  Sets the what HTTP methods are supported in requests accepted by this server, and passed to user callbacks.

  **Call shape [`evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/net.lm2#L14430):**

  ```lm2
  net\event\libevent\evhttp_set_allowed_methods(input_http input_methods)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4070)

  Source: [http.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L237) · [http.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e82a6e52f1b029bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_bevcb`](../../docs/core_catalog/bindings/net.lm2#L14445)

  Set a callback used to create new bufferevents for connections to a given evhttp object.

  **Call shape [`evhttp_set_bevcb`](../../docs/core_catalog/bindings/net.lm2#L14445):**

  ```lm2
  net\event\libevent\evhttp_set_bevcb(input_http input_cb input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4133)

  Source: [http.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L283) · [http.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a859ef4368d5f671).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_cb`](../../docs/core_catalog/bindings/net.lm2#L14378)

  Set a callback for a specified URI

  **Result:** 0 on success, -1 if the callback existed already, -2 on failure

  **Call shape [`evhttp_set_cb`](../../docs/core_catalog/bindings/net.lm2#L14378):**

  ```lm2
  net\event\libevent\evhttp_set_cb(input_http input_path input_cb input_cb_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4076)

  Source: [http.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L251) · [http.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_97eb7b36643214ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_default_content_type`](../../docs/core_catalog/bindings/net.lm2#L14328)

  Set the value to use for the Content-Type header when none was provided. If the content type string is NULL, the Content-Type header will not be automatically added.

  **Call shape [`evhttp_set_default_content_type`](../../docs/core_catalog/bindings/net.lm2#L14328):**

  ```lm2
  net\event\libevent\evhttp_set_default_content_type(input_http input_content_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4064)

  Source: [http.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L225) · [http.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d1f2062c011cdc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14500)

  Set connection flags for HTTP server.

  **Result:** 0 on success, otherwise non zero (for example if flag doesn't
  supported).

  **Call shape [`evhttp_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14500):**

  ```lm2
  net\event\libevent\evhttp_set_flags(input_http input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4031)

  Source: [http.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L380) · [http.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5bee38a79ea80d33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_gencb`](../../docs/core_catalog/bindings/net.lm2#L14459)

  Set a callback for all requests that are not caught by specific callbacks

  **Call shape [`evhttp_set_gencb`](../../docs/core_catalog/bindings/net.lm2#L14459):**

  ```lm2
  net\event\libevent\evhttp_set_gencb(input_http input_cb input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4125)

  Source: [http.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L268) · [http.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e09ff1a1d859d314).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L14407)

  XXX Document.

  **Call shape [`evhttp_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L14407):**

  ```lm2
  net\event\libevent\evhttp_set_max_body_size(input_http input_max_body_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4055)

  Source: [http.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L221) · [http.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e0a60e7e1a88893c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14511)

  Set the timeout for an HTTP request.

  **Call shape [`evhttp_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14511):**

  ```lm2
  net\event\libevent\evhttp_set_timeout(input_http input_timeout_in_secs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4009)

  Source: [http.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L359) · [http.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_65418e68c6f93782).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14523)

  Set the timeout for an HTTP request.

  **Call shape [`evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14523):**

  ```lm2
  net\event\libevent\evhttp_set_timeout_tv(input_http input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4022)

  Source: [http.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L368) · [http.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_41f9e215b852c997).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_start`](../../docs/core_catalog/bindings/net.lm2#L11236)

  Start an HTTP server on the specified address and port

  **Result:** a pointer to a newly initialized evhttp server structure
  or NULL on error

  **Call shape [`evhttp_start`](../../docs/core_catalog/bindings/net.lm2#L11236):**

  ```lm2
  net\event\libevent\evhttp_start(input_address input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3877)

  Source: [http.c:3872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3872) · [http_compat.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a77bb545a0e13832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### URLs and headers

URL parsing and encoding are separate from constructing and reading request headers.

| Arguments | Purpose and use |
| --- | --- |
| `headers`, `key`, `value`, `http`, `evcon`, `req`, `cb`, `max_headers_size`, `new_max_headers_size` | Headers holds key/value pairs; add reads a value, and find returns it. Http/evcon selects the object whose header-byte limit is set. Req selects a request; cb runs after header parsing. |
| `uri`, `source_uri`, `str`, `html`, `flags`, `fragment`, `host`, `path`, `port`, `query`, `scheme`, `userinfo` | Parse reads source_uri and creates a URI object; setters assign its corresponding components. Encode/decode reads uri/str text; htmlescape reads html. Flags controls URI handling. |
| `buf`, `limit`, `decode_plus`, `size_out`, `size`, `space_to_plus` | Join writes a URI into buf with limit-byte capacity. Decode_plus permits converting “+” to a space; size_out receives the result length. Encode reads size bytes and encodes a space as “+” when space_to_plus is set. |

- [`net\event\evhttp_add_header`](../../docs/core_catalog/bindings/net.lm2#L14841)

  Adds a header to a list of existing headers.

  **Result:** 0 on success, -1  otherwise.

  **Call shape [`evhttp_add_header`](../../docs/core_catalog/bindings/net.lm2#L14841):**

  ```lm2
  net\event\libevent\evhttp_add_header(input_headers input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2002)

  Source: [http.h:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L877) · [http.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a9bcb9001b826de8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_clear_headers`](../../docs/core_catalog/bindings/net.lm2#L16513)

  Removes all headers from the header list.

  **Call shape [`evhttp_clear_headers`](../../docs/core_catalog/bindings/net.lm2#L16513):**

  ```lm2
  net\event\libevent\evhttp_clear_headers(input_headers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1947)

  Source: [http.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L889) · [http.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L895)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8d397bf731d9387).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L14145)

  **Call shape [`evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L14145):**

  ```lm2
  net\event\libevent\evhttp_connection_set_max_headers_size(input_evcon input_new_max_headers_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-643)

  Source: [http.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L705)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ba1410d6e7124574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_decode_uri`](../../docs/core_catalog/bindings/net.lm2#L10061)

  Helper function to sort of decode a URI-encoded string. Unlike evhttp_uridecode, it decodes all plus characters that appear _after_ the first question mark character, but no plusses that occur before. This is not a good way to decode URIs in whole or in part.

  **Result:** a newly allocated unencoded URI or NULL on failure

  **Call shape [`evhttp_decode_uri`](../../docs/core_catalog/bindings/net.lm2#L10061):**

  ```lm2
  net\event\libevent\evhttp_decode_uri(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3371)

  Source: [http.c:3369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3369) · [http.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_aca1b0c41c18e394).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_encode_uri`](../../docs/core_catalog/bindings/net.lm2#L10048)

  Helper function to encode a string for inclusion in a URI. All characters are replaced by their hex-escaped (%22) equivalents, except for characters explicitly unreserved by RFC3986 -- that is, ASCII alphanumeric characters, hyphen, dot, underscore, and tilde.

  **Result:** a newly allocated URI-encoded string or NULL on failure

  **Call shape [`evhttp_encode_uri`](../../docs/core_catalog/bindings/net.lm2#L10048):**

  ```lm2
  net\event\libevent\evhttp_encode_uri(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3326)

  Source: [http.h:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L900) · [http.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L912)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7c8a493b0c15e0d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_find_header`](../../docs/core_catalog/bindings/net.lm2#L11744)

  Finds the value belonging to a header.

  **Result:** a pointer to the value for the header or NULL if the header
  could not be found.

  **Call shape [`evhttp_find_header`](../../docs/core_catalog/bindings/net.lm2#L11744):**

  ```lm2
  net\event\libevent\evhttp_find_header(input_headers input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1908)

  Source: [http.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L853) · [http.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L863)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e69be39f4123204a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_htmlescape`](../../docs/core_catalog/bindings/net.lm2#L10001)

  Escape HTML character entities in a string.

  **Result:** an escaped HTML string or NULL on error

  **Call shape [`evhttp_htmlescape`](../../docs/core_catalog/bindings/net.lm2#L10001):**

  ```lm2
  net\event\libevent\evhttp_htmlescape(input_html)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-270)

  Source: [http.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L262) · [http.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1009)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4ab9d71eac35d880).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_header`](../../docs/core_catalog/bindings/net.lm2#L14825)

  Removes a header from a list of existing headers.

  **Result:** 0 if the header was removed, -1  otherwise.

  **Call shape [`evhttp_remove_header`](../../docs/core_catalog/bindings/net.lm2#L14825):**

  ```lm2
  net\event\libevent\evhttp_remove_header(input_headers input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1967)

  Source: [http.c:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L1961) · [http.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L866)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_fb1a937be8260ae5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/net.lm2#L15546)

  Returns the request URI (parsed)

  **Call shape [`evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/net.lm2#L15546):**

  ```lm2
  net\event\libevent\evhttp_request_get_evhttp_uri(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4293)

  Source: [http.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L820) · [http.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L822)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c29a56ba008f85b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/net.lm2#L16460)

  Returns the input headers

  **Call shape [`evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/net.lm2#L16460):**

  ```lm2
  net\event\libevent\evhttp_request_get_input_headers(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4356)

  Source: [http.c:4355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4355) · [http.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L832)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_70426f64163af811).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/net.lm2#L16466)

  Returns the output headers

  **Call shape [`evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/net.lm2#L16466):**

  ```lm2
  net\event\libevent\evhttp_request_get_output_headers(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4362)

  Source: [http.c:4361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4361) · [http.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L835)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ea263fd03fca2bf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_uri`](../../docs/core_catalog/bindings/net.lm2#L15517)

  Returns the request URI

  **Call shape [`evhttp_request_get_uri`](../../docs/core_catalog/bindings/net.lm2#L15517):**

  ```lm2
  net\event\libevent\evhttp_request_get_uri(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4286)

  Source: [http.c:4281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4281) · [http.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L817)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_31fd7fe4a4d98f33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/net.lm2#L14603)

  Register callback for additional parsing of request headers.

  **Call shape [`evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/net.lm2#L14603):**

  ```lm2
  net\event\libevent\evhttp_request_set_header_cb(input_arg1 input_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4260)

  Source: [http.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L559) · [http.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dde82ef222567dd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L14418)

  XXX Document.

  **Call shape [`evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L14418):**

  ```lm2
  net\event\libevent\evhttp_set_max_headers_size(input_http input_max_headers_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4046)

  Source: [http.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L218) · [http.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0bd1651f57b30cb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_free`](../../docs/core_catalog/bindings/net.lm2#L16503)

  Free all memory allocated for a parsed uri. Only use this for URIs generated by evhttp_uri_parse.

  **Call shape [`evhttp_uri_free`](../../docs/core_catalog/bindings/net.lm2#L16503):**

  ```lm2
  net\event\libevent\evhttp_uri_free(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5093)

  Source: [http.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1162) · [http.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1170)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d5b4aa672cefdbaa).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/net.lm2#L15557)

  Return the fragment part of an evhttp_uri (excluding the leading "#"), or NULL if it has no fragment set

  **Call shape [`evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/net.lm2#L15557):**

  ```lm2
  net\event\libevent\evhttp_uri_get_fragment(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5206)

  Source: [http.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1070) · [http.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1073)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2945dc244802ed8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_host`](../../docs/core_catalog/bindings/net.lm2#L15565)

  Return the host part of an evhttp_uri, or NULL if it has no host set. The host may either be a regular hostname (conforming to the RFC 3986 "regname" production), or an IPv4 address, or the empty string, or a bracketed IPv6 address, or a bracketed 'IP-Future' address.

  **Call shape [`evhttp_uri_get_host`](../../docs/core_catalog/bindings/net.lm2#L15565):**

  ```lm2
  net\event\libevent\evhttp_uri_get_host(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5186)

  Source: [http.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1046) · [http.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1059)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6dbd4c370c500b40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_path`](../../docs/core_catalog/bindings/net.lm2#L15571)

  Return the path part of an evhttp_uri, or NULL if it has no path set

  **Call shape [`evhttp_uri_get_path`](../../docs/core_catalog/bindings/net.lm2#L15571):**

  ```lm2
  net\event\libevent\evhttp_uri_get_path(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5196)

  Source: [http.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1063) · [http.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1065)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8c22f772b9cd6324).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_port`](../../docs/core_catalog/bindings/net.lm2#L15600)

  Return the port part of an evhttp_uri, or -1 if there is no port set.

  **Call shape [`evhttp_uri_get_port`](../../docs/core_catalog/bindings/net.lm2#L15600):**

  ```lm2
  net\event\libevent\evhttp_uri_get_port(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5191)

  Source: [http.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1060) · [http.h:1062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1062)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_584bc9543b27f114).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_query`](../../docs/core_catalog/bindings/net.lm2#L15577)

  Return the query part of an evhttp_uri (excluding the leading "?"), or NULL if it has no query set

  **Call shape [`evhttp_uri_get_query`](../../docs/core_catalog/bindings/net.lm2#L15577):**

  ```lm2
  net\event\libevent\evhttp_uri_get_query(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5201)

  Source: [http.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1066) · [http.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1069)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b9de77590c65db88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/net.lm2#L15584)

  Return the scheme of an evhttp_uri, or NULL if there is no scheme has been set and the evhttp_uri contains a Relative-Ref.

  **Call shape [`evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/net.lm2#L15584):**

  ```lm2
  net\event\libevent\evhttp_uri_get_scheme(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5176)

  Source: [http.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1036) · [http.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1039)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_275ad9585942f592).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/net.lm2#L15590)

  Return the userinfo part of an evhttp_uri, or NULL if it has no userinfo set.

  **Call shape [`evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/net.lm2#L15590):**

  ```lm2
  net\event\libevent\evhttp_uri_get_userinfo(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5181)

  Source: [http.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1040) · [http.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1045)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b7d430b789b8bb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_join`](../../docs/core_catalog/bindings/net.lm2#L14799)

  Join together the uri parts from parsed data to form a URI-Reference.

  **Result:** an joined uri as string or NULL on error

  **Call shape [`evhttp_uri_join`](../../docs/core_catalog/bindings/net.lm2#L14799):**

  ```lm2
  net\event\libevent\evhttp_uri_join(input_uri input_buf input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5112)

  Source: [http.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1172) · [http.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1186)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_11e6c46eaa259ebc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_new`](../../docs/core_catalog/bindings/net.lm2#L15273)

  Return a new empty evhttp_uri with no fields set.

  **Call shape [`evhttp_uri_new`](../../docs/core_catalog/bindings/net.lm2#L15273):**

  ```lm2
  net\event\libevent\evhttp_uri_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [http.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4656)

  Source: [http.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1023) · [http.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1027)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c3055195b88196ac).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L10022)

  Alias for evhttp_uri_parse_with_flags(source_uri, 0)

  **Call shape [`evhttp_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L10022):**

  ```lm2
  net\event\libevent\evhttp_uri_parse(input_source_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4929)

  Source: [http.h:1158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1158) · [http.h:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1160)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9194d51498631c40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/net.lm2#L11375)

  Helper function to parse a URI-Reference as specified by RFC3986.

  **Result:** uri container to hold parsed data, or NULL if there is error

  **Call shape [`evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/net.lm2#L11375):**

  ```lm2
  net\event\libevent\evhttp_uri_parse_with_flags(input_source_uri input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4935)

  Source: [http.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1106) · [http.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1141)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3e8b8c34c2a5ef50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14811)

  Changes the flags set on a given URI. See EVHTTP_URI_* for a list of flags.

  **Call shape [`evhttp_uri_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14811):**

  ```lm2
  net\event\libevent\evhttp_uri_set_flags(input_uri input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4665)

  Source: [http.h:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1029) · [http.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1034)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_95e8edce9deafbc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/net.lm2#L14704)

  Set the fragment of an evhttp_uri, or clear the fragment if fragment==NULL. The fragment should not include a leading "#". Returns 0 on success, -1 if fragment is not well-formed.

  **Call shape [`evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/net.lm2#L14704):**

  ```lm2
  net\event\libevent\evhttp_uri_set_fragment(input_uri input_fragment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5286)

  Source: [http.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1100) · [http.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1104)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8592880e75d0027).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_host`](../../docs/core_catalog/bindings/net.lm2#L14717)

  Set the host of an evhttp_uri, or clear the host if host==NULL. Returns 0 on success, -1 if host is not well-formed.

  **Call shape [`evhttp_uri_set_host`](../../docs/core_catalog/bindings/net.lm2#L14717):**

  ```lm2
  net\event\libevent\evhttp_uri_set_host(input_uri input_host)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5242)

  Source: [http.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1083) · [http.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1086)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_32a14deeb59b959d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_path`](../../docs/core_catalog/bindings/net.lm2#L14730)

  Set the path of an evhttp_uri, or clear the path if path==NULL. Returns 0 on success, -1 if path is not well-formed.

  **Call shape [`evhttp_uri_set_path`](../../docs/core_catalog/bindings/net.lm2#L14730):**

  ```lm2
  net\event\libevent\evhttp_uri_set_path(input_uri input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5269)

  Source: [http.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1091) · [http.h:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1094)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_63284acaba0f8d5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_port`](../../docs/core_catalog/bindings/net.lm2#L14783)

  Set the port of an evhttp_uri, or clear the port if port==-1. Returns 0 on success, -1 if port is not well-formed.

  **Call shape [`evhttp_uri_set_port`](../../docs/core_catalog/bindings/net.lm2#L14783):**

  ```lm2
  net\event\libevent\evhttp_uri_set_port(input_uri input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5258)

  Source: [http.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1087) · [http.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1090)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0db2fd4182333b1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_query`](../../docs/core_catalog/bindings/net.lm2#L14743)

  Set the query of an evhttp_uri, or clear the query if query==NULL. The query should not include a leading "?". Returns 0 on success, -1 if query is not well-formed.

  **Call shape [`evhttp_uri_set_query`](../../docs/core_catalog/bindings/net.lm2#L14743):**

  ```lm2
  net\event\libevent\evhttp_uri_set_query(input_uri input_query)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5278)

  Source: [http.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1095) · [http.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_fe2099d9698240ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/net.lm2#L14756)

  Set the scheme of an evhttp_uri, or clear the scheme if scheme==NULL. Returns 0 on success, -1 if scheme is not well-formed.

  **Call shape [`evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/net.lm2#L14756):**

  ```lm2
  net\event\libevent\evhttp_uri_set_scheme(input_uri input_scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5225)

  Source: [http.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1075) · [http.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1078)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_913eed7aff7d782a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/net.lm2#L14769)

  Set the userinfo of an evhttp_uri, or clear the userinfo if userinfo==NULL. Returns 0 on success, -1 if userinfo is not well-formed.

  **Call shape [`evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/net.lm2#L14769):**

  ```lm2
  net\event\libevent\evhttp_uri_set_userinfo(input_uri input_userinfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:5234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5234)

  Source: [http.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1079) · [http.h:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1082)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_55ef37ee5d4da2b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uridecode`](../../docs/core_catalog/bindings/net.lm2#L11293)

  Helper function to decode a URI-escaped string or HTTP parameter.

  **Result:** a newly allocated unencoded URI or NULL on failure

  **Call shape [`evhttp_uridecode`](../../docs/core_catalog/bindings/net.lm2#L11293):**

  ```lm2
  net\event\libevent\evhttp_uridecode(input_uri input_decode_plus input_size_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3388)

  Source: [http.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L948) · [http.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L964)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d3fad805c50bd30e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uriencode`](../../docs/core_catalog/bindings/net.lm2#L11222)

  As evhttp_encode_uri, but if 'size' is nonnegative, treat the string as being 'size' bytes long. This allows you to encode strings that may contain 0-valued bytes.

  **Result:** a newly allocate URI-encoded string, or NULL on failure.

  **Call shape [`evhttp_uriencode`](../../docs/core_catalog/bindings/net.lm2#L11222):**

  ```lm2
  net\event\libevent\evhttp_uriencode(input_str input_size input_space_to_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3276)

  Source: [http.c:3271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3271) · [http.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L914)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_552fcee1a0970684).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Connection and request objects

A request retains HTTP message parameters and is associated with a connection; a callback handles its outcome.

| Arguments | Purpose and use |
| --- | --- |
| `evcon`, `base`, `dnsbase`, `bev`, `address`, `port`, `family`, `flags` | Evcon is the connection; base/dnsbase is its loop/resolver, and bev its transport. Create reads remote address/port; set_local_* assigns local values, and get_peer returns remote values. Family/flags selects connection behavior. |
| `req`, `type`, `uri`, `cb`, `arg`, `cbarg`, `cb_arg` | Req is the request; type/uri supplies its HTTP method and path. Cb with arg/cbarg/cb_arg handles request completion, a chunk, an error, or connection closure, according to the setter. |
| `tv`, `timeout_in_secs`, `retry_max`, `new_max_body_size` | Timeout uses timeval or integer seconds. Initial_retry_tv sets the initial retry delay; retry_max limits retries. New_max_body_size limits body bytes. |

- [`net\event\evhttp_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L16475)

  Cancels a pending HTTP request.

  **Call shape [`evhttp_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L16475):**

  ```lm2
  net\event\libevent\evhttp_cancel_request(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2870)

  Source: [http.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L796) · [http.h:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L810)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dd8499459c0f7981).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L13879)

  Create and return a connection object that can be used to for making HTTP requests. The connection object tries to resolve address and establish the connection when it is given an http request object.

  **Result:** an evhttp_connection object that can be used for making requests or
  NULL on error

  **Call shape [`evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L13879):**

  ```lm2
  net\event\libevent\evhttp_connection_base_bufferevent_new(input_base input_dnsbase input_bev input_address input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2545)

  Source: [http.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L507) · [http.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_93388c2d02ca7f83).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_base_new`](../../docs/core_catalog/bindings/net.lm2#L13855)

  Create and return a connection object that can be used to for making HTTP requests. The connection object tries to resolve address and establish the connection when it is given an http request object.

  **Result:** an evhttp_connection object that can be used for making requests or
  NULL on error

  **Call shape [`evhttp_connection_base_new`](../../docs/core_catalog/bindings/net.lm2#L13855):**

  ```lm2
  net\event\libevent\evhttp_connection_base_new(input_base input_dnsbase input_address input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2621)

  Source: [http.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L631) · [http.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L645)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b1371f0f91385957).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_free`](../../docs/core_catalog/bindings/net.lm2#L16385)

  Frees an http connection

  **Call shape [`evhttp_connection_free`](../../docs/core_catalog/bindings/net.lm2#L16385):**

  ```lm2
  net\event\libevent\evhttp_connection_free(input_evcon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1230)

  Source: [http.c:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L1225) · [http.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dfc597a067da642c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/net.lm2#L16391)

  Disowns a given connection object

  **Call shape [`evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/net.lm2#L16391):**

  ```lm2
  net\event\libevent\evhttp_connection_free_on_completion(input_evcon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1288)

  Source: [http.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L716) · [http.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L722)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6e39fed00f6fbf29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_addr`](../../docs/core_catalog/bindings/net.lm2#L16356)

  Get the remote address associated with this connection. extracted from getpeername() OR from nameserver.

  **Result:** NULL if getpeername() return non success,
  or connection is not connected,
  otherwise it return pointer to struct sockaddr_storage

  **Call shape [`evhttp_connection_get_addr`](../../docs/core_catalog/bindings/net.lm2#L16356):**

  ```lm2
  net\event\libevent\evhttp_connection_get_addr(input_evcon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2724)

  Source: [http.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L768) · [http.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L776)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bea85a12ccce48b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_base`](../../docs/core_catalog/bindings/net.lm2#L16401)

  Returns the underlying event_base for this connection

  **Call shape [`evhttp_connection_get_base`](../../docs/core_catalog/bindings/net.lm2#L16401):**

  ```lm2
  net\event\libevent\evhttp_connection_get_base(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4247)

  Source: [http.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L698) · [http.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b82018826c2951d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/net.lm2#L16366)

  Return the bufferevent that an evhttp_connection is using.

  **Call shape [`evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/net.lm2#L16366):**

  ```lm2
  net\event\libevent\evhttp_connection_get_bufferevent(input_evcon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2609)

  Source: [http.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L527) · [http.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7ee680783acce6ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_peer`](../../docs/core_catalog/bindings/net.lm2#L14253)

  Get the remote address and port associated with this connection.

  **Call shape [`evhttp_connection_get_peer`](../../docs/core_catalog/bindings/net.lm2#L14253):**

  ```lm2
  net\event\libevent\evhttp_connection_get_peer(input_evcon input_address input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2716)

  Source: [http.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L763) · [http.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L765)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8aad19b3b26eaf43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_server`](../../docs/core_catalog/bindings/net.lm2#L16376)

  Return the HTTP server associated with this connection, or NULL.

  **Call shape [`evhttp_connection_get_server`](../../docs/core_catalog/bindings/net.lm2#L16376):**

  ```lm2
  net\event\libevent\evhttp_connection_get_server(input_evcon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2615)

  Source: [http.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L533) · [http.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_002082a19f16e198).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_new`](../../docs/core_catalog/bindings/net.lm2#L11249)

  A connection object that can be used to for making HTTP requests. The connection object tries to establish the connection when it is given an http request object.

  **Call shape [`evhttp_connection_new`](../../docs/core_catalog/bindings/net.lm2#L11249):**

  ```lm2
  net\event\libevent\evhttp_connection_new(input_address input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2539)

  Source: [http.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2528) · [http_compat.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a226a6613f60cb53).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_base`](../../docs/core_catalog/bindings/net.lm2#L14266)

  Associates an event base with the connection - can only be called on a freshly created connection object that has not been used yet.

  **Call shape [`evhttp_connection_set_base`](../../docs/core_catalog/bindings/net.lm2#L14266):**

  ```lm2
  net\event\libevent\evhttp_connection_set_base(input_evcon input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2650)

  Source: [http_compat.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L76) · [http_compat.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_454bed15c66250e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/net.lm2#L14171)

  Set a callback for connection close.

  **Call shape [`evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/net.lm2#L14171):**

  ```lm2
  net\event\libevent\evhttp_connection_set_closecb(input_evcon input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2708)

  Source: [http.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L758) · [http.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L760)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_efeeccb38c2a0cf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_family`](../../docs/core_catalog/bindings/net.lm2#L14183)

  Set family hint for DNS requests.

  **Call shape [`evhttp_connection_set_family`](../../docs/core_catalog/bindings/net.lm2#L14183):**

  ```lm2
  net\event\libevent\evhttp_connection_set_family(input_evcon input_family)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2627)

  Source: [http.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L649) · [http.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_895c80bc392058f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14196)

  Set connection flags.

  **Result:** 0 on success, otherwise non zero (for example if flag doesn't
  supported).

  **Call shape [`evhttp_connection_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14196):**

  ```lm2
  net\event\libevent\evhttp_connection_set_flags(input_evcon input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2633)

  Source: [http.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L666) · [http.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L674)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b82ff23275d63f4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/net.lm2#L14232)

  Sets the delay before retrying requests on this connection. This is only used if evhttp_connection_set_retries is used to make the number of retries at least one. Each retry after the first is twice as long as the one before it.

  **Call shape [`evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/net.lm2#L14232):**

  ```lm2
  net\event\libevent\evhttp_connection_set_initial_retry_tv(input_evcon input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2689)

  Source: [http.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L745) · [http.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L750)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_357fefcb26579f06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/net.lm2#L14124)

  sets the ip address from which http connections are made

  **Call shape [`evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/net.lm2#L14124):**

  ```lm2
  net\event\libevent\evhttp_connection_set_local_address(input_evcon input_address)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1293)

  Source: [http.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L724) · [http.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L726)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_35271eff872f1dc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/net.lm2#L14157)

  sets the local port from which http connections are made

  **Call shape [`evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/net.lm2#L14157):**

  ```lm2
  net\event\libevent\evhttp_connection_set_local_port(input_evcon input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1304)

  Source: [http.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L729) · [http.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0399a7df95b2ea8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L14135)

  **Call shape [`evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L14135):**

  ```lm2
  net\event\libevent\evhttp_connection_set_max_body_size(input_evcon input_new_max_body_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-652)

  Source: [http.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L709)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1d8a18a8801fe72a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_retries`](../../docs/core_catalog/bindings/net.lm2#L14207)

  Sets the retry limit for this connection - -1 repeats indefinitely

  **Call shape [`evhttp_connection_set_retries`](../../docs/core_catalog/bindings/net.lm2#L14207):**

  ```lm2
  net\event\libevent\evhttp_connection_set_retries(input_evcon input_retry_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2701)

  Source: [http.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L753) · [http.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L755)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0800f58d49cee447).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14218)

  Sets the timeout in seconds for events related to this connection

  **Call shape [`evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14218):**

  ```lm2
  net\event\libevent\evhttp_connection_set_timeout(input_evcon input_timeout_in_secs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2660)

  Source: [http.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L734) · [http.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L736)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f92bcee24dbc9359).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14239)

  Sets the timeout for events related to this connection. Takes a struct timeval.

  **Call shape [`evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14239):**

  ```lm2
  net\event\libevent\evhttp_connection_set_timeout_tv(input_evcon input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2674)

  Source: [http.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L739) · [http.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L742)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dcb9ed19dc55d4f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_make_request`](../../docs/core_catalog/bindings/net.lm2#L14284)

  Make an HTTP request over the specified connection.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_make_request`](../../docs/core_catalog/bindings/net.lm2#L14284):**

  ```lm2
  net\event\libevent\evhttp_make_request(input_evcon input_req input_type input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2814)

  Source: [http.c:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2807) · [http.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6955299b877232a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_free`](../../docs/core_catalog/bindings/net.lm2#L16481)

  Frees the request object and removes associated events.

  **Call shape [`evhttp_request_free`](../../docs/core_catalog/bindings/net.lm2#L16481):**

  ```lm2
  net\event\libevent\evhttp_request_free(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4195)

  Source: [http.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L627) · [http.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_01da5910a3d4e38f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_command`](../../docs/core_catalog/bindings/net.lm2#L15527)

  Returns the request command

  **Call shape [`evhttp_request_get_command`](../../docs/core_catalog/bindings/net.lm2#L15527):**

  ```lm2
  net\event\libevent\evhttp_request_get_command(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4339)

  Source: [http.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L823) · [http.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L825)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_43b8199b89b4be7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_connection`](../../docs/core_catalog/bindings/net.lm2#L16450)

  Returns the connection object associated with the request or NULL

  **Call shape [`evhttp_request_get_connection`](../../docs/core_catalog/bindings/net.lm2#L16450):**

  ```lm2
  net\event\libevent\evhttp_request_get_connection(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4241)

  Source: [http.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L689) · [http.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L696)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_01e221f9c5152015).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_host`](../../docs/core_catalog/bindings/net.lm2#L16414)

  Returns the host associated with the request. If a client sends an absolute URI, the host part of that is preferred. Otherwise, the input headers are searched for a Host: header. NULL is returned if no absolute URI or Host: header is provided.

  **Call shape [`evhttp_request_get_host`](../../docs/core_catalog/bindings/net.lm2#L16414):**

  ```lm2
  net\event\libevent\evhttp_request_get_host(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4301)

  Source: [http.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L844) · [http.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L849)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cfb17dc50d213332).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/net.lm2#L16434)

  Returns the input buffer

  **Call shape [`evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/net.lm2#L16434):**

  ```lm2
  net\event\libevent\evhttp_request_get_input_buffer(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4368)

  Source: [http.c:4367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4367) · [http.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L838)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4016acbccf745e1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/net.lm2#L16440)

  Returns the output buffer

  **Call shape [`evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/net.lm2#L16440):**

  ```lm2
  net\event\libevent\evhttp_request_get_output_buffer(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4374)

  Source: [http.c:4373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4373) · [http.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L841)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4e94d138804d657e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_response_code`](../../docs/core_catalog/bindings/net.lm2#L15536)

  **Call shape [`evhttp_request_get_response_code`](../../docs/core_catalog/bindings/net.lm2#L15536):**

  ```lm2
  net\event\libevent\evhttp_request_get_response_code(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4344)

  Source: [http.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L828)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f5b1db26f13cd9cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/net.lm2#L15511)

  **Call shape [`evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/net.lm2#L15511):**

  ```lm2
  net\event\libevent\evhttp_request_get_response_code_line(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4350)

  Source: [http.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L830)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_152274f7869665cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_is_owned`](../../docs/core_catalog/bindings/net.lm2#L16424)

  Returns 1 if the request is owned by the user

  **Call shape [`evhttp_request_is_owned`](../../docs/core_catalog/bindings/net.lm2#L16424):**

  ```lm2
  net\event\libevent\evhttp_request_is_owned(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4235)

  Source: [http.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L685) · [http.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L687)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eb45204751b91773).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_new`](../../docs/core_catalog/bindings/net.lm2#L11403)

  Creates a new request object that needs to be filled in with the request parameters. The callback is executed when the request completed or an error occurred.

  **Call shape [`evhttp_request_new`](../../docs/core_catalog/bindings/net.lm2#L11403):**

  ```lm2
  net\event\libevent\evhttp_request_new(input_cb input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4145)

  Source: [http.c:4140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4140) · [http.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eeac49bf6df4d820).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_own`](../../docs/core_catalog/bindings/net.lm2#L16487)

  Takes ownership of the request object

  **Call shape [`evhttp_request_own`](../../docs/core_catalog/bindings/net.lm2#L16487):**

  ```lm2
  net\event\libevent\evhttp_request_own(input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4229)

  Source: [http.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L677) · [http.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2c53daff04bab4c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/net.lm2#L14578)

  Enable delivery of chunks to requestor.

  **Call shape [`evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/net.lm2#L14578):**

  ```lm2
  net\event\libevent\evhttp_request_set_chunked_cb(input_arg1 input_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4253)

  Source: [http.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L548) · [http.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0664615b530cd24e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L14590)

  Set a callback for errors

  **Call shape [`evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L14590):**

  ```lm2
  net\event\libevent\evhttp_request_set_error_cb(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4267)

  Source: [http.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L600) · [http.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ec08f0282f0c5a54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/net.lm2#L14618)

  Set a callback to be called on request completion of evhttp_send_* function.

  **Call shape [`evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/net.lm2#L14618):**

  ```lm2
  net\event\libevent\evhttp_request_set_on_complete_cb(input_req input_cb input_cb_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [http.c:4274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4274)

  Source: [http.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L611) · [http.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L624)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_01f61cd6724b1a3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
