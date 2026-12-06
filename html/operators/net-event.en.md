# Network events

Network events — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

An event loop waits for sockets, timers and signals and invokes registered handlers. An event base owns registrations; the application adds events, runs the loop and removes registrations before releasing their data.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L7762) | Portable event dispatch and buffered I/O. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L7449) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Event loop and handlers](net-event--loop.en.md) | 134 |
| [Buffers and stream I/O](net-event--buffers.en.md) | 123 |
| [Name resolution](net-event--dns.en.md) | 61 |
| [HTTP servers and requests](net-event--http.en.md) | 107 |

## Contents

- [Accepting connections](#purpose-listeners)
- [Timers and timeouts](#purpose-timers)
- [Signals](#purpose-signals)
- [Remote procedure calls](#purpose-rpc)

<a id="purpose-listeners"></a>
## Accepting connections

A listener watches for incoming connections and passes accepted connections to a handler.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`lev` is the listener. `cb` and `arg` set the new-connection callback and its user data; `errorcb` handles listener errors. Enable/disable takes only lev.

- [`net\event\evconnlistener_disable`](../../docs/core_catalog/bindings/net.lm2#L8612)

  Stop listening for connections on an evconnlistener.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_disable(lev := input_lev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L163) · [listener.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9dbdf34711134aa9).

- [`net\event\evconnlistener_enable`](../../docs/core_catalog/bindings/net.lm2#L8618)

  Re-enable an evconnlistener that has been disabled.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_enable(lev := input_lev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L158) · [listener.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b5d470def06317ef).

- [`net\event\evconnlistener_set_cb`](../../docs/core_catalog/bindings/net.lm2#L10995)

  Change the callback on the listener to cb and its user_data to arg.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_set_cb(lev := input_lev; cb := input_cb; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L177) · [listener.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_80573c199290c681).

- [`net\event\evconnlistener_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L11007)

  Set an evconnlistener's error callback.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_set_error_cb(lev := input_lev; errorcb := input_errorcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L183) · [listener.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a43d430d05ffdc5e).

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`lev` is the listener to release. `sock` is the socket to close or mark close-on-exec.

- [`net\event\evconnlistener_free`](../../docs/core_catalog/bindings/net.lm2#L8627)

  Disable and deallocate an evconnlistener.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_free(lev := input_lev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L153) · [listener.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bd4cc8834e9ca45a).

- [`net\event\evutil_closesocket`](../../docs/core_catalog/bindings/net.lm2#L7817)

  Do the platform-specific call needed to close a socket returned from socket() or accept().

  **Result:** 0 on success (whether the operation is supported or not),
  -1 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_closesocket(sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L447) · [util.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_685c0cf74515b762).

- [`net\event\evutil_make_socket_closeonexec`](../../docs/core_catalog/bindings/net.lm2#L7846)

  Do platform-specific operations as needed to close a socket upon a successful execution of one of the exec*() functions.

  **Result:** 0 on success, -1 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_make_socket_closeonexec(sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L438) · [util.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8fb5e6ab3f842be2).

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`lev` selects the listener whose event base or socket is queried; `sock` selects the socket whose error code is requested.

- [`net\event\evconnlistener_get_base`](../../docs/core_catalog/bindings/net.lm2#L8602)

  Return an evconnlistener's associated event_base.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_get_base(lev := input_lev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L169) · [listener.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7194d1849c432b97).

- [`net\event\evconnlistener_get_fd`](../../docs/core_catalog/bindings/net.lm2#L8592)

  Return the socket that an evconnlistner is listening on.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_get_fd(lev := input_lev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L173) · [listener.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ce52c2ea240c76f3).

- [`net\event\evutil_socket_geterror`](../../docs/core_catalog/bindings/net.lm2#L7867)

  Return the most recent socket error to occur on sock.

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_socket_geterror(sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L478) · [util.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6777fe67208c8787).

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`base` services the listener; `cb` receives connections and `ptr` user data. New takes an existing `fd`, while new_bind takes `sa` with size `socklen`. `flags` and `backlog` select behavior and the pending-connection queue.

- [`net\event\evconnlistener_new`](../../docs/core_catalog/bindings/net.lm2#L11631)

  Allocate a new evconnlistener object to listen for incoming TCP connections on a given file descriptor.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_new(base := input_base; cb := input_cb; ptr := input_ptr; flags := input_flags; backlog := input_backlog; fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L113) · [listener.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_73d6553b008a99e0).

- [`net\event\evconnlistener_new_bind`](../../docs/core_catalog/bindings/net.lm2#L11494)

  Allocate a new evconnlistener object to listen for incoming TCP connections on a given address.

  **Call shape:**

  ```lm2
  net\event\libevent\evconnlistener_new_bind(base := input_base; cb := input_cb; ptr := input_ptr; flags := input_flags; backlog := input_backlog; sa := input_sa; socklen := input_socklen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [listener.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L134) · [listener.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_27184447febf8ebe).

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `errcode` | Sock is the socket to configure. Errcode is converted to an error message. |
| `d`, `type`, `protocol`, `sv` | Socketpair creates two sockets of domain d, type, and protocol; sv receives both descriptors. |

- [`net\event\evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/bindings/net.lm2#L7824)

  Set ipv6 only bind socket option to make listener work only in ipv6 sockets.

  **Result:** 0 on success, -1 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_make_listen_socket_ipv6only(sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L426) · [util.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f8e9b44e47313b35).

- [`net\event\evutil_make_listen_socket_reuseable`](../../docs/core_catalog/bindings/net.lm2#L7831)

  Do platform-specific operations to make a listener socket reusable.

  **Result:** 0 on success, -1 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_make_listen_socket_reuseable(sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L399) · [util.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9a64732187328f5b).

- [`net\event\evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/bindings/net.lm2#L7838)

  Do platform-specific operations to make a listener port reusable.

  **Result:** 0 on success, -1 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_make_listen_socket_reuseable_port(sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L413) · [util.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a5bc77ff4ae69835).

- [`net\event\evutil_make_socket_nonblocking`](../../docs/core_catalog/bindings/net.lm2#L7853)

  Do platform-specific operations as needed to make a socket nonblocking.

  **Result:** 0 on success, -1 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_make_socket_nonblocking(sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L391) · [util.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_43587dccae11997f).

- [`net\event\evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/bindings/net.lm2#L7861)

  Do platform-specific operations, if possible, to make a tcp listener socket defer accept()s until there is data to read.

  **Result:** 0 on success (whether the operation is supported or not),
  -1 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_make_tcp_listen_socket_deferred(sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L458) · [util.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3cad4869ac051a72).

- [`net\event\evutil_socket_error_to_string`](../../docs/core_catalog/bindings/net.lm2#L9290)

  Convert a socket error to a string.

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_socket_error_to_string(errcode := input_errcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [evutil.c:1756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil.c#L1756) · [util.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_104a259a0f8c50d3).

- [`net\event\evutil_socketpair`](../../docs/core_catalog/bindings/net.lm2#L13073)

  Create two new sockets that are connected to each other.

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_socketpair(d := input_d; type := input_type; protocol := input_protocol; sv := input_sv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L378) · [util.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0bf5b85169b3abda).

<a id="purpose-timers"></a>
## Timers and timeouts

A timeout determines the next handler invocation or the completion of a pending operation.

| Arguments | Purpose and use |
| --- | --- |
| `f`, `s`, `for_read` | APR waits for file f or socket s readiness; for_read selects reading or writing. |
| `base`, `duration`, `ev`, `timer`, `tp` | Base is the event loop. Duration supplies a common timeout as timeval; ev selects the timer to remove. Gettime writes monotonic time into tp using base or timer. |
| `evbuf`, `tag`, `tv`, `need_tag`, `ptv` | Marshal appends tv to evbuf under tag; unmarshal expects need_tag and writes the time value into ptv. |

- [`net\event\wait_for_io_or_timeout`](../../docs/core_catalog/bindings/net.lm2#L7464)

  Wait for IO to occur or timeout.

  **Result:** APR_TIMEUP if we run out of time.

  **Call shape:**

  ```lm2
  net\event\apr\wait_for_io_or_timeout(f := input_f; s := input_s; for_read := input_for_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [waitio.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/support/unix/waitio.c#L23) · [apr_support.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_support.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7394fa4c6174db2f).

- [`net\event\base_init_common_timeout`](../../docs/core_catalog/bindings/net.lm2#L11696)

  Prepare an event_base to use a large number of timeouts with the same duration.

  **Call shape:**

  ```lm2
  net\event\libevent\base_init_common_timeout(base := input_base; duration := input_duration)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [event.h:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1492) · [event.h:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1512)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4fef9bfbb6a0040c).

- [`net\event\gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L11767)

  Query the current monotonic time from a the timer for a struct event_base.

  **Call shape:**

  ```lm2
  net\event\libevent\gettime_monotonic(base := input_base; tp := input_tp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [event.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1088) · [event.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eee68f0be5c6c451).

- [`net\event\remove_timer`](../../docs/core_catalog/bindings/net.lm2#L8765)

  Remove a timer from a pending event without removing the event itself.

  **Result:** 0 on success, or -1 if an error occurred.

  **Call shape:**

  ```lm2
  net\event\libevent\remove_timer(ev := input_ev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [event.h:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1235) · [event.h:1245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1245)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_49cb31e91471149a).

- [`net\event\evtag_marshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L10273)

  **Call shape:**

  ```lm2
  net\event\libevent\evtag_marshal_timeval(evbuf := input_evbuf; tag := input_tag; tv := input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [tag.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4f43af7f4265b792).

- [`net\event\evtag_unmarshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L10261)

  **Call shape:**

  ```lm2
  net\event\libevent\evtag_unmarshal_timeval(evbuf := input_evbuf; need_tag := input_need_tag; ptv := input_ptv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [tag.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3cc3bd78dc3dd428).

- [`net\event\evutil_gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L12934)

  Query the current monotonic time from a struct evutil_monotonic_timer previously configured with evutil_configure_monotonic_time(). Monotonic time is guaranteed never to run in reverse, but is not necessarily epoch- based, or relative to any other definite point. Use it to make reliable measurements of elapsed time between events even when the system time may be changed.

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_gettime_monotonic(timer := input_timer; tp := input_tp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [evutil_time.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L285) · [util.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8096affd41de0e9).

- [`net\event\evutil_monotonic_timer_free`](../../docs/core_catalog/bindings/net.lm2#L9212)

  Free a struct evutil_monotonic_timer that was allocated using evutil_monotonic_timer_new().

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_monotonic_timer_free(timer := input_timer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [evutil_time.c:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L264) · [util.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6a2a7b1ac1a381df).

- [`net\event\evutil_monotonic_timer_new`](../../docs/core_catalog/bindings/net.lm2#L13348)

  Allocate a new struct evutil_monotonic_timer for use with the evutil_configure_monotonic_time() and evutil_gettime_monotonic() functions. You must configure the timer with evutil_configure_monotonic_time() before using it.

  **Call shape:**

  ```lm2
  net\event\libevent\evutil_monotonic_timer_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [evutil_time.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L247) · [util.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_398bde009c88750d).

<a id="purpose-signals"></a>
## Signals

Registration connects a system signal with handling inside the event loop.

`base` is the event loop; `sig` is the signal number whose registered events are to be activated.

- [`net\event\base_active_by_signal`](../../docs/core_catalog/bindings/net.lm2#L11845)

  Activates all pending signals with a given signal number

  **Call shape:**

  ```lm2
  net\event\libevent\base_active_by_signal(base := input_base; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [event.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1575) · [event.h:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1585)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_62734ad1bcca81ce).

<a id="purpose-rpc"></a>
## Remote procedure calls

A request description connects data, serialization, and send and reply handlers.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `vbase`, `pool`, `evcon`, `rpc`, `name`, `rpcname` | Base/vbase serves RPC; pool holds client HTTP connections evcon. Name/rpcname selects a procedure; rpc holds its description. |
| `ctx`, `req`, `request`, `reply`, `res` | Request/reply are request and response objects; ctx/req is the call-control object. Resume_request continues a suspended call with hook result res. |
| `hook_type`, `cb`, `callback`, `cb_arg`, `cbarg`, `handle` | Hook_type selects a hook stage; cb/callback receives the event with cb_arg/cbarg. Remove_hook takes the handle returned by add_hook. |
| `key`, `data`, `data_size` | Add_meta stores hook data under key; find_meta returns its pointer through data. Data_size supplies or receives the byte length. |
| `req_new`, `req_new_arg`, `req_free`, `req_marshal`, `req_unmarshal`, `rpl_new`, `rpl_new_arg`, `rpl_free`, `rpl_clear`, `rpl_complete`, `rpl_marshal`, `rpl_unmarshal` | Paired req_*/rpl_* callbacks create, encode, decode, and release request/response objects. Req_new_arg/rpl_new_arg is passed to their constructors; rpl_complete tests response completeness, and rpl_clear clears it before decoding. |

- [`net\event\evrpc_add_hook`](../../docs/core_catalog/bindings/net.lm2#L13108)

  adds a processing hook to either an rpc base or rpc pool

  **Result:** a handle to the hook so it can be removed later

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_add_hook(vbase := input_vbase; hook_type := input_hook_type; cb := input_cb; cb_arg := input_cb_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L496) · [rpc.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9d054cbf265d8a77).

- [`net\event\evrpc_hook_add_meta`](../../docs/core_catalog/bindings/net.lm2#L13124)

  adds meta data to request

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_hook_add_meta(ctx := input_ctx; key := input_key; data := input_data; data_size := input_data_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [evrpc.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L1027) · [rpc.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_10bb1a18e32c800a).

- [`net\event\evrpc_hook_find_meta`](../../docs/core_catalog/bindings/net.lm2#L13142)

  retrieves meta data previously associated

  **Result:** 0 on success or -1 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_hook_find_meta(ctx := input_ctx; key := input_key; data := input_data; data_size := input_data_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L554) · [rpc.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1f31252cafc16a73).

- [`net\event\evrpc_make_request`](../../docs/core_catalog/bindings/net.lm2#L9192)

  Makes an RPC request based on the provided context.

  **Result:** 0 on success, -1 otherwise.

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_make_request(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L390) · [rpc.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_966dce0f7cbcc8fa).

- [`net\event\evrpc_make_request_ctx`](../../docs/core_catalog/bindings/net.lm2#L12854)

  use EVRPC_GENERATE instead

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_make_request_ctx(pool := input_pool; request := input_request; reply := input_reply; rpcname := input_rpcname; req_marshal := input_req_marshal; rpl_clear := input_rpl_clear; rpl_unmarshal := input_rpl_unmarshal; cb := input_cb; cbarg := input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L194) · [rpc.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_74bfa353d112b583).

- [`net\event\evrpc_pool_add_connection`](../../docs/core_catalog/bindings/net.lm2#L12805)

  Adds a connection over which rpc can be dispatched to the pool.

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_pool_add_connection(pool := input_pool; evcon := input_evcon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [evrpc.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L574) · [rpc.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7e3d8ed5f2a1b849).

- [`net\event\evrpc_pool_remove_connection`](../../docs/core_catalog/bindings/net.lm2#L12812)

  Removes a connection from the pool.

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_pool_remove_connection(pool := input_pool; evcon := input_evcon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L437) · [rpc.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b49e1c150cf6c452).

- [`net\event\evrpc_register_generic`](../../docs/core_catalog/bindings/net.lm2#L12779)

  Function for registering a generic RPC with the RPC base.

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_register_generic(base := input_base; name := input_name; callback := input_callback; cbarg := input_cbarg; req_new := input_req_new; req_new_arg := input_req_new_arg; req_free := input_req_free; req_unmarshal := input_req_unmarshal; rpl_new := input_rpl_new; rpl_new_arg := input_rpl_new_arg; rpl_free := input_rpl_free; rpl_complete := input_rpl_complete; rpl_marshal := input_rpl_marshal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L595) · [rpc.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0a99ff060da2fda4).

- [`net\event\evrpc_register_rpc`](../../docs/core_catalog/bindings/net.lm2#L12744)

  Low level function for registering an RPC with a server.

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_register_rpc(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L341) · [rpc.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0d9a3d9aa3b672e9).

- [`net\event\evrpc_remove_hook`](../../docs/core_catalog/bindings/net.lm2#L13089)

  removes a previously added hook

  **Result:** 1 on success or 0 on failure

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_remove_hook(vbase := input_vbase; hook_type := input_hook_type; handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [evrpc.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L164) · [rpc.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f0424a84af0bb09d).

- [`net\event\evrpc_request_done`](../../docs/core_catalog/bindings/net.lm2#L9170)

  completes the server response to an rpc request

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_request_done(req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L265) · [rpc.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2b4cd00482f56b6d).

- [`net\event\evrpc_resume_request`](../../docs/core_catalog/bindings/net.lm2#L13157)

  resume a paused request

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_resume_request(vbase := input_vbase; ctx := input_ctx; res := input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L531) · [rpc.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_abc0d62a34f3ec1f).

- [`net\event\evrpc_send_request_generic`](../../docs/core_catalog/bindings/net.lm2#L12881)

  Function for sending a generic RPC request.

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_send_request_generic(pool := input_pool; request := input_request; reply := input_reply; cb := input_cb; cb_arg := input_cb_arg; rpcname := input_rpcname; req_marshal := input_req_marshal; rpl_clear := input_rpl_clear; rpl_unmarshal := input_rpl_unmarshal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L578) · [rpc.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L586)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9acf5d0c583da2a9).

- [`net\event\evrpc_unregister_rpc`](../../docs/core_catalog/bindings/net.lm2#L12793)

  Unregisters an already registered RPC

  **Result:** -1 on error or 0 when successful.

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_unregister_rpc(base := input_base; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L352) · [rpc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f7ace042b9701c90).

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`base` is the RPC server to release; `pool` is the client RPC connection pool to release.

- [`net\event\evrpc_free`](../../docs/core_catalog/bindings/net.lm2#L9135)

  Frees the evrpc base

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_free(base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L303) · [rpc.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_585cd8a103801b75).

- [`net\event\evrpc_pool_free`](../../docs/core_catalog/bindings/net.lm2#L9145)

  frees an rpc connection pool

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_pool_free(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L417) · [rpc.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bbbedc411983d592).

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`req` selects the RPC call whose request/reply is returned. `ctx` selects the hook whose HTTP connection is returned, or the request wrapper whose pool is returned.

- [`net\event\evrpc_get_reply`](../../docs/core_catalog/bindings/net.lm2#L9155)

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_get_reply(req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_24d17f6a1e1a7a52).

- [`net\event\evrpc_get_request`](../../docs/core_catalog/bindings/net.lm2#L9161)

  accessors for request and reply

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_get_request(req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L269) · [rpc.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9fdb7246cbb76adb).

- [`net\event\evrpc_hook_get_connection`](../../docs/core_catalog/bindings/net.lm2#L13491)

  returns the connection object associated with the request

  **Result:** a pointer to the evhttp_connection object or NULL if an error
  occurred

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_hook_get_connection(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L568) · [rpc.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a984b15c8d7cbf8d).

- [`net\event\evrpc_request_get_pool`](../../docs/core_catalog/bindings/net.lm2#L9181)

  accessors for obscure and undocumented functionality

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_request_get_pool(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [evrpc.c:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L1150) · [rpc.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dae3e0961d4f59c2).

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`server` is the HTTP server used to create an RPC server; `base` is the event loop of a new client RPC pool.

- [`net\event\evrpc_init`](../../docs/core_catalog/bindings/net.lm2#L8933)

  Creates a new rpc base from which RPC requests can be received

  **Result:** a newly allocated evrpc_base struct or NULL if an error occurred

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_init(server := input_server)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L294) · [rpc.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b81032c41204fcf).

- [`net\event\evrpc_pool_new`](../../docs/core_catalog/bindings/net.lm2#L8853)

  creates an rpc connection pool

  **Result:** a newly allocated struct evrpc_pool object or NULL if an error
  occurred

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_pool_new(base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L404) · [rpc.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4ff2a7debf22c301).

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `pool`, `timeout_in_secs`, `ctx` | Pool is the client pool; timeout_in_secs sets the request timeout in seconds. Set_pool associates request wrapper ctx with pool. |
| `cb`, `cb_arg` | Cb receives status, request, reply, and cb_arg when the call completes. |

- [`net\event\evrpc_pool_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L12827)

  Sets the timeout in secs after which a request has to complete. The RPC is completely aborted if it does not complete by then. Setting the timeout to 0 means that it never timeouts and can be used to implement callback type RPCs.

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_pool_set_timeout(pool := input_pool; timeout_in_secs := input_timeout_in_secs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L449) · [rpc.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e49265ae8f42a141).

- [`net\event\evrpc_request_set_cb`](../../docs/core_catalog/bindings/net.lm2#L12894)

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_request_set_cb(ctx := input_ctx; cb := input_cb; cb_arg := input_cb_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0ce11ee461b67cb5).

- [`net\event\evrpc_request_set_pool`](../../docs/core_catalog/bindings/net.lm2#L12905)

  **Call shape:**

  ```lm2
  net\event\libevent\evrpc_request_set_pool(ctx := input_ctx; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rpc.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4d6e230c82bc12f).

[All operator groups](../operators.en.md)
