# HTTP servers and requests

HTTP servers and requests — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

An HTTP server connects a listening address with path handlers. A client creates a connection and a request; headers and body are populated separately. URI operations split a request address into its components.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Example](../../docs/core_catalog/bindings/help/network_extra_libevent.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9948) | Portable event dispatch and buffered I/O. |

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

- [`net\event\evhttp_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14305)

  Makes an HTTP server accept connections on the specified socket.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evhttp_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14305):**

  ```lm2
  net\event\libevent\evhttp_accept_socket(input_http input_fd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This may be useful to create a socket and then fork multiple instances
  of an http server, or when a socket has been communicated via file
  descriptor passing in situations where an http servers does not have
  permissions to bind to a low-numbered port.

  Can be called multiple times to have the http server listen to
  multiple different sockets.

  see: evhttp_bind_socket()

  </details>

  **C implementation:** [http.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3750)

  Source: [http.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-117) · [LMX adapter: net.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14296) · [http.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-134) · [LMX adapter: net.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14296)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5c55989ab83d6f48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14318)

  Like evhttp_accept_socket(), but returns a handle for referencing the socket.

  **Result:** Handle for the socket on success, NULL on failure.

  **Call shape [`evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14318):**

  ```lm2
  net\event\libevent\evhttp_accept_socket_with_handle(input_http input_fd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned pointer is not valid after `http` is freed.

  see: evhttp_accept_socket(), evhttp_del_accept_socket()

  </details>

  **C implementation:** [http.c:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3771)

  Source: [http.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-136) · [LMX adapter: net.lm2:14309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14309) · [http.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-147) · [LMX adapter: net.lm2:14309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14309)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5bb74b73b35094a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_add_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14141)

  Add a server alias to an http object. The http object can be a virtual host or the main server.

  **Call shape [`evhttp_add_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14141):**

  ```lm2
  net\event\libevent\evhttp_add_server_alias(input_http input_alias)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_add_remove_alias()

  </details>

  **C implementation:** [http.c:3972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3972)

  Source: [http.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-338) · [LMX adapter: net.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14133) · [http.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-347) · [LMX adapter: net.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14133)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2bd6e4f6532a56b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_add_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L14227)

  Adds a virtual host to the http server.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_add_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L14227):**

  ```lm2
  net\event\libevent\evhttp_add_virtual_host(input_http input_pattern input_vhost)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A virtual host is a newly initialized evhttp object that has request
  callbacks set on it via evhttp_set_cb() or evhttp_set_gencb().  It
  most not have any listing sockets associated with it.

  If the virtual host has not been removed by the time that evhttp_free()
  is called on the main http server, it will be automatically freed, too.

  It is possible to have hierarchical vhosts.  For example: A vhost
  with the pattern *.example.com may have other vhosts with patterns
  foo.example.com and bar.example.com associated with it.

  see: evhttp_remove_virtual_host()

  </details>

  **C implementation:** [http.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3940)

  Source: [http.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-301) · [LMX adapter: net.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14215) · [http.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-324) · [LMX adapter: net.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14215)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bde3e99fb7c38eaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_listener`](../../docs/core_catalog/bindings/net.lm2#L14384)

  The most low-level evhttp_bind/accept method: takes an evconnlistener, and returns an evhttp_bound_socket. The listener will be freed when the bound socket is freed.

  **Call shape [`evhttp_bind_listener`](../../docs/core_catalog/bindings/net.lm2#L14384):**

  ```lm2
  net\event\libevent\evhttp_bind_listener(input_http input_listener)
  ```

  **C implementation:** [http.c:3794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3794)

  Source: [http.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-149) · [LMX adapter: net.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14375) · [http.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-155) · [LMX adapter: net.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14375)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eabf091a57387b23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_socket`](../../docs/core_catalog/bindings/net.lm2#L14176)

  Binds an HTTP server on the specified address and port.

  **Result:** 0 on success, -1 on failure.

  **Call shape [`evhttp_bind_socket`](../../docs/core_catalog/bindings/net.lm2#L14176):**

  ```lm2
  net\event\libevent\evhttp_bind_socket(input_http input_address input_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Can be called multiple times to bind the same http server
  to multiple different ports.

  see: evhttp_accept_socket()

  </details>

  **C implementation:** [http.c:3711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3711)

  Source: [http.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-88) · [LMX adapter: net.lm2:14165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14165) · [http.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-101) · [LMX adapter: net.lm2:14165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14165)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ca643d15856b170c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14191)

  Like evhttp_bind_socket(), but returns a handle for referencing the socket.

  **Result:** Handle for the socket on success, NULL on failure.

  **Call shape [`evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14191):**

  ```lm2
  net\event\libevent\evhttp_bind_socket_with_handle(input_http input_address input_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned pointer is not valid after `http` is freed.

  see: evhttp_bind_socket(), evhttp_del_accept_socket()

  </details>

  **C implementation:** [http.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3721)

  Source: [http.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-103) · [LMX adapter: net.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14180) · [http.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-115) · [LMX adapter: net.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14180)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a2a01e26d3708aa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/net.lm2#L16192)

  Get the raw file descriptor referenced by an evhttp_bound_socket.

  **Result:** the file descriptor used by the bound socket

  **Call shape [`evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/net.lm2#L16192):**

  ```lm2
  net\event\libevent\evhttp_bound_socket_get_fd(input_bound_socket)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

  </details>

  **C implementation:** [http.c:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3810)

  Source: [http.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-197) · [LMX adapter: net.lm2:16185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16185) · [http.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-205) · [LMX adapter: net.lm2:16185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16185)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d025311c594369c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/net.lm2#L16202)

  Return the listener used to implement a bound socket.

  **Call shape [`evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/net.lm2#L16202):**

  ```lm2
  net\event\libevent\evhttp_bound_socket_get_listener(input_bound)
  ```

  **C implementation:** [http.c:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3816)

  Source: [http.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-157) · [LMX adapter: net.lm2:16196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16196) · [http.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-161) · [LMX adapter: net.lm2:16196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16196)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c2a93e7f95d112a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_del_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14396)

  Makes an HTTP server stop accepting connections on the specified socket

  **Call shape [`evhttp_del_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14396):**

  ```lm2
  net\event\libevent\evhttp_del_accept_socket(input_http input_bound_socket)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This may be useful when a socket has been sent via file descriptor passing
  and is no longer needed by the current process.

  If you created this bound socket with evhttp_bind_socket_with_handle or
  evhttp_accept_socket_with_handle, this function closes the fd you provided.
  If you created this bound socket with evhttp_bind_listener, this function
  frees the listener you provided.

  bound_socket is an invalid pointer after this call returns.

  see: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

  </details>

  **C implementation:** [http.c:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3822)

  Source: [http.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-177) · [LMX adapter: net.lm2:14389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14389) · [http.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-195) · [LMX adapter: net.lm2:14389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14389)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_30afa1f6ae05543a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_del_cb`](../../docs/core_catalog/bindings/net.lm2#L14129)

  Removes the callback for a specified URI

  **Call shape [`evhttp_del_cb`](../../docs/core_catalog/bindings/net.lm2#L14129):**

  ```lm2
  net\event\libevent\evhttp_del_cb(input_arg1 input_arg2)
  ```

  **C implementation:** [http.c:4106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4106)

  Source: [http.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-264) · [LMX adapter: net.lm2:14121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14121) · [http.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-266) · [LMX adapter: net.lm2:14121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14121)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1f3cd0042ad3460d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/net.lm2#L14370)

  Applies the function specified in the first argument to all evhttp_bound_sockets associated with "http". The user must not attempt to free or remove any connections, sockets or listeners in the callback "function".

  **Call shape [`evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/net.lm2#L14370):**

  ```lm2
  net\event\libevent\evhttp_foreach_bound_socket(input_http input_function input_argument)
  ```

  **C implementation:** [http.c:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3760)

  Source: [http.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-164) · [LMX adapter: net.lm2:14360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14360) · [http.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-175) · [LMX adapter: net.lm2:14360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14360)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c26ff7340a8e52d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_free`](../../docs/core_catalog/bindings/net.lm2#L16156)

  Free the previously created HTTP server.

  **Call shape [`evhttp_free`](../../docs/core_catalog/bindings/net.lm2#L16156):**

  ```lm2
  net\event\libevent\evhttp_free(input_http)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Works only if no requests are currently being served.

  see: evhttp_start()

  </details>

  **C implementation:** [http.c:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3893)

  Source: [http.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-207) · [LMX adapter: net.lm2:16151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16151) · [http.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-216) · [LMX adapter: net.lm2:16151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16151)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a1c4b0d22b097ff1).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_new`](../../docs/core_catalog/bindings/net.lm2#L16113)

  Create a new HTTP server.

  **Result:** a pointer to a newly initialized evhttp server structure or NULL
  on error

  **Call shape [`evhttp_new`](../../docs/core_catalog/bindings/net.lm2#L16113):**

  ```lm2
  net\event\libevent\evhttp_new(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_free()

  </details>

  **C implementation:** [http.c:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3860)

  Source: [http.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-77) · [LMX adapter: net.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16106) · [http.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-86) · [LMX adapter: net.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_572f1648d8ca40a0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_parse_query`](../../docs/core_catalog/bindings/net.lm2#L11140)

  Helper function to parse out arguments in a query.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_parse_query`](../../docs/core_catalog/bindings/net.lm2#L11140):**

  ```lm2
  net\event\libevent\evhttp_parse_query(input_uri input_headers)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parsing a URI like

  http://foo.com/?q=test&s=some+thing

  will result in two entries in the key value queue.

  The first entry is: key="q", value="test"
  The second entry is: key="s", value="some thing"

  deprecated: This function is deprecated as of Libevent 2.0.9.  Use
  evhttp_uri_parse and evhttp_parse_query_str instead.

  </details>

  **C implementation:** [http.c:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3486)

  Source: [http.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-967) · [LMX adapter: net.lm2:11131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11131) · [http.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-987) · [LMX adapter: net.lm2:11131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11131)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2f15a2a0fee8a0fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_parse_query_str`](../../docs/core_catalog/bindings/net.lm2#L11148)

  Helper function to parse out arguments from the query portion of an HTTP URI.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_parse_query_str`](../../docs/core_catalog/bindings/net.lm2#L11148):**

  ```lm2
  net\event\libevent\evhttp_parse_query_str(input_uri input_headers)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parsing a query string like

  q=test&s=some+thing

  will result in two entries in the key value queue.

  The first entry is: key="q", value="test"
  The second entry is: key="s", value="some thing"

  </details>

  **C implementation:** [http.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3491)

  Source: [http.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-989) · [LMX adapter: net.lm2:11131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11131) · [http.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1007) · [LMX adapter: net.lm2:11131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11131)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f00fc103fd28b9a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14148)

  Remove a server alias from an http object.

  **Call shape [`evhttp_remove_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14148):**

  ```lm2
  net\event\libevent\evhttp_remove_server_alias(input_http input_alias)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_add_server_alias()

  </details>

  **C implementation:** [http.c:3992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3992)

  Source: [http.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-349) · [LMX adapter: net.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14133) · [http.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-357) · [LMX adapter: net.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14133)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f873a67c69bb23c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L16169)

  Removes a virtual host from the http server.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L16169):**

  ```lm2
  net\event\libevent\evhttp_remove_virtual_host(input_http input_vhost)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_add_virtual_host()

  </details>

  **C implementation:** [http.c:3958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3958)

  Source: [http.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-327) · [LMX adapter: net.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16160) · [http.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-336) · [LMX adapter: net.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16160)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d307ed394366d75a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_error`](../../docs/core_catalog/bindings/net.lm2#L14478)

  Send an HTML error message to the client.

  **Call shape [`evhttp_send_error`](../../docs/core_catalog/bindings/net.lm2#L14478):**

  ```lm2
  net\event\libevent\evhttp_send_error(input_req input_error input_reason)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns an error page.

  </details>

  **C implementation:** [http.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2967)

  Source: [http.c:2962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2962) · [http.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-392) · [LMX adapter: net.lm2:14468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14468)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f7ca4e19496bb2a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply`](../../docs/core_catalog/bindings/net.lm2#L14494)

  Send an HTML reply to the client.

  **Call shape [`evhttp_send_reply`](../../docs/core_catalog/bindings/net.lm2#L14494):**

  ```lm2
  net\event\libevent\evhttp_send_reply(input_req input_code input_reason input_databuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The body of the reply consists of the data in databuf.  After calling
  evhttp_send_reply() databuf will be empty, but the buffer is still
  owned by the caller and needs to be deallocated by the caller if
  necessary.

  </details>

  **C implementation:** [http.c:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3024)

  Source: [http.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-404) · [LMX adapter: net.lm2:14483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14483) · [http.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-418) · [LMX adapter: net.lm2:14483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14483)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ce9357ef813eeca1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/net.lm2#L14506)

  Send another data chunk as part of an ongoing chunked reply.

  **Call shape [`evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/net.lm2#L14506):**

  ```lm2
  net\event\libevent\evhttp_send_reply_chunk(input_req input_databuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The reply chunk consists of the data in databuf.  After calling
  evhttp_send_reply_chunk() databuf will be empty, but the buffer is
  still owned by the caller and needs to be deallocated by the caller
  if necessary.

  </details>

  **C implementation:** [http.c:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3087)

  Source: [http.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-441) · [LMX adapter: net.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14499) · [http.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-453) · [LMX adapter: net.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14499)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b835b94b91ad8ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/net.lm2#L14522)

  Send another data chunk as part of an ongoing chunked reply.

  **Call shape [`evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/net.lm2#L14522):**

  ```lm2
  net\event\libevent\evhttp_send_reply_chunk_with_cb(input_arg1 input_arg2 input_cb input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The reply chunk consists of the data in databuf.  After calling
  evhttp_send_reply_chunk() databuf will be empty, but the buffer is
  still owned by the caller and needs to be deallocated by the caller
  if necessary.

  </details>

  **C implementation:** [http.c:3060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3060)

  Source: [http.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-456) · [LMX adapter: net.lm2:14511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14511) · [http.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-470) · [LMX adapter: net.lm2:14511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14511)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d9e629ddcc3bd2c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_end`](../../docs/core_catalog/bindings/net.lm2#L16352)

  Complete a chunked reply, freeing the request as appropriate.

  **Call shape [`evhttp_send_reply_end`](../../docs/core_catalog/bindings/net.lm2#L16352):**

  ```lm2
  net\event\libevent\evhttp_send_reply_end(input_req)
  ```

  **C implementation:** [http.c:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3092)

  Source: [http.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-473) · [LMX adapter: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16329) · [http.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-479) · [LMX adapter: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16329)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cc453a7502d3306f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_start`](../../docs/core_catalog/bindings/net.lm2#L14464)

  Initiate a reply that uses Transfer-Encoding chunked.

  **Call shape [`evhttp_send_reply_start`](../../docs/core_catalog/bindings/net.lm2#L14464):**

  ```lm2
  net\event\libevent\evhttp_send_reply_start(input_req input_code input_reason)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allows the caller to stream the reply back to the client and is
  useful when either not all of the reply data is immediately available
  or when sending very large replies.

  The caller needs to supply data chunks with evhttp_send_reply_chunk()
  and complete the reply by calling evhttp_send_reply_end().

  </details>

  **C implementation:** [http.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3033)

  Source: [http.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-423) · [LMX adapter: net.lm2:14455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14455) · [http.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-438) · [LMX adapter: net.lm2:14455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14455)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0b514b3eebfc27a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/net.lm2#L14262)

  Sets the what HTTP methods are supported in requests accepted by this server, and passed to user callbacks.

  **Call shape [`evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/net.lm2#L14262):**

  ```lm2
  net\event\libevent\evhttp_set_allowed_methods(input_http input_methods)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If not supported they will generate a "405 Method not allowed" response.

  By default this includes the following methods: GET, POST, HEAD, PUT, DELETE

  </details>

  **C implementation:** [http.c:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4070)

  Source: [http.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-237) · [LMX adapter: net.lm2:14255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14255) · [http.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-249) · [LMX adapter: net.lm2:14255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14255)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e82a6e52f1b029bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_bevcb`](../../docs/core_catalog/bindings/net.lm2#L14277)

  Set a callback used to create new bufferevents for connections to a given evhttp object.

  **Call shape [`evhttp_set_bevcb`](../../docs/core_catalog/bindings/net.lm2#L14277):**

  ```lm2
  net\event\libevent\evhttp_set_bevcb(input_http input_cb input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use this to override the default bufferevent type -- for example,
  to make this evhttp object use SSL bufferevents rather than unencrypted
  ones.

  New bufferevents must be allocated with no fd set on them.

  </details>

  **C implementation:** [http.c:4133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4133)

  Source: [http.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-283) · [LMX adapter: net.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14267) · [http.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-298) · [LMX adapter: net.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14267)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a859ef4368d5f671).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_cb`](../../docs/core_catalog/bindings/net.lm2#L14210)

  Set a callback for a specified URI

  **Result:** 0 on success, -1 if the callback existed already, -2 on failure

  **Call shape [`evhttp_set_cb`](../../docs/core_catalog/bindings/net.lm2#L14210):**

  ```lm2
  net\event\libevent\evhttp_set_cb(input_http input_path input_cb input_cb_arg)
  ```

  **C implementation:** [http.c:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4076)

  Source: [http.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-251) · [LMX adapter: net.lm2:14196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14196) · [http.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-261) · [LMX adapter: net.lm2:14196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14196)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_97eb7b36643214ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_default_content_type`](../../docs/core_catalog/bindings/net.lm2#L14160)

  Set the value to use for the Content-Type header when none was provided. If the content type string is NULL, the Content-Type header will not be automatically added.

  **Call shape [`evhttp_set_default_content_type`](../../docs/core_catalog/bindings/net.lm2#L14160):**

  ```lm2
  net\event\libevent\evhttp_set_default_content_type(input_http input_content_type)
  ```

  **C implementation:** [http.c:4064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4064)

  Source: [http.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-225) · [LMX adapter: net.lm2:14152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14152) · [http.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-234) · [LMX adapter: net.lm2:14152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14152)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d1f2062c011cdc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14332)

  Set connection flags for HTTP server.

  **Result:** 0 on success, otherwise non zero (for example if flag doesn't
  supported).

  **Call shape [`evhttp_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14332):**

  ```lm2
  net\event\libevent\evhttp_set_flags(input_http input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: EVHTTP_SERVER_*

  </details>

  **C implementation:** [http.c:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4031)

  Source: [http.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-380) · [LMX adapter: net.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14323) · [http.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-388) · [LMX adapter: net.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14323)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5bee38a79ea80d33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_gencb`](../../docs/core_catalog/bindings/net.lm2#L14291)

  Set a callback for all requests that are not caught by specific callbacks

  **Call shape [`evhttp_set_gencb`](../../docs/core_catalog/bindings/net.lm2#L14291):**

  ```lm2
  net\event\libevent\evhttp_set_gencb(input_http input_cb input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Invokes the specified callback for all requests that do not match any of
  the previously specified request paths.  This is catchall for requests not
  specifically configured with evhttp_set_cb().

  </details>

  **C implementation:** [http.c:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4125)

  Source: [http.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-268) · [LMX adapter: net.lm2:14282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14282) · [http.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-280) · [LMX adapter: net.lm2:14282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14282)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e09ff1a1d859d314).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L14239)

  XXX Document.

  **Call shape [`evhttp_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L14239):**

  ```lm2
  net\event\libevent\evhttp_set_max_body_size(input_http input_max_body_size)
  ```

  <a id="worked-capi_e0a60e7e1a88893c"></a>
  **LMX example · `evhttp_set_max_body_size`**

  Call `evhttp_set_max_body_size` only after a settings change.

  ```lm2
  if: settingsChanged
      net\event\libevent\evhttp_set_max_body_size(http max_body_size)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [http.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4055)

  Source: [http.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-221) · [LMX adapter: net.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14232) · [http.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-223) · [LMX adapter: net.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14232)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e0a60e7e1a88893c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14343)

  Set the timeout for an HTTP request.

  **Call shape [`evhttp_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14343):**

  ```lm2
  net\event\libevent\evhttp_set_timeout(input_http input_timeout_in_secs)
  ```

  **C implementation:** [http.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4009)

  Source: [http.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-359) · [LMX adapter: net.lm2:14336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14336) · [http.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-366) · [LMX adapter: net.lm2:14336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14336)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_65418e68c6f93782).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14355)

  Set the timeout for an HTTP request.

  **Call shape [`evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14355):**

  ```lm2
  net\event\libevent\evhttp_set_timeout_tv(input_http input_tv)
  ```

  **C implementation:** [http.c:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4022)

  Source: [http.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-368) · [LMX adapter: net.lm2:14348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14348) · [http.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-375) · [LMX adapter: net.lm2:14348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14348)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_41f9e215b852c997).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_start`](../../docs/core_catalog/bindings/net.lm2#L11054)

  Start an HTTP server on the specified address and port

  **Result:** a pointer to a newly initialized evhttp server structure
  or NULL on error

  **Call shape [`evhttp_start`](../../docs/core_catalog/bindings/net.lm2#L11054):**

  ```lm2
  net\event\libevent\evhttp_start(input_address input_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start a web server on the specified address and port.

  deprecated: It does not allow an event base to be specified

  </details>

  **C implementation:** [http.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3877)

  Source: [http.c:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3872) · [http_compat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-52) · [LMX adapter: net.lm2:11045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11045)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a77bb545a0e13832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### URLs and headers

URL parsing and encoding are separate from constructing and reading request headers.

| Arguments | Purpose and use |
| --- | --- |
| `headers`, `key`, `value`, `http`, `evcon`, `req`, `cb`, `max_headers_size`, `new_max_headers_size` | Headers holds key/value pairs; add reads a value, and find returns it. Http/evcon selects the object whose header-byte limit is set. Req selects a request; cb runs after header parsing. |
| `uri`, `source_uri`, `str`, `html`, `flags`, `fragment`, `host`, `path`, `port`, `query`, `scheme`, `userinfo` | Parse reads source_uri and creates a URI object; setters assign its corresponding components. Encode/decode reads uri/str text; htmlescape reads html. Flags controls URI handling. |
| `buf`, `limit`, `decode_plus`, `size_out`, `size`, `space_to_plus` | Join writes a URI into buf with limit-byte capacity. Decode_plus permits converting “+” to a space; size_out receives the result length. Encode reads size bytes and encodes a space as “+” when space_to_plus is set. |

- [`net\event\evhttp_add_header`](../../docs/core_catalog/bindings/net.lm2#L14673)

  Adds a header to a list of existing headers.

  **Result:** 0 on success, -1  otherwise.

  **Call shape [`evhttp_add_header`](../../docs/core_catalog/bindings/net.lm2#L14673):**

  ```lm2
  net\event\libevent\evhttp_add_header(input_headers input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_find_header(), evhttp_clear_headers()

  </details>

  **C implementation:** [http.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2002)

  Source: [http.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-877) · [LMX adapter: net.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14662) · [http.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-887) · [LMX adapter: net.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14662)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a9bcb9001b826de8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_clear_headers`](../../docs/core_catalog/bindings/net.lm2#L16372)

  Removes all headers from the header list.

  **Call shape [`evhttp_clear_headers`](../../docs/core_catalog/bindings/net.lm2#L16372):**

  ```lm2
  net\event\libevent\evhttp_clear_headers(input_headers)
  ```

  **C implementation:** [http.c:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1947)

  Source: [http.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-889) · [LMX adapter: net.lm2:16367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16367) · [http.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-895) · [LMX adapter: net.lm2:16367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16367)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8d397bf731d9387).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L13975)

  **Call shape [`evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L13975):**

  ```lm2
  net\event\libevent\evhttp_connection_set_max_headers_size(input_evcon input_new_max_headers_size)
  ```

  **C implementation:** [http.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-643)

  Source: [http.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-705) · [LMX adapter: net.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13969)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ba1410d6e7124574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_decode_uri`](../../docs/core_catalog/bindings/net.lm2#L10067)

  Helper function to sort of decode a URI-encoded string. Unlike evhttp_uridecode, it decodes all plus characters that appear _after_ the first question mark character, but no plusses that occur before. This is not a good way to decode URIs in whole or in part.

  **Result:** a newly allocated unencoded URI or NULL on failure

  **Call shape [`evhttp_decode_uri`](../../docs/core_catalog/bindings/net.lm2#L10067):**

  ```lm2
  net\event\libevent\evhttp_decode_uri(input_uri)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned string must be freed by the caller

  deprecated

  deprecated: This function is deprecated; you probably want to use
  evhttp_uridecode instead.

  </details>

  **C implementation:** [http.c:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3371)

  Source: [http.c:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3369) · [http.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-931) · [LMX adapter: net.lm2:10058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10058)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_aca1b0c41c18e394).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_encode_uri`](../../docs/core_catalog/bindings/net.lm2#L10054)

  Helper function to encode a string for inclusion in a URI. All characters are replaced by their hex-escaped (%22) equivalents, except for characters explicitly unreserved by RFC3986 -- that is, ASCII alphanumeric characters, hyphen, dot, underscore, and tilde.

  **Result:** a newly allocated URI-encoded string or NULL on failure

  **Call shape [`evhttp_encode_uri`](../../docs/core_catalog/bindings/net.lm2#L10054):**

  ```lm2
  net\event\libevent\evhttp_encode_uri(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned string must be freed by the caller.

  </details>

  **C implementation:** [http.c:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3326)

  Source: [http.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-900) · [LMX adapter: net.lm2:10045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10045) · [http.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-912) · [LMX adapter: net.lm2:10045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10045)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7c8a493b0c15e0d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_find_header`](../../docs/core_catalog/bindings/net.lm2#L11562)

  Finds the value belonging to a header.

  **Result:** a pointer to the value for the header or NULL if the header
  could not be found.

  **Call shape [`evhttp_find_header`](../../docs/core_catalog/bindings/net.lm2#L11562):**

  ```lm2
  net\event\libevent\evhttp_find_header(input_headers input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_add_header(), evhttp_remove_header()

  </details>

  **C implementation:** [http.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1908)

  Source: [http.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-853) · [LMX adapter: net.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11553) · [http.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-863) · [LMX adapter: net.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11553)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e69be39f4123204a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_htmlescape`](../../docs/core_catalog/bindings/net.lm2#L10007)

  Escape HTML character entities in a string.

  **Result:** an escaped HTML string or NULL on error

  **Call shape [`evhttp_htmlescape`](../../docs/core_catalog/bindings/net.lm2#L10007):**

  ```lm2
  net\event\libevent\evhttp_htmlescape(input_html)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Replaces <, >, ", ' and & with <, >, ",
  ' and & correspondingly.

  The returned string needs to be freed by the caller.

  Replaces <, >, ", ' and & with <, >, ",
  ' and & correspondingly.

  The returned string needs to be freed by the caller.

  </details>

  **C implementation:** [http.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-270)

  Source: [http.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-262) · [http.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1009) · [LMX adapter: net.lm2:10000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10000)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4ab9d71eac35d880).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_header`](../../docs/core_catalog/bindings/net.lm2#L14657)

  Removes a header from a list of existing headers.

  **Result:** 0 if the header was removed, -1  otherwise.

  **Call shape [`evhttp_remove_header`](../../docs/core_catalog/bindings/net.lm2#L14657):**

  ```lm2
  net\event\libevent\evhttp_remove_header(input_headers input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 0,  if the header was successfully removed.
  Returns -1, if the header could not be found.

  see: evhttp_find_header(), evhttp_add_header()

  </details>

  **C implementation:** [http.c:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1967)

  Source: [http.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1961) · [http.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-866) · [LMX adapter: net.lm2:14648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14648)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_fb1a937be8260ae5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/net.lm2#L15396)

  Returns the request URI (parsed)

  **Call shape [`evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/net.lm2#L15396):**

  ```lm2
  net\event\libevent\evhttp_request_get_evhttp_uri(input_req)
  ```

  **C implementation:** [http.c:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4293)

  Source: [http.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-820) · [LMX adapter: net.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15390) · [http.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-822) · [LMX adapter: net.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15390)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c29a56ba008f85b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/net.lm2#L16319)

  Returns the input headers

  **Call shape [`evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/net.lm2#L16319):**

  ```lm2
  net\event\libevent\evhttp_request_get_input_headers(input_req)
  ```

  **C implementation:** [http.c:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4356)

  Source: [http.c:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4355) · [http.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-832) · [LMX adapter: net.lm2:16313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16313)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_70426f64163af811).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/net.lm2#L16325)

  Returns the output headers

  **Call shape [`evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/net.lm2#L16325):**

  ```lm2
  net\event\libevent\evhttp_request_get_output_headers(input_req)
  ```

  **C implementation:** [http.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4362)

  Source: [http.c:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4361) · [http.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-835) · [LMX adapter: net.lm2:16313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16313)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ea263fd03fca2bf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_uri`](../../docs/core_catalog/bindings/net.lm2#L15367)

  Returns the request URI

  **Call shape [`evhttp_request_get_uri`](../../docs/core_catalog/bindings/net.lm2#L15367):**

  ```lm2
  net\event\libevent\evhttp_request_get_uri(input_req)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allows for inspection of the request URI

  </details>

  **C implementation:** [http.c:4286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4286)

  Source: [http.c:4281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4281) · [http.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-817) · [LMX adapter: net.lm2:15356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15356)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_31fd7fe4a4d98f33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/net.lm2#L14435)

  Register callback for additional parsing of request headers.

  **Call shape [`evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/net.lm2#L14435):**

  ```lm2
  net\event\libevent\evhttp_request_set_header_cb(input_arg1 input_cb)
  ```

  **C implementation:** [http.c:4260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4260)

  Source: [http.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-559) · [LMX adapter: net.lm2:14427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14427) · [http.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-566) · [LMX adapter: net.lm2:14427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14427)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dde82ef222567dd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L14250)

  XXX Document.

  **Call shape [`evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L14250):**

  ```lm2
  net\event\libevent\evhttp_set_max_headers_size(input_http input_max_headers_size)
  ```

  <a id="worked-capi_0bd1651f57b30cb7"></a>
  **LMX example · `evhttp_set_max_headers_size`**

  Call `evhttp_set_max_headers_size` only after a settings change.

  ```lm2
  if: settingsChanged
      net\event\libevent\evhttp_set_max_headers_size(http max_headers_size)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [http.c:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4046)

  Source: [http.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-218) · [LMX adapter: net.lm2:14243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14243) · [http.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-220) · [LMX adapter: net.lm2:14243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14243)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0bd1651f57b30cb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_free`](../../docs/core_catalog/bindings/net.lm2#L16362)

  Free all memory allocated for a parsed uri. Only use this for URIs generated by evhttp_uri_parse.

  **Call shape [`evhttp_uri_free`](../../docs/core_catalog/bindings/net.lm2#L16362):**

  ```lm2
  net\event\libevent\evhttp_uri_free(input_uri)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_uri_parse()

  </details>

  **C implementation:** [http.c:5093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5093)

  Source: [http.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1162) · [LMX adapter: net.lm2:16357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16357) · [http.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1170) · [LMX adapter: net.lm2:16357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16357)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d5b4aa672cefdbaa).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/net.lm2#L15407)

  Return the fragment part of an evhttp_uri (excluding the leading "#"), or NULL if it has no fragment set

  **Call shape [`evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/net.lm2#L15407):**

  ```lm2
  net\event\libevent\evhttp_uri_get_fragment(input_uri)
  ```

  **C implementation:** [http.c:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5206)

  Source: [http.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1070) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401) · [http.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1073) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2945dc244802ed8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_host`](../../docs/core_catalog/bindings/net.lm2#L15415)

  Return the host part of an evhttp_uri, or NULL if it has no host set. The host may either be a regular hostname (conforming to the RFC 3986 "regname" production), or an IPv4 address, or the empty string, or a bracketed IPv6 address, or a bracketed 'IP-Future' address.

  **Call shape [`evhttp_uri_get_host`](../../docs/core_catalog/bindings/net.lm2#L15415):**

  ```lm2
  net\event\libevent\evhttp_uri_get_host(input_uri)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that having a NULL host means that the URI has no authority
  section, but having an empty-string host means that the URI has an
  authority section with no host part.  For example,
  "mailto:user@example.com" has a host of NULL, but "file:///etc/motd"
  has a host of "".

  </details>

  **C implementation:** [http.c:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5186)

  Source: [http.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1046) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401) · [http.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1059) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6dbd4c370c500b40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_path`](../../docs/core_catalog/bindings/net.lm2#L15421)

  Return the path part of an evhttp_uri, or NULL if it has no path set

  **Call shape [`evhttp_uri_get_path`](../../docs/core_catalog/bindings/net.lm2#L15421):**

  ```lm2
  net\event\libevent\evhttp_uri_get_path(input_uri)
  ```

  **C implementation:** [http.c:5196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5196)

  Source: [http.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1063) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401) · [http.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1065) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8c22f772b9cd6324).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_port`](../../docs/core_catalog/bindings/net.lm2#L15450)

  Return the port part of an evhttp_uri, or -1 if there is no port set.

  **Call shape [`evhttp_uri_get_port`](../../docs/core_catalog/bindings/net.lm2#L15450):**

  ```lm2
  net\event\libevent\evhttp_uri_get_port(input_uri)
  ```

  **C implementation:** [http.c:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5191)

  Source: [http.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1060) · [LMX adapter: net.lm2:15444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15444) · [http.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1062) · [LMX adapter: net.lm2:15444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15444)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_584bc9543b27f114).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_query`](../../docs/core_catalog/bindings/net.lm2#L15427)

  Return the query part of an evhttp_uri (excluding the leading "?"), or NULL if it has no query set

  **Call shape [`evhttp_uri_get_query`](../../docs/core_catalog/bindings/net.lm2#L15427):**

  ```lm2
  net\event\libevent\evhttp_uri_get_query(input_uri)
  ```

  **C implementation:** [http.c:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5201)

  Source: [http.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1066) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401) · [http.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1069) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b9de77590c65db88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/net.lm2#L15434)

  Return the scheme of an evhttp_uri, or NULL if there is no scheme has been set and the evhttp_uri contains a Relative-Ref.

  **Call shape [`evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/net.lm2#L15434):**

  ```lm2
  net\event\libevent\evhttp_uri_get_scheme(input_uri)
  ```

  **C implementation:** [http.c:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5176)

  Source: [http.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1036) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401) · [http.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1039) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_275ad9585942f592).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/net.lm2#L15440)

  Return the userinfo part of an evhttp_uri, or NULL if it has no userinfo set.

  **Call shape [`evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/net.lm2#L15440):**

  ```lm2
  net\event\libevent\evhttp_uri_get_userinfo(input_uri)
  ```

  **C implementation:** [http.c:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5181)

  Source: [http.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1040) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401) · [http.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1045) · [LMX adapter: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15401)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b7d430b789b8bb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_join`](../../docs/core_catalog/bindings/net.lm2#L14631)

  Join together the uri parts from parsed data to form a URI-Reference.

  **Result:** an joined uri as string or NULL on error

  **Call shape [`evhttp_uri_join`](../../docs/core_catalog/bindings/net.lm2#L14631):**

  ```lm2
  net\event\libevent\evhttp_uri_join(input_uri input_buf input_limit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that no escaping of reserved characters is done on the members
  of the evhttp_uri, so the generated string might not be a valid URI
  unless the members of evhttp_uri are themselves valid.

  see: evhttp_uri_parse()

  </details>

  **C implementation:** [http.c:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5112)

  Source: [http.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1172) · [LMX adapter: net.lm2:14620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14620) · [http.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1186) · [LMX adapter: net.lm2:14620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14620)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_11e6c46eaa259ebc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_new`](../../docs/core_catalog/bindings/net.lm2#L15122)

  Return a new empty evhttp_uri with no fields set.

  **Call shape [`evhttp_uri_new`](../../docs/core_catalog/bindings/net.lm2#L15122):**

  ```lm2
  net\event\libevent\evhttp_uri_new()
  ```

  **C implementation:** [http.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4656)

  Source: [http.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1023) · [LMX adapter: net.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15116) · [http.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1027) · [LMX adapter: net.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15116)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c3055195b88196ac).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L10028)

  Alias for evhttp_uri_parse_with_flags(source_uri, 0)

  **Call shape [`evhttp_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L10028):**

  ```lm2
  net\event\libevent\evhttp_uri_parse(input_source_uri)
  ```

  **C implementation:** [http.c:4929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4929)

  Source: [http.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1158) · [LMX adapter: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10022) · [http.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1160) · [LMX adapter: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10022)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9194d51498631c40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/net.lm2#L11193)

  Helper function to parse a URI-Reference as specified by RFC3986.

  **Result:** uri container to hold parsed data, or NULL if there is error

  **Call shape [`evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/net.lm2#L11193):**

  ```lm2
  net\event\libevent\evhttp_uri_parse_with_flags(input_source_uri input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function matches the URI-Reference production from RFC3986,
  which includes both URIs like

  scheme://[[userinfo]@]foo.com[:port]]/[path][?query][#fragment]

  and relative-refs like

  [path][?query][#fragment]

  Any optional elements portions not present in the original URI are
  left set to NULL in the resulting evhttp_uri.  If no port is
  specified, the port is set to -1.

  Note that no decoding is performed on percent-escaped characters in
  the string; if you want to parse them, use evhttp_uridecode or
  evhttp_parse_query_str as appropriate.

  Note also that most URI schemes will have additional constraints that
  this function does not know about, and cannot check.  For example,
  mailto://www.example.com/cgi-bin/fortune.pl is not a reasonable
  mailto url, http://www.example.com:99999/ is not a reasonable HTTP
  URL, and ftp:username@example.com is not a reasonable FTP URL.
  Nevertheless, all of these URLs conform to RFC3986, and this function
  accepts all of them as valid.

  see: evhttp_uri_free()

  </details>

  **C implementation:** [http.c:4935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4935)

  Source: [http.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1106) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11184) · [http.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1141) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11184)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3e8b8c34c2a5ef50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14643)

  Changes the flags set on a given URI. See EVHTTP_URI_* for a list of flags.

  **Call shape [`evhttp_uri_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14643):**

  ```lm2
  net\event\libevent\evhttp_uri_set_flags(input_uri input_flags)
  ```

  **C implementation:** [http.c:4665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4665)

  Source: [http.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1029) · [LMX adapter: net.lm2:14636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14636) · [http.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1034) · [LMX adapter: net.lm2:14636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14636)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_95e8edce9deafbc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/net.lm2#L14536)

  Set the fragment of an evhttp_uri, or clear the fragment if fragment==NULL. The fragment should not include a leading "#". Returns 0 on success, -1 if fragment is not well-formed.

  **Call shape [`evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/net.lm2#L14536):**

  ```lm2
  net\event\libevent\evhttp_uri_set_fragment(input_uri input_fragment)
  ```

  **C implementation:** [http.c:5286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5286)

  Source: [http.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1100) · [LMX adapter: net.lm2:14527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14527) · [http.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1104) · [LMX adapter: net.lm2:14527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14527)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8592880e75d0027).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_host`](../../docs/core_catalog/bindings/net.lm2#L14549)

  Set the host of an evhttp_uri, or clear the host if host==NULL. Returns 0 on success, -1 if host is not well-formed.

  **Call shape [`evhttp_uri_set_host`](../../docs/core_catalog/bindings/net.lm2#L14549):**

  ```lm2
  net\event\libevent\evhttp_uri_set_host(input_uri input_host)
  ```

  **C implementation:** [http.c:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5242)

  Source: [http.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1083) · [LMX adapter: net.lm2:14540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14540) · [http.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1086) · [LMX adapter: net.lm2:14540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14540)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_32a14deeb59b959d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_path`](../../docs/core_catalog/bindings/net.lm2#L14562)

  Set the path of an evhttp_uri, or clear the path if path==NULL. Returns 0 on success, -1 if path is not well-formed.

  **Call shape [`evhttp_uri_set_path`](../../docs/core_catalog/bindings/net.lm2#L14562):**

  ```lm2
  net\event\libevent\evhttp_uri_set_path(input_uri input_path)
  ```

  **C implementation:** [http.c:5269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5269)

  Source: [http.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1091) · [LMX adapter: net.lm2:14553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14553) · [http.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1094) · [LMX adapter: net.lm2:14553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14553)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_63284acaba0f8d5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_port`](../../docs/core_catalog/bindings/net.lm2#L14615)

  Set the port of an evhttp_uri, or clear the port if port==-1. Returns 0 on success, -1 if port is not well-formed.

  **Call shape [`evhttp_uri_set_port`](../../docs/core_catalog/bindings/net.lm2#L14615):**

  ```lm2
  net\event\libevent\evhttp_uri_set_port(input_uri input_port)
  ```

  **C implementation:** [http.c:5258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5258)

  Source: [http.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1087) · [LMX adapter: net.lm2:14606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14606) · [http.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1090) · [LMX adapter: net.lm2:14606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14606)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0db2fd4182333b1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_query`](../../docs/core_catalog/bindings/net.lm2#L14575)

  Set the query of an evhttp_uri, or clear the query if query==NULL. The query should not include a leading "?". Returns 0 on success, -1 if query is not well-formed.

  **Call shape [`evhttp_uri_set_query`](../../docs/core_catalog/bindings/net.lm2#L14575):**

  ```lm2
  net\event\libevent\evhttp_uri_set_query(input_uri input_query)
  ```

  **C implementation:** [http.c:5278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5278)

  Source: [http.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1095) · [LMX adapter: net.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14566) · [http.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1099) · [LMX adapter: net.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14566)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_fe2099d9698240ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/net.lm2#L14588)

  Set the scheme of an evhttp_uri, or clear the scheme if scheme==NULL. Returns 0 on success, -1 if scheme is not well-formed.

  **Call shape [`evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/net.lm2#L14588):**

  ```lm2
  net\event\libevent\evhttp_uri_set_scheme(input_uri input_scheme)
  ```

  **C implementation:** [http.c:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5225)

  Source: [http.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1075) · [LMX adapter: net.lm2:14579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14579) · [http.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1078) · [LMX adapter: net.lm2:14579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14579)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_913eed7aff7d782a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/net.lm2#L14601)

  Set the userinfo of an evhttp_uri, or clear the userinfo if userinfo==NULL. Returns 0 on success, -1 if userinfo is not well-formed.

  **Call shape [`evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/net.lm2#L14601):**

  ```lm2
  net\event\libevent\evhttp_uri_set_userinfo(input_uri input_userinfo)
  ```

  **C implementation:** [http.c:5234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5234)

  Source: [http.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1079) · [LMX adapter: net.lm2:14592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14592) · [http.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1082) · [LMX adapter: net.lm2:14592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14592)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_55ef37ee5d4da2b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uridecode`](../../docs/core_catalog/bindings/net.lm2#L11111)

  Helper function to decode a URI-escaped string or HTTP parameter.

  **Result:** a newly allocated unencoded URI or NULL on failure

  **Call shape [`evhttp_uridecode`](../../docs/core_catalog/bindings/net.lm2#L11111):**

  ```lm2
  net\event\libevent\evhttp_uridecode(input_uri input_decode_plus input_size_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If 'decode_plus' is 1, then we decode the string as an HTTP parameter
  value, and convert all plus ('+') characters to spaces.  If
  'decode_plus' is 0, we leave all plus characters unchanged.

  The returned string must be freed by the caller.

  </details>

  **C implementation:** [http.c:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3388)

  Source: [http.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-948) · [LMX adapter: net.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11100) · [http.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-964) · [LMX adapter: net.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11100)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d3fad805c50bd30e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uriencode`](../../docs/core_catalog/bindings/net.lm2#L11040)

  As evhttp_encode_uri, but if 'size' is nonnegative, treat the string as being 'size' bytes long. This allows you to encode strings that may contain 0-valued bytes.

  **Result:** a newly allocate URI-encoded string, or NULL on failure.

  **Call shape [`evhttp_uriencode`](../../docs/core_catalog/bindings/net.lm2#L11040):**

  ```lm2
  net\event\libevent\evhttp_uriencode(input_str input_size input_space_to_plus)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned string must be freed by the caller.

  Helper functions to encode/decode a string for inclusion in a URI.
  The returned string must be freed by the caller.

  </details>

  **C implementation:** [http.c:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3276)

  Source: [http.c:3271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3271) · [http.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-914) · [LMX adapter: net.lm2:11028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11028)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_552fcee1a0970684).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Connection and request objects

A request retains HTTP message parameters and is associated with a connection; a callback handles its outcome.

| Arguments | Purpose and use |
| --- | --- |
| `evcon`, `base`, `dnsbase`, `bev`, `address`, `port`, `family`, `flags` | Evcon is the connection; base/dnsbase is its loop/resolver, and bev its transport. Create reads remote address/port; set_local_* assigns local values, and get_peer returns remote values. Family/flags selects connection behavior. |
| `req`, `type`, `uri`, `cb`, `arg`, `cbarg`, `cb_arg` | Req is the request; type/uri supplies its HTTP method and path. Cb with arg/cbarg/cb_arg handles request completion, a chunk, an error, or connection closure, according to the setter. |
| `tv`, `timeout_in_secs`, `retry_max`, `new_max_body_size` | Timeout uses timeval or integer seconds. Initial_retry_tv sets the initial retry delay; retry_max limits retries. New_max_body_size limits body bytes. |

- [`net\event\evhttp_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L16334)

  Cancels a pending HTTP request.

  **Call shape [`evhttp_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L16334):**

  ```lm2
  net\event\libevent\evhttp_cancel_request(input_req)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Cancels an ongoing HTTP request.  The callback associated with this request
  is not executed and the request object is freed.  If the request is
  currently being processed, e.g. it is ongoing, the corresponding
  evhttp_connection object is going to get reset.

  A request cannot be canceled if its callback has executed already. A request
  may be canceled reentrantly from its chunked callback.

  </details>

  **C implementation:** [http.c:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2870)

  Source: [http.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-796) · [LMX adapter: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16329) · [http.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-810) · [LMX adapter: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16329)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dd8499459c0f7981).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L13708)

  Create and return a connection object that can be used to for making HTTP requests. The connection object tries to resolve address and establish the connection when it is given an http request object.

  **Result:** an evhttp_connection object that can be used for making requests or
  NULL on error

  **Call shape [`evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L13708):**

  ```lm2
  net\event\libevent\evhttp_connection_base_bufferevent_new(input_base input_dnsbase input_bev input_address input_port)
  ```

  **C implementation:** [http.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2545)

  Source: [http.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-507) · [LMX adapter: net.lm2:13689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13689) · [http.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-524) · [LMX adapter: net.lm2:13689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13689)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_93388c2d02ca7f83).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_base_new`](../../docs/core_catalog/bindings/net.lm2#L13684)

  Create and return a connection object that can be used to for making HTTP requests. The connection object tries to resolve address and establish the connection when it is given an http request object.

  **Result:** an evhttp_connection object that can be used for making requests or
  NULL on error

  **Call shape [`evhttp_connection_base_new`](../../docs/core_catalog/bindings/net.lm2#L13684):**

  ```lm2
  net\event\libevent\evhttp_connection_base_new(input_base input_dnsbase input_address input_port)
  ```

  **C implementation:** [http.c:2621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2621)

  Source: [http.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-631) · [LMX adapter: net.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13669) · [http.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-645) · [LMX adapter: net.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13669)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b1371f0f91385957).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_free`](../../docs/core_catalog/bindings/net.lm2#L16244)

  Frees an http connection

  **Call shape [`evhttp_connection_free`](../../docs/core_catalog/bindings/net.lm2#L16244):**

  ```lm2
  net\event\libevent\evhttp_connection_free(input_evcon)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Clean up a connection object

  </details>

  **C implementation:** [http.c:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1230)

  Source: [http.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1225) · [http.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-712) · [LMX adapter: net.lm2:16239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16239)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dfc597a067da642c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/net.lm2#L16250)

  Disowns a given connection object

  **Call shape [`evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/net.lm2#L16250):**

  ```lm2
  net\event\libevent\evhttp_connection_free_on_completion(input_evcon)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Can be used to tell libevent to free the connection object after
  the last request has completed or failed.

  </details>

  **C implementation:** [http.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1288)

  Source: [http.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-716) · [LMX adapter: net.lm2:16239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16239) · [http.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-722) · [LMX adapter: net.lm2:16239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16239)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6e39fed00f6fbf29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_addr`](../../docs/core_catalog/bindings/net.lm2#L16215)

  Get the remote address associated with this connection. extracted from getpeername() OR from nameserver.

  **Result:** NULL if getpeername() return non success,
  or connection is not connected,
  otherwise it return pointer to struct sockaddr_storage

  **Call shape [`evhttp_connection_get_addr`](../../docs/core_catalog/bindings/net.lm2#L16215):**

  ```lm2
  net\event\libevent\evhttp_connection_get_addr(input_evcon)
  ```

  **C implementation:** [http.c:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2724)

  Source: [http.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-768) · [LMX adapter: net.lm2:16207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16207) · [http.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-776) · [LMX adapter: net.lm2:16207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16207)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bea85a12ccce48b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_base`](../../docs/core_catalog/bindings/net.lm2#L16260)

  Returns the underlying event_base for this connection

  **Call shape [`evhttp_connection_get_base`](../../docs/core_catalog/bindings/net.lm2#L16260):**

  ```lm2
  net\event\libevent\evhttp_connection_get_base(input_req)
  ```

  **C implementation:** [http.c:4247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4247)

  Source: [http.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-698) · [LMX adapter: net.lm2:16254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16254) · [http.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-702) · [LMX adapter: net.lm2:16254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16254)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b82018826c2951d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/net.lm2#L16225)

  Return the bufferevent that an evhttp_connection is using.

  **Call shape [`evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/net.lm2#L16225):**

  ```lm2
  net\event\libevent\evhttp_connection_get_bufferevent(input_evcon)
  ```

  **C implementation:** [http.c:2609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2609)

  Source: [http.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-527) · [LMX adapter: net.lm2:16219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16219) · [http.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-531) · [LMX adapter: net.lm2:16219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16219)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7ee680783acce6ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_peer`](../../docs/core_catalog/bindings/net.lm2#L14085)

  Get the remote address and port associated with this connection.

  **Call shape [`evhttp_connection_get_peer`](../../docs/core_catalog/bindings/net.lm2#L14085):**

  ```lm2
  net\event\libevent\evhttp_connection_get_peer(input_evcon input_address input_port)
  ```

  **C implementation:** [http.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2716)

  Source: [http.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-763) · [LMX adapter: net.lm2:14076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14076) · [http.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-765) · [LMX adapter: net.lm2:14076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14076)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8aad19b3b26eaf43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_server`](../../docs/core_catalog/bindings/net.lm2#L16235)

  Return the HTTP server associated with this connection, or NULL.

  **Call shape [`evhttp_connection_get_server`](../../docs/core_catalog/bindings/net.lm2#L16235):**

  ```lm2
  net\event\libevent\evhttp_connection_get_server(input_evcon)
  ```

  **C implementation:** [http.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2615)

  Source: [http.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-533) · [LMX adapter: net.lm2:16229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16229) · [http.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-537) · [LMX adapter: net.lm2:16229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16229)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_002082a19f16e198).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_new`](../../docs/core_catalog/bindings/net.lm2#L11067)

  A connection object that can be used to for making HTTP requests. The connection object tries to establish the connection when it is given an http request object.

  **Call shape [`evhttp_connection_new`](../../docs/core_catalog/bindings/net.lm2#L11067):**

  ```lm2
  net\event\libevent\evhttp_connection_new(input_address input_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Creates a TCP connection to the specified port and executes a callback
  when finished.  Failure or success is indicate by the passed connection
  object.

  Although this interface accepts a hostname, it is intended to take
  only numeric hostnames so that non-blocking DNS resolution can
  happen elsewhere.

  deprecated: It does not allow an event base to be specified

  </details>

  **C implementation:** [http.c:2539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2539)

  Source: [http.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2528) · [http_compat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-65) · [LMX adapter: net.lm2:11058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11058)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a226a6613f60cb53).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_base`](../../docs/core_catalog/bindings/net.lm2#L14098)

  Associates an event base with the connection - can only be called on a freshly created connection object that has not been used yet.

  **Call shape [`evhttp_connection_set_base`](../../docs/core_catalog/bindings/net.lm2#L14098):**

  ```lm2
  net\event\libevent\evhttp_connection_set_base(input_evcon input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: XXXX Why?

  </details>

  **C implementation:** [http.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2650)

  Source: [http_compat.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-76) · [LMX adapter: net.lm2:14090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14090) · [http_compat.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-83) · [LMX adapter: net.lm2:14090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14090)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_454bed15c66250e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/net.lm2#L14001)

  Set a callback for connection close.

  **Call shape [`evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/net.lm2#L14001):**

  ```lm2
  net\event\libevent\evhttp_connection_set_closecb(input_evcon input_arg2 input_arg3)
  ```

  **C implementation:** [http.c:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2708)

  Source: [http.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-758) · [LMX adapter: net.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13992) · [http.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-760) · [LMX adapter: net.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13992)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_efeeccb38c2a0cf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_family`](../../docs/core_catalog/bindings/net.lm2#L14013)

  Set family hint for DNS requests.

  **Call shape [`evhttp_connection_set_family`](../../docs/core_catalog/bindings/net.lm2#L14013):**

  ```lm2
  net\event\libevent\evhttp_connection_set_family(input_evcon input_family)
  ```

  **C implementation:** [http.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2627)

  Source: [http.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-649) · [LMX adapter: net.lm2:14006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14006) · [http.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-653) · [LMX adapter: net.lm2:14006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14006)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_895c80bc392058f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14026)

  Set connection flags.

  **Result:** 0 on success, otherwise non zero (for example if flag doesn't
  supported).

  **Call shape [`evhttp_connection_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14026):**

  ```lm2
  net\event\libevent\evhttp_connection_set_flags(input_evcon input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: EVHTTP_CON_*

  </details>

  **C implementation:** [http.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2633)

  Source: [http.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-666) · [LMX adapter: net.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14017) · [http.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-674) · [LMX adapter: net.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14017)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b82ff23275d63f4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/net.lm2#L14063)

  Sets the delay before retrying requests on this connection. This is only used if evhttp_connection_set_retries is used to make the number of retries at least one. Each retry after the first is twice as long as the one before it.

  **Call shape [`evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/net.lm2#L14063):**

  ```lm2
  net\event\libevent\evhttp_connection_set_initial_retry_tv(input_evcon input_tv)
  ```

  **C implementation:** [http.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2689)

  Source: [http.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-745) · [LMX adapter: net.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14053) · [http.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-750) · [LMX adapter: net.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14053)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_357fefcb26579f06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/net.lm2#L13954)

  sets the ip address from which http connections are made

  **Call shape [`evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/net.lm2#L13954):**

  ```lm2
  net\event\libevent\evhttp_connection_set_local_address(input_evcon input_address)
  ```

  **C implementation:** [http.c:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1293)

  Source: [http.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-724) · [LMX adapter: net.lm2:13947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13947) · [http.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-726) · [LMX adapter: net.lm2:13947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13947)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_35271eff872f1dc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/net.lm2#L13987)

  sets the local port from which http connections are made

  **Call shape [`evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/net.lm2#L13987):**

  ```lm2
  net\event\libevent\evhttp_connection_set_local_port(input_evcon input_port)
  ```

  **C implementation:** [http.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1304)

  Source: [http.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-729) · [LMX adapter: net.lm2:13980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13980) · [http.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-731) · [LMX adapter: net.lm2:13980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13980)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0399a7df95b2ea8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L13965)

  **Call shape [`evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L13965):**

  ```lm2
  net\event\libevent\evhttp_connection_set_max_body_size(input_evcon input_new_max_body_size)
  ```

  **C implementation:** [http.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-652)

  Source: [http.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-709) · [LMX adapter: net.lm2:13959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13959)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1d8a18a8801fe72a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_retries`](../../docs/core_catalog/bindings/net.lm2#L14037)

  Sets the retry limit for this connection - -1 repeats indefinitely

  **Call shape [`evhttp_connection_set_retries`](../../docs/core_catalog/bindings/net.lm2#L14037):**

  ```lm2
  net\event\libevent\evhttp_connection_set_retries(input_evcon input_retry_max)
  ```

  **C implementation:** [http.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2701)

  Source: [http.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-753) · [LMX adapter: net.lm2:14030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14030) · [http.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-755) · [LMX adapter: net.lm2:14030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14030)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0800f58d49cee447).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14048)

  Sets the timeout in seconds for events related to this connection

  **Call shape [`evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14048):**

  ```lm2
  net\event\libevent\evhttp_connection_set_timeout(input_evcon input_timeout_in_secs)
  ```

  **C implementation:** [http.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2660)

  Source: [http.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-734) · [LMX adapter: net.lm2:14041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14041) · [http.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-736) · [LMX adapter: net.lm2:14041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14041)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f92bcee24dbc9359).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14071)

  Sets the timeout for events related to this connection. Takes a struct timeval.

  **Call shape [`evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14071):**

  ```lm2
  net\event\libevent\evhttp_connection_set_timeout_tv(input_evcon input_tv)
  ```

  **C implementation:** [http.c:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2674)

  Source: [http.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-739) · [LMX adapter: net.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14053) · [http.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-742) · [LMX adapter: net.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14053)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dcb9ed19dc55d4f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_make_request`](../../docs/core_catalog/bindings/net.lm2#L14116)

  Make an HTTP request over the specified connection.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evhttp_make_request`](../../docs/core_catalog/bindings/net.lm2#L14116):**

  ```lm2
  net\event\libevent\evhttp_make_request(input_evcon input_req input_type input_uri)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The connection gets ownership of the request.  On failure, the
  request object is no longer valid as it has been freed.

  Starts an HTTP request on the provided evhttp_connection object.
  If the connection object is not connected to the web server already,
  this will start the connection.

  see: evhttp_cancel_request()

  </details>

  **C implementation:** [http.c:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2814)

  Source: [http.c:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2807) · [http.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-778) · [LMX adapter: net.lm2:14103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14103)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6955299b877232a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_free`](../../docs/core_catalog/bindings/net.lm2#L16340)

  Frees the request object and removes associated events.

  **Call shape [`evhttp_request_free`](../../docs/core_catalog/bindings/net.lm2#L16340):**

  ```lm2
  net\event\libevent\evhttp_request_free(input_req)
  ```

  **C implementation:** [http.c:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4195)

  Source: [http.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-627) · [LMX adapter: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16329) · [http.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-629) · [LMX adapter: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16329)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_01da5910a3d4e38f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_command`](../../docs/core_catalog/bindings/net.lm2#L15377)

  Returns the request command

  **Call shape [`evhttp_request_get_command`](../../docs/core_catalog/bindings/net.lm2#L15377):**

  ```lm2
  net\event\libevent\evhttp_request_get_command(input_req)
  ```

  **C implementation:** [http.c:4339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4339)

  Source: [http.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-823) · [LMX adapter: net.lm2:15371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15371) · [http.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-825) · [LMX adapter: net.lm2:15371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15371)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_43b8199b89b4be7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_connection`](../../docs/core_catalog/bindings/net.lm2#L16309)

  Returns the connection object associated with the request or NULL

  **Call shape [`evhttp_request_get_connection`](../../docs/core_catalog/bindings/net.lm2#L16309):**

  ```lm2
  net\event\libevent\evhttp_request_get_connection(input_req)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The user needs to either free the request explicitly or call
  evhttp_send_reply_end().

  </details>

  **C implementation:** [http.c:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4241)

  Source: [http.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-689) · [LMX adapter: net.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16303) · [http.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-696) · [LMX adapter: net.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16303)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_01e221f9c5152015).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_host`](../../docs/core_catalog/bindings/net.lm2#L16273)

  Returns the host associated with the request. If a client sends an absolute URI, the host part of that is preferred. Otherwise, the input headers are searched for a Host: header. NULL is returned if no absolute URI or Host: header is provided.

  **Call shape [`evhttp_request_get_host`](../../docs/core_catalog/bindings/net.lm2#L16273):**

  ```lm2
  net\event\libevent\evhttp_request_get_host(input_req)
  ```

  **C implementation:** [http.c:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4301)

  Source: [http.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-844) · [LMX adapter: net.lm2:16265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16265) · [http.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-849) · [LMX adapter: net.lm2:16265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16265)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cfb17dc50d213332).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/net.lm2#L16293)

  Returns the input buffer

  **Call shape [`evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/net.lm2#L16293):**

  ```lm2
  net\event\libevent\evhttp_request_get_input_buffer(input_req)
  ```

  **C implementation:** [http.c:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4368)

  Source: [http.c:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4367) · [http.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-838) · [LMX adapter: net.lm2:16287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16287)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4016acbccf745e1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/net.lm2#L16299)

  Returns the output buffer

  **Call shape [`evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/net.lm2#L16299):**

  ```lm2
  net\event\libevent\evhttp_request_get_output_buffer(input_req)
  ```

  **C implementation:** [http.c:4374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4374)

  Source: [http.c:4373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4373) · [http.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-841) · [LMX adapter: net.lm2:16287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16287)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4e94d138804d657e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_response_code`](../../docs/core_catalog/bindings/net.lm2#L15386)

  **Call shape [`evhttp_request_get_response_code`](../../docs/core_catalog/bindings/net.lm2#L15386):**

  ```lm2
  net\event\libevent\evhttp_request_get_response_code(input_req)
  ```

  **C implementation:** [http.c:4344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4344)

  Source: [http.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-828) · [LMX adapter: net.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15381)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f5b1db26f13cd9cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/net.lm2#L15361)

  **Call shape [`evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/net.lm2#L15361):**

  ```lm2
  net\event\libevent\evhttp_request_get_response_code_line(input_req)
  ```

  **C implementation:** [http.c:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4350)

  Source: [http.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-830) · [LMX adapter: net.lm2:15356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15356)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_152274f7869665cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_is_owned`](../../docs/core_catalog/bindings/net.lm2#L16283)

  Returns 1 if the request is owned by the user

  **Call shape [`evhttp_request_is_owned`](../../docs/core_catalog/bindings/net.lm2#L16283):**

  ```lm2
  net\event\libevent\evhttp_request_is_owned(input_req)
  ```

  <a id="worked-capi_eb45204751b91773"></a>
  **LMX example · `evhttp_request_is_owned`**

  Record the answer from `evhttp_request_is_owned` and count true results.

  ```lm2
  int: matches := 0
  int: flag := net\event\libevent\evhttp_request_is_owned(req)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [http.c:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4235)

  Source: [http.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-685) · [LMX adapter: net.lm2:16277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16277) · [http.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-687) · [LMX adapter: net.lm2:16277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16277)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eb45204751b91773).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_new`](../../docs/core_catalog/bindings/net.lm2#L11221)

  Creates a new request object that needs to be filled in with the request parameters. The callback is executed when the request completed or an error occurred.

  **Call shape [`evhttp_request_new`](../../docs/core_catalog/bindings/net.lm2#L11221):**

  ```lm2
  net\event\libevent\evhttp_request_new(input_cb input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Request related functions

  </details>

  **C implementation:** [http.c:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4145)

  Source: [http.c:4140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4140) · [http.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-539) · [LMX adapter: net.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11212)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eeac49bf6df4d820).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_own`](../../docs/core_catalog/bindings/net.lm2#L16346)

  Takes ownership of the request object

  **Call shape [`evhttp_request_own`](../../docs/core_catalog/bindings/net.lm2#L16346):**

  ```lm2
  net\event\libevent\evhttp_request_own(input_req)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Can be used in a request callback to keep onto the request until
  evhttp_request_free() is explicitly called by the user.

  </details>

  **C implementation:** [http.c:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4229)

  Source: [http.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-677) · [LMX adapter: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16329) · [http.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-683) · [LMX adapter: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16329)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2c53daff04bab4c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/net.lm2#L14410)

  Enable delivery of chunks to requestor.

  **Call shape [`evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/net.lm2#L14410):**

  ```lm2
  net\event\libevent\evhttp_request_set_chunked_cb(input_arg1 input_cb)
  ```

  **C implementation:** [http.c:4253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4253)

  Source: [http.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-548) · [LMX adapter: net.lm2:14401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14401) · [http.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-556) · [LMX adapter: net.lm2:14401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14401)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0664615b530cd24e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L14422)

  Set a callback for errors

  **Call shape [`evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L14422):**

  ```lm2
  net\event\libevent\evhttp_request_set_error_cb(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evhttp_request_error for error types.

  On error, both the error callback and the regular callback will be called,
  error callback is called before the regular callback.

  </details>

  **C implementation:** [http.c:4267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4267)

  Source: [http.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-600) · [LMX adapter: net.lm2:14415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14415) · [http.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-608) · [LMX adapter: net.lm2:14415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14415)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ec08f0282f0c5a54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/net.lm2#L14450)

  Set a callback to be called on request completion of evhttp_send_* function.

  **Call shape [`evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/net.lm2#L14450):**

  ```lm2
  net\event\libevent\evhttp_request_set_on_complete_cb(input_req input_cb input_cb_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function will be called on the completion of the request after
  the output data has been written and before the evhttp_request object
  is destroyed. This can be useful for tracking resources associated with a
  request (ex: timing metrics).

  </details>

  **C implementation:** [http.c:4274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4274)

  Source: [http.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-611) · [LMX adapter: net.lm2:14440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14440) · [http.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-624) · [LMX adapter: net.lm2:14440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14440)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_01f61cd6724b1a3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
