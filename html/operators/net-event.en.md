# Network events

Network events — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net.event`.

An event loop waits for sockets, timers and signals and invokes registered handlers. An event base owns registrations; the application adds events, runs the loop and removes registrations before releasing their data.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Example](../../docs/core_catalog/bindings/help/network_extra_libevent.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9892) | Portable event dispatch and buffered I/O. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9458) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |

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

- [`net.event\evconnlistener_disable`](../../docs/core_catalog/bindings/net.lm2#L15054)

  Stop listening for connections on an evconnlistener.

  **Call shape [`evconnlistener_disable`](../../docs/core_catalog/bindings/net.lm2#L15054):**

  ```lm2
  net.event\libevent\evconnlistener_disable(input_lev)
  ```

  **C implementation:** [listener.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-307)

  Source: [listener.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-163) · [LMX adapter: net.lm2:15048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15048) · [listener.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-167) · [LMX adapter: net.lm2:15048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15048)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9dbdf34711134aa9).

  <a id="reading-method-capi_9dbdf34711134aa9"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evconnlistener_enable`](../../docs/core_catalog/bindings/net.lm2#L15060)

  Re-enable an evconnlistener that has been disabled.

  **Call shape [`evconnlistener_enable`](../../docs/core_catalog/bindings/net.lm2#L15060):**

  ```lm2
  net.event\libevent\evconnlistener_enable(input_lev)
  ```

  <a id="worked-capi_b5d470def06317ef"></a>
  **LMX example · `evconnlistener_enable`**

  Compare the result of `evconnlistener_enable` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net.event\libevent\evconnlistener_enable(lev)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [listener.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-293)

  Source: [listener.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-158) · [LMX adapter: net.lm2:15048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15048) · [listener.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-162) · [LMX adapter: net.lm2:15048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15048)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b5d470def06317ef).

  <a id="reading-method-capi_b5d470def06317ef"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evconnlistener_set_cb`](../../docs/core_catalog/bindings/net.lm2#L12158)

  Change the callback on the listener to cb and its user_data to arg.

  **Call shape [`evconnlistener_set_cb`](../../docs/core_catalog/bindings/net.lm2#L12158):**

  ```lm2
  net.event\libevent\evconnlistener_set_cb(input_lev input_cb input_arg)
  ```

  **C implementation:** [listener.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-370)

  Source: [listener.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-177) · [LMX adapter: net.lm2:12149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12149) · [listener.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-180) · [LMX adapter: net.lm2:12149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12149)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_80573c199290c681).

  <a id="reading-method-capi_80573c199290c681"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evconnlistener_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L12170)

  Set an evconnlistener's error callback.

  **Call shape [`evconnlistener_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L12170):**

  ```lm2
  net.event\libevent\evconnlistener_set_error_cb(input_lev input_errorcb)
  ```

  **C implementation:** [listener.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-385)

  Source: [listener.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-183) · [LMX adapter: net.lm2:12163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12163) · [listener.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-185) · [LMX adapter: net.lm2:12163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12163)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a43d430d05ffdc5e).

  <a id="reading-method-capi_a43d430d05ffdc5e"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`lev` is the listener to release. `sock` is the socket to close or mark close-on-exec.

- [`net.event\evconnlistener_free`](../../docs/core_catalog/bindings/net.lm2#L15079)

  Disable and deallocate an evconnlistener.

  **Call shape [`evconnlistener_free`](../../docs/core_catalog/bindings/net.lm2#L15079):**

  ```lm2
  net.event\libevent\evconnlistener_free(input_lev)
  ```

  **C implementation:** [listener.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-270)

  Source: [listener.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-153) · [LMX adapter: net.lm2:15074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15074) · [listener.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-157) · [LMX adapter: net.lm2:15074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15074)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bd4cc8834e9ca45a).

  <a id="reading-method-capi_bd4cc8834e9ca45a"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evutil_closesocket`](../../docs/core_catalog/bindings/net.lm2#L10113)

  Do the platform-specific call needed to close a socket returned from socket() or accept().

  **Result:** 0 on success (whether the operation is supported or not),
  -1 on failure

  **Call shape [`evutil_closesocket`](../../docs/core_catalog/bindings/net.lm2#L10113):**

  ```lm2
  net.event\libevent\evutil_closesocket(input_sock)
  ```

  <a id="worked-capi_685c0cf74515b762"></a>
  **LMX example · `evutil_closesocket`**

  Check whether `evutil_closesocket` succeeded.

  ```lm2
  int:
      status := net.event\libevent\evutil_closesocket(sock), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [evutil.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-455)

  Source: [util.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-447) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106) · [util.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-455) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_685c0cf74515b762).

  <a id="reading-method-capi_685c0cf74515b762"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\evutil_make_socket_closeonexec`](../../docs/core_catalog/bindings/net.lm2#L10142)

  Do platform-specific operations as needed to close a socket upon a successful execution of one of the exec*() functions.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evutil_make_socket_closeonexec`](../../docs/core_catalog/bindings/net.lm2#L10142):**

  ```lm2
  net.event\libevent\evutil_make_socket_closeonexec(input_sock)
  ```

  **C implementation:** [evutil.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-420)

  Source: [util.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-438) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106) · [util.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-445) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8fb5e6ab3f842be2).

  <a id="reading-method-capi_8fb5e6ab3f842be2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`lev` selects the listener whose event base or socket is queried; `sock` selects the socket whose error code is requested.

- [`net.event\evconnlistener_get_base`](../../docs/core_catalog/bindings/net.lm2#L15070)

  Return an evconnlistener's associated event_base.

  **Call shape [`evconnlistener_get_base`](../../docs/core_catalog/bindings/net.lm2#L15070):**

  ```lm2
  net.event\libevent\evconnlistener_get_base(input_lev)
  ```

  **C implementation:** [listener.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-352)

  Source: [listener.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-169) · [LMX adapter: net.lm2:15064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15064) · [listener.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-171) · [LMX adapter: net.lm2:15064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15064)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7194d1849c432b97).

  <a id="reading-method-capi_7194d1849c432b97"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evconnlistener_get_fd`](../../docs/core_catalog/bindings/net.lm2#L15044)

  Return the socket that an evconnlistner is listening on.

  **Call shape [`evconnlistener_get_fd`](../../docs/core_catalog/bindings/net.lm2#L15044):**

  ```lm2
  net.event\libevent\evconnlistener_get_fd(input_lev)
  ```

  **C implementation:** [listener.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-334)

  Source: [listener.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-173) · [LMX adapter: net.lm2:15038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15038) · [listener.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-175) · [LMX adapter: net.lm2:15038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15038)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ce52c2ea240c76f3).

  <a id="reading-method-capi_ce52c2ea240c76f3"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evutil_socket_geterror`](../../docs/core_catalog/bindings/net.lm2#L10163)

  Return the most recent socket error to occur on sock.

  **Call shape [`evutil_socket_geterror`](../../docs/core_catalog/bindings/net.lm2#L10163):**

  ```lm2
  net.event\libevent\evutil_socket_geterror(input_sock)
  ```

  <a id="worked-capi_6777fe67208c8787"></a>
  **LMX example · `evutil_socket_geterror`**

  Compare the result of `evutil_socket_geterror` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net.event\libevent\evutil_socket_geterror(sock)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [evutil.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-526)

  Source: [util.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-478) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106) · [util.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-480) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6777fe67208c8787).

  <a id="reading-method-capi_6777fe67208c8787"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`base` services the listener; `cb` receives connections and `ptr` user data. New takes an existing `fd`, while new_bind takes `sa` with size `socklen`. `flags` and `backlog` select behavior and the pending-connection queue.

- [`net.event\evconnlistener_new`](../../docs/core_catalog/bindings/net.lm2#L12567)

  Allocate a new evconnlistener object to listen for incoming TCP connections on a given file descriptor.

  **Call shape [`evconnlistener_new`](../../docs/core_catalog/bindings/net.lm2#L12567):**

  ```lm2
  net.event\libevent\evconnlistener_new(input_base input_cb input_ptr input_flags input_backlog input_fd)
  ```

  <a id="worked-capi_73d6553b008a99e0"></a>
  **LMX example · `evconnlistener_new`**

  Save the address returned by `evconnlistener_new` and check it before accessing the data.

  ```lm2
  address :@net.event\libevent\struct_evconnlistener net.event\libevent\evconnlistener_new(base cb ptr flags backlog fd)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [listener.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-157)

  Source: [listener.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-113) · [LMX adapter: net.lm2:12548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12548) · [listener.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-131) · [LMX adapter: net.lm2:12548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12548)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_73d6553b008a99e0).

  <a id="reading-method-capi_73d6553b008a99e0"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evconnlistener_new_bind`](../../docs/core_catalog/bindings/net.lm2#L12592)

  Allocate a new evconnlistener object to listen for incoming TCP connections on a given address.

  **Call shape [`evconnlistener_new_bind`](../../docs/core_catalog/bindings/net.lm2#L12592):**

  ```lm2
  net.event\libevent\evconnlistener_new_bind(input_base input_cb input_ptr input_flags input_backlog input_sa input_socklen)
  ```

  **C implementation:** [listener.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-211)

  Source: [listener.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-134) · [LMX adapter: net.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12572) · [listener.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-150) · [LMX adapter: net.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12572)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_27184447febf8ebe).

  <a id="reading-method-capi_27184447febf8ebe"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `errcode` | Sock is the socket to configure. Errcode is converted to an error message. |
| `d`, `type`, `protocol`, `sv` | Socketpair creates two sockets of domain d, type, and protocol; sv receives both descriptors. |

- [`net.event\evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/bindings/net.lm2#L10120)

  Set ipv6 only bind socket option to make listener work only in ipv6 sockets.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/bindings/net.lm2#L10120):**

  ```lm2
  net.event\libevent\evutil_make_listen_socket_ipv6only(input_sock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  According to RFC3493 and most Linux distributions, default value for the
  sockets is to work in IPv4-mapped mode. In IPv4-mapped mode, it is not possible
  to bind same port from different IPv4 and IPv6 handlers.

  </details>

  **C implementation:** [evutil.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-395)

  Source: [util.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-426) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106) · [util.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-436) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f8e9b44e47313b35).

  <a id="reading-method-capi_f8e9b44e47313b35"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\evutil_make_listen_socket_reuseable`](../../docs/core_catalog/bindings/net.lm2#L10127)

  Do platform-specific operations to make a listener socket reusable.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evutil_make_listen_socket_reuseable`](../../docs/core_catalog/bindings/net.lm2#L10127):**

  ```lm2
  net.event\libevent\evutil_make_listen_socket_reuseable(input_sock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Specifically, we want to make sure that another program will be able
  to bind this address right after we've closed the listener.

  This differs from Windows's interpretation of "reusable", which
  allows multiple listeners to bind the same address at the same time.

  </details>

  **C implementation:** [evutil.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-366)

  Source: [util.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-399) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106) · [util.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-411) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9a64732187328f5b).

  <a id="reading-method-capi_9a64732187328f5b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/bindings/net.lm2#L10134)

  Do platform-specific operations to make a listener port reusable.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/bindings/net.lm2#L10134):**

  ```lm2
  net.event\libevent\evutil_make_listen_socket_reuseable_port(input_sock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Specifically, we want to make sure that multiple programs which also
  set the same socket option will be able to bind, listen at the same time.

  This is a feature available only to Linux 3.9+

  </details>

  **C implementation:** [evutil.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-381)

  Source: [util.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-413) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106) · [util.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-424) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a5bc77ff4ae69835).

  <a id="reading-method-capi_a5bc77ff4ae69835"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\evutil_make_socket_nonblocking`](../../docs/core_catalog/bindings/net.lm2#L10149)

  Do platform-specific operations as needed to make a socket nonblocking.

  **Result:** 0 on success, -1 on failure

  **Call shape [`evutil_make_socket_nonblocking`](../../docs/core_catalog/bindings/net.lm2#L10149):**

  ```lm2
  net.event\libevent\evutil_make_socket_nonblocking(input_sock)
  ```

  <a id="worked-capi_43587dccae11997f"></a>
  **LMX example · `evutil_make_socket_nonblocking`**

  Check whether `evutil_make_socket_nonblocking` succeeded.

  ```lm2
  int:
      status := net.event\libevent\evutil_make_socket_nonblocking(sock)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [evutil.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-319)

  Source: [util.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-391) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106) · [util.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-397) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_43587dccae11997f).

  <a id="reading-method-capi_43587dccae11997f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/bindings/net.lm2#L10157)

  Do platform-specific operations, if possible, to make a tcp listener socket defer accept()s until there is data to read.

  **Result:** 0 on success (whether the operation is supported or not),
  -1 on failure

  **Call shape [`evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/bindings/net.lm2#L10157):**

  ```lm2
  net.event\libevent\evutil_make_tcp_listen_socket_deferred(input_sock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Not all platforms support this.  You don't want to do this for every
  listener socket: only the ones that implement a protocol where the
  client transmits before the server needs to respond.

  </details>

  **C implementation:** [evutil.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-406)

  Source: [util.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-458) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106) · [util.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-470) · [LMX adapter: net.lm2:10106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10106)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3cad4869ac051a72).

  <a id="reading-method-capi_3cad4869ac051a72"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\evutil_socket_error_to_string`](../../docs/core_catalog/bindings/net.lm2#L10206)

  Convert a socket error to a string.

  **Call shape [`evutil_socket_error_to_string`](../../docs/core_catalog/bindings/net.lm2#L10206):**

  ```lm2
  net.event\libevent\evutil_socket_error_to_string(input_errcode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Equivalent to strerror, but for windows socket errors.

  </details>

  **C implementation:** [evutil.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1758)

  Source: [evutil.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1756) · [util.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-481) · [LMX adapter: net.lm2:10200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10200)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_104a259a0f8c50d3).

  <a id="reading-method-capi_104a259a0f8c50d3"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.event\evutil_socketpair`](../../docs/core_catalog/bindings/net.lm2#L10615)

  Create two new sockets that are connected to each other.

  **Call shape [`evutil_socketpair`](../../docs/core_catalog/bindings/net.lm2#L10615):**

  ```lm2
  net.event\libevent\evutil_socketpair(input_d input_type input_protocol input_sv)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On Unix, this simply calls socketpair().  On Windows, it uses the
  loopback network interface on 127.0.0.1, and only
  AF_INET,SOCK_STREAM are supported.

  (This may fail on some Windows hosts where firewall software has cleverly
  decided to keep 127.0.0.1 from talking to itself.)

  Parameters and return values are as for socketpair()

  </details>

  **C implementation:** [evutil.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-203)

  Source: [util.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-378) · [LMX adapter: net.lm2:10605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10605) · [util.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-390) · [LMX adapter: net.lm2:10605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10605)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0bf5b85169b3abda).

  <a id="reading-method-capi_0bf5b85169b3abda"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

<a id="purpose-timers"></a>
## Timers and timeouts

A timeout determines the next handler invocation or the completion of a pending operation.

| Arguments | Purpose and use |
| --- | --- |
| `f`, `s`, `for_read` | APR waits for file f or socket s readiness; for_read selects reading or writing. |
| `base`, `duration`, `ev`, `timer`, `tp` | Base is the event loop. Duration supplies a common timeout as timeval; ev selects the timer to remove. Gettime writes monotonic time into tp using base or timer. |
| `evbuf`, `tag`, `tv`, `need_tag`, `ptv` | Marshal appends tv to evbuf under tag; unmarshal expects need_tag and writes the time value into ptv. |

- [`net.event\wait_for_io_or_timeout`](../../docs/core_catalog/bindings/net.lm2#L9594)

  Wait for IO to occur or timeout.

  **Result:** APR_TIMEUP if we run out of time.

  **Call shape [`apr_wait_for_io_or_timeout`](../../docs/core_catalog/bindings/net.lm2#L9594):**

  ```lm2
  net.event\apr\wait_for_io_or_timeout(input_f input_s input_for_read)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The only case where we don't use wait_for_io_or_timeout is on
  pre-BONE BeOS, so this check should be sufficient and simpler

  </details>

  **C implementation — source variants:** [waitio.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fsupport%2Funix%2Fwaitio.c&lang=en#line-39) · [waitio.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fsupport%2Funix%2Fwaitio.c&lang=en#line-68)

  Source: [waitio.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fsupport%2Funix%2Fwaitio.c&lang=en#line-23) · [apr_support.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_support.h&lang=en#line-39) · [LMX adapter: net.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9582)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7394fa4c6174db2f).

  <a id="reading-method-capi_7394fa4c6174db2f"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`net.event\base_init_common_timeout`](../../docs/core_catalog/bindings/net.lm2#L12843)

  Prepare an event_base to use a large number of timeouts with the same duration.

  **Call shape [`event_base_init_common_timeout`](../../docs/core_catalog/bindings/net.lm2#L12843):**

  ```lm2
  net.event\libevent\base_init_common_timeout(input_base input_duration)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Libevent's default scheduling algorithm is optimized for having a large
  number of timeouts with their durations more or less randomly
  distributed.  But if you have a large number of timeouts that all have
  the same duration (for example, if you have a large number of
  connections that all have a 10-second timeout), then you can improve
  Libevent's performance by telling Libevent about it.

  To do this, call this function with the common duration.  It will return a
  pointer to a different, opaque timeout value.  (Don't depend on its actual
  contents!)  When you use this timeout value in event_add(), Libevent will
  schedule the event more efficiently.

  (This optimization probably will not be worthwhile until you have thousands
  or tens of thousands of events with the same timeout.)

  </details>

  **C implementation:** [event.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1501)

  Source: [event.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1492) · [LMX adapter: net.lm2:12835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12835) · [event.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1512) · [LMX adapter: net.lm2:12835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12835)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4fef9bfbb6a0040c).

  <a id="reading-method-capi_4fef9bfbb6a0040c"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L12949)

  Query the current monotonic time from a the timer for a struct event_base.

  **Call shape [`event_gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L12949):**

  ```lm2
  net.event\libevent\gettime_monotonic(input_base input_tp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the monotonic time for this event_base' timer

  </details>

  **C implementation:** [event.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1090)

  Source: [event.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1088) · [event.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-399) · [LMX adapter: net.lm2:12941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12941)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eee68f0be5c6c451).

  <a id="reading-method-capi_eee68f0be5c6c451"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\remove_timer`](../../docs/core_catalog/bindings/net.lm2#L15217)

  Remove a timer from a pending event without removing the event itself.

  **Result:** 0 on success, or -1 if an error occurred.

  **Call shape [`event_remove_timer`](../../docs/core_catalog/bindings/net.lm2#L15217):**

  ```lm2
  net.event\libevent\remove_timer(input_ev)
  ```

  <a id="worked-capi_49cb31e91471149a"></a>
  **LMX example · `event_remove_timer`**

  Check whether `remove_timer` succeeded.

  ```lm2
  int:
      status := net.event\libevent\remove_timer(ev), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  If the event has a scheduled timeout, this function unschedules it but
  leaves the event otherwise pending.

  </details>

  **C implementation:** [event.c:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2588)

  Source: [event.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1235) · [LMX adapter: net.lm2:15196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15196) · [event.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1245) · [LMX adapter: net.lm2:15196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15196)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_49cb31e91471149a).

  <a id="reading-method-capi_49cb31e91471149a"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evtag_marshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L11647)

  **Call shape [`evtag_marshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L11647):**

  ```lm2
  net.event\libevent\evtag_marshal_timeval(input_evbuf input_tag input_tv)
  ```

  **C implementation:** [event_tagging.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-312)

  Source: [tag.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-110) · [LMX adapter: net.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11639)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4f43af7f4265b792).

  <a id="reading-method-capi_4f43af7f4265b792"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evtag_unmarshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L11635)

  **Call shape [`evtag_unmarshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L11635):**

  ```lm2
  net.event\libevent\evtag_unmarshal_timeval(input_evbuf input_need_tag input_ptv)
  ```

  **C implementation:** [event_tagging.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-585)

  Source: [tag.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-141) · [LMX adapter: net.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11626)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3cc3bd78dc3dd428).

  <a id="reading-method-capi_3cc3bd78dc3dd428"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evutil_gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L14107)

  Query the current monotonic time from a struct evutil_monotonic_timer previously configured with evutil_configure_monotonic_time(). Monotonic time is guaranteed never to run in reverse, but is not necessarily epoch- based, or relative to any other definite point. Use it to make reliable measurements of elapsed time between events even when the system time may be changed.

  **Call shape [`evutil_gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L14107):**

  ```lm2
  net.event\libevent\evutil_gettime_monotonic(input_timer input_tp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is not safe to use this funtion on the same timer from multiple
  threads.

  Query the current monotonic time

  </details>

  **C implementation:** [evutil_time.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-289)

  Source: [evutil_time.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-285) · [util.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-364) · [LMX adapter: net.lm2:14095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14095)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8096affd41de0e9).

  <a id="reading-method-capi_c8096affd41de0e9"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evutil_monotonic_timer_free`](../../docs/core_catalog/bindings/net.lm2#L15665)

  Free a struct evutil_monotonic_timer that was allocated using evutil_monotonic_timer_new().

  **Call shape [`evutil_monotonic_timer_free`](../../docs/core_catalog/bindings/net.lm2#L15665):**

  ```lm2
  net.event\libevent\evutil_monotonic_timer_free(input_timer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free a struct evutil_monotonic_timer

  </details>

  **C implementation:** [evutil_time.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-268)

  Source: [evutil_time.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-264) · [util.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-351) · [LMX adapter: net.lm2:15659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15659)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6a2a7b1ac1a381df).

  <a id="reading-method-capi_6a2a7b1ac1a381df"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evutil_monotonic_timer_new`](../../docs/core_catalog/bindings/net.lm2#L14340)

  Allocate a new struct evutil_monotonic_timer for use with the evutil_configure_monotonic_time() and evutil_gettime_monotonic() functions. You must configure the timer with evutil_configure_monotonic_time() before using it.

  **Call shape [`evutil_monotonic_timer_new`](../../docs/core_catalog/bindings/net.lm2#L14340):**

  ```lm2
  net.event\libevent\evutil_monotonic_timer_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocate a new struct evutil_monotonic_timer

  </details>

  **C implementation:** [evutil_time.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-251)

  Source: [evutil_time.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-247) · [util.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-343) · [LMX adapter: net.lm2:14332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14332)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_398bde009c88750d).

  <a id="reading-method-capi_398bde009c88750d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

<a id="purpose-signals"></a>
## Signals

Registration connects a system signal with handling inside the event loop.

`base` is the event loop; `sig` is the signal number whose registered events are to be activated.

- [`net.event\base_active_by_signal`](../../docs/core_catalog/bindings/net.lm2#L12756)

  Activates all pending signals with a given signal number

  **Call shape [`event_base_active_by_signal`](../../docs/core_catalog/bindings/net.lm2#L12756):**

  ```lm2
  net.event\libevent\base_active_by_signal(input_base input_sig)
  ```

  <a id="worked-capi_62734ad1bcca81ce"></a>
  **LMX example · `event_base_active_by_signal`**

  Count calls to `base_active_by_signal` while processing the next item.

  ```lm2
  if: hasItem
      net.event\libevent\base_active_by_signal(base sig)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  This function activates pending events only.  Events which have not been
  added will not become active.

  </details>

  **C implementation:** [event.c:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3876)

  Source: [event.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1575) · [LMX adapter: net.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12749) · [event.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1585) · [LMX adapter: net.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12749)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_62734ad1bcca81ce).

  <a id="reading-method-capi_62734ad1bcca81ce"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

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

- [`net.event\evrpc_add_hook`](../../docs/core_catalog/bindings/net.lm2#L10668)

  adds a processing hook to either an rpc base or rpc pool

  **Result:** a handle to the hook so it can be removed later

  **Call shape [`evrpc_add_hook`](../../docs/core_catalog/bindings/net.lm2#L10668):**

  ```lm2
  net.event\libevent\evrpc_add_hook(input_vbase input_hook_type input_cb input_cb_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a hook returns TERMINATE, the processing is aborted. On CONTINUE,
  the request is immediately processed after the hook returns.  If the
  hook returns PAUSE, request processing stops until evrpc_resume_request()
  has been called.

  The add functions return handles that can be used for removing hooks.

  see: evrpc_remove_hook()

  </details>

  **C implementation:** [evrpc.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-120)

  Source: [rpc.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-496) · [LMX adapter: net.lm2:10654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10654) · [rpc.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-513) · [LMX adapter: net.lm2:10654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10654)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9d054cbf265d8a77).

  <a id="reading-method-capi_9d054cbf265d8a77"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_hook_add_meta`](../../docs/core_catalog/bindings/net.lm2#L10631)

  adds meta data to request

  **Call shape [`evrpc_hook_add_meta`](../../docs/core_catalog/bindings/net.lm2#L10631):**

  ```lm2
  net.event\libevent\evrpc_hook_add_meta(input_ctx input_key input_data input_data_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  evrpc_hook_add_meta() allows hooks to add meta data to a request. for
  a client request, the meta data can be inserted by an outgoing request hook
  and retrieved by the incoming request hook.

  Adds meta data

  </details>

  **C implementation:** [evrpc.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1029)

  Source: [evrpc.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1027) · [rpc.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-539) · [LMX adapter: net.lm2:10620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10620)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_10bb1a18e32c800a).

  <a id="reading-method-capi_10bb1a18e32c800a"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_hook_find_meta`](../../docs/core_catalog/bindings/net.lm2#L10649)

  retrieves meta data previously associated

  **Result:** 0 on success or -1 on failure

  **Call shape [`evrpc_hook_find_meta`](../../docs/core_catalog/bindings/net.lm2#L10649):**

  ```lm2
  net.event\libevent\evrpc_hook_find_meta(input_ctx input_key input_data input_data_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  evrpc_hook_find_meta() can be used to retrieve meta data associated to a
  request by a previous hook.

  </details>

  **C implementation:** [evrpc.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1052)

  Source: [rpc.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-554) · [LMX adapter: net.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10636) · [rpc.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-565) · [LMX adapter: net.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10636)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1f31252cafc16a73).

  <a id="reading-method-capi_1f31252cafc16a73"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_make_request`](../../docs/core_catalog/bindings/net.lm2#L15633)

  Makes an RPC request based on the provided context.

  **Result:** 0 on success, -1 otherwise.

  **Call shape [`evrpc_make_request`](../../docs/core_catalog/bindings/net.lm2#L15633):**

  ```lm2
  net.event\libevent\evrpc_make_request(input_ctx)
  ```

  <a id="worked-capi_966dce0f7cbcc8fa"></a>
  **LMX example · `evrpc_make_request`**

  Check whether `evrpc_make_request` succeeded.

  ```lm2
  int:
      status := net.event\libevent\evrpc_make_request(ctx), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  This is a low-level function and should not be used directly
  unless a custom context object is provided.  Use EVRPC_MAKE_REQUEST()
  instead.

  see: EVRPC_MAKE_REQUEST(), EVRPC_MAKE_CTX()

  </details>

  **C implementation:** [evrpc.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-800)

  Source: [rpc.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-390) · [LMX adapter: net.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15626) · [rpc.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-402) · [LMX adapter: net.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15626)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_966dce0f7cbcc8fa).

  <a id="reading-method-capi_966dce0f7cbcc8fa"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_make_request_ctx`](../../docs/core_catalog/bindings/net.lm2#L14001)

  use EVRPC_GENERATE instead

  **Call shape [`evrpc_make_request_ctx`](../../docs/core_catalog/bindings/net.lm2#L14001):**

  ```lm2
  net.event\libevent\evrpc_make_request_ctx(input_pool input_request input_reply input_rpcname input_req_marshal input_rpl_clear input_rpl_unmarshal input_cb input_cbarg)
  ```

  **C implementation:** [evrpc.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-823)

  Source: [rpc.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-194) · [LMX adapter: net.lm2:13977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13977) · [rpc.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-196) · [LMX adapter: net.lm2:13977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13977)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_74bfa353d112b583).

  <a id="reading-method-capi_74bfa353d112b583"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_pool_add_connection`](../../docs/core_catalog/bindings/net.lm2#L14042)

  Adds a connection over which rpc can be dispatched to the pool.

  **Call shape [`evrpc_pool_add_connection`](../../docs/core_catalog/bindings/net.lm2#L14042):**

  ```lm2
  net.event\libevent\evrpc_pool_add_connection(input_pool input_evcon)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The connection object must have been newly created.

  Add a connection to the RPC pool.   A request scheduled on the pool
  may use any available connection.

  </details>

  **C implementation:** [evrpc.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-580)

  Source: [evrpc.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-574) · [rpc.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-425) · [LMX adapter: net.lm2:14035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14035)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7e3d8ed5f2a1b849).

  <a id="reading-method-capi_7e3d8ed5f2a1b849"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_pool_remove_connection`](../../docs/core_catalog/bindings/net.lm2#L14049)

  Removes a connection from the pool.

  **Call shape [`evrpc_pool_remove_connection`](../../docs/core_catalog/bindings/net.lm2#L14049):**

  ```lm2
  net.event\libevent\evrpc_pool_remove_connection(input_pool input_evcon)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The connection object must have been newly created.

  </details>

  **C implementation:** [evrpc.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-613)

  Source: [rpc.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-437) · [LMX adapter: net.lm2:14035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14035) · [rpc.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-446) · [LMX adapter: net.lm2:14035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14035)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b49e1c150cf6c452).

  <a id="reading-method-capi_b49e1c150cf6c452"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_register_generic`](../../docs/core_catalog/bindings/net.lm2#L13938)

  Function for registering a generic RPC with the RPC base.

  **Call shape [`evrpc_register_generic`](../../docs/core_catalog/bindings/net.lm2#L13938):**

  ```lm2
  net.event\libevent\evrpc_register_generic(input_base input_name input_callback input_cbarg input_req_new input_req_new_arg input_req_free input_req_unmarshal input_rpl_new input_rpl_new_arg input_rpl_free input_rpl_complete input_rpl_marshal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Do not call this function directly, use EVRPC_REGISTER() instead.

  see: EVRPC_REGISTER()

  </details>

  **C implementation:** [evrpc.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1132)

  Source: [rpc.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-595) · [LMX adapter: net.lm2:13904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13904) · [rpc.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-603) · [LMX adapter: net.lm2:13904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13904)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0a99ff060da2fda4).

  <a id="reading-method-capi_0a99ff060da2fda4"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_register_rpc`](../../docs/core_catalog/bindings/net.lm2#L13957)

  Low level function for registering an RPC with a server.

  **Call shape [`evrpc_register_rpc`](../../docs/core_catalog/bindings/net.lm2#L13957):**

  ```lm2
  net.event\libevent\evrpc_register_rpc(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use EVRPC_REGISTER() instead.

  see: EVRPC_REGISTER()

  </details>

  **C implementation:** [evrpc.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-228)

  Source: [rpc.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-341) · [LMX adapter: net.lm2:13943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13943) · [rpc.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-349) · [LMX adapter: net.lm2:13943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13943)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0d9a3d9aa3b672e9).

  <a id="reading-method-capi_0d9a3d9aa3b672e9"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_remove_hook`](../../docs/core_catalog/bindings/net.lm2#L10684)

  removes a previously added hook

  **Result:** 1 on success or 0 on failure

  **Call shape [`evrpc_remove_hook`](../../docs/core_catalog/bindings/net.lm2#L10684):**

  ```lm2
  net.event\libevent\evrpc_remove_hook(input_vbase input_hook_type input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  remove the hook specified by the handle

  see: evrpc_add_hook()

  </details>

  **C implementation:** [evrpc.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-169)

  Source: [evrpc.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-164) · [rpc.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-518) · [LMX adapter: net.lm2:10673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10673)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f0424a84af0bb09d).

  <a id="reading-method-capi_f0424a84af0bb09d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_request_done`](../../docs/core_catalog/bindings/net.lm2#L15621)

  completes the server response to an rpc request

  **Call shape [`evrpc_request_done`](../../docs/core_catalog/bindings/net.lm2#L15621):**

  ```lm2
  net.event\libevent\evrpc_request_done(input_req)
  ```

  **C implementation:** [evrpc.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-404)

  Source: [rpc.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-265) · [LMX adapter: net.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15616) · [rpc.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-267) · [LMX adapter: net.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15616)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2b4cd00482f56b6d).

  <a id="reading-method-capi_2b4cd00482f56b6d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_resume_request`](../../docs/core_catalog/bindings/net.lm2#L10698)

  resume a paused request

  **Call shape [`evrpc_resume_request`](../../docs/core_catalog/bindings/net.lm2#L10698):**

  ```lm2
  net.event\libevent\evrpc_resume_request(input_vbase input_ctx input_res)
  ```

  **C implementation:** [evrpc.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-779)

  Source: [rpc.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-531) · [LMX adapter: net.lm2:10689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10689) · [rpc.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-537) · [LMX adapter: net.lm2:10689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10689)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_abc0d62a34f3ec1f).

  <a id="reading-method-capi_abc0d62a34f3ec1f"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_send_request_generic`](../../docs/core_catalog/bindings/net.lm2#L14030)

  Function for sending a generic RPC request.

  **Call shape [`evrpc_send_request_generic`](../../docs/core_catalog/bindings/net.lm2#L14030):**

  ```lm2
  net.event\libevent\evrpc_send_request_generic(input_pool input_request input_reply input_cb input_cb_arg input_rpcname input_req_marshal input_rpl_clear input_rpl_unmarshal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Do not call this function directly, use EVRPC_MAKE_REQUEST() instead.

  see: EVRPC_MAKE_REQUEST()

  </details>

  **C implementation:** [evrpc.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1079)

  Source: [rpc.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-578) · [LMX adapter: net.lm2:14006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14006) · [rpc.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-586) · [LMX adapter: net.lm2:14006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14006)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9acf5d0c583da2a9).

  <a id="reading-method-capi_9acf5d0c583da2a9"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_unregister_rpc`](../../docs/core_catalog/bindings/net.lm2#L13899)

  Unregisters an already registered RPC

  **Result:** -1 on error or 0 when successful.

  **Call shape [`evrpc_unregister_rpc`](../../docs/core_catalog/bindings/net.lm2#L13899):**

  ```lm2
  net.event\libevent\evrpc_unregister_rpc(input_base input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: EVRPC_REGISTER()

  </details>

  **C implementation:** [evrpc.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-250)

  Source: [rpc.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-352) · [LMX adapter: net.lm2:13890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13890) · [rpc.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-363) · [LMX adapter: net.lm2:13890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13890)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f7ace042b9701c90).

  <a id="reading-method-capi_f7ace042b9701c90"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`base` is the RPC server to release; `pool` is the client RPC connection pool to release.

- [`net.event\evrpc_free`](../../docs/core_catalog/bindings/net.lm2#L15586)

  Frees the evrpc base

  **Call shape [`evrpc_free`](../../docs/core_catalog/bindings/net.lm2#L15586):**

  ```lm2
  net.event\libevent\evrpc_free(input_base)
  ```

  <a id="worked-capi_585cd8a103801b75"></a>
  **LMX example · `evrpc_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net.event\libevent\evrpc_free(base)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `evrpc_free`.

  <details>
  <summary>Details from the library documentation</summary>

  For now, you are responsible for making sure that no rpcs are ongoing.

  see: evrpc_init

  </details>

  **C implementation:** [evrpc.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-93)

  Source: [rpc.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-303) · [LMX adapter: net.lm2:15581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15581) · [rpc.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-312) · [LMX adapter: net.lm2:15581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15581)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_585cd8a103801b75).

  <a id="reading-method-capi_585cd8a103801b75"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_pool_free`](../../docs/core_catalog/bindings/net.lm2#L15596)

  frees an rpc connection pool

  **Call shape [`evrpc_pool_free`](../../docs/core_catalog/bindings/net.lm2#L15596):**

  ```lm2
  net.event\libevent\evrpc_pool_free(input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evrpc_pool_new()

  </details>

  **C implementation:** [evrpc.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-538)

  Source: [rpc.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-417) · [LMX adapter: net.lm2:15591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15591) · [rpc.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-423) · [LMX adapter: net.lm2:15591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15591)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_bbbedc411983d592).

  <a id="reading-method-capi_bbbedc411983d592"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`req` selects the RPC call whose request/reply is returned. `ctx` selects the hook whose HTTP connection is returned, or the request wrapper whose pool is returned.

- [`net.event\evrpc_get_reply`](../../docs/core_catalog/bindings/net.lm2#L15606)

  **Call shape [`evrpc_get_reply`](../../docs/core_catalog/bindings/net.lm2#L15606):**

  ```lm2
  net.event\libevent\evrpc_get_reply(input_req)
  ```

  **C implementation:** [evrpc.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-468)

  Source: [rpc.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-273) · [LMX adapter: net.lm2:15601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15601)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_24d17f6a1e1a7a52).

  <a id="reading-method-capi_24d17f6a1e1a7a52"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_get_request`](../../docs/core_catalog/bindings/net.lm2#L15612)

  accessors for request and reply

  **Call shape [`evrpc_get_request`](../../docs/core_catalog/bindings/net.lm2#L15612):**

  ```lm2
  net.event\libevent\evrpc_get_request(input_req)
  ```

  **C implementation:** [evrpc.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-462)

  Source: [rpc.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-269) · [LMX adapter: net.lm2:15601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15601) · [rpc.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-271) · [LMX adapter: net.lm2:15601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15601)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9fdb7246cbb76adb).

  <a id="reading-method-capi_9fdb7246cbb76adb"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_hook_get_connection`](../../docs/core_catalog/bindings/net.lm2#L14403)

  returns the connection object associated with the request

  **Result:** a pointer to the evhttp_connection object or NULL if an error
  occurred

  **Call shape [`evrpc_hook_get_connection`](../../docs/core_catalog/bindings/net.lm2#L14403):**

  ```lm2
  net.event\libevent\evrpc_hook_get_connection(input_ctx)
  ```

  <a id="worked-capi_a984b15c8d7cbf8d"></a>
  **LMX example · `evrpc_hook_get_connection`**

  Save the address returned by `evrpc_hook_get_connection` and check it before accessing the data.

  ```lm2
  address :@net.event\libevent\struct_evhttp_connection net.event\libevent\evrpc_hook_get_connection(ctx)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [evrpc.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1072)

  Source: [rpc.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-568) · [LMX adapter: net.lm2:14396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14396) · [rpc.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-576) · [LMX adapter: net.lm2:14396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14396)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a984b15c8d7cbf8d).

  <a id="reading-method-capi_a984b15c8d7cbf8d"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_request_get_pool`](../../docs/core_catalog/bindings/net.lm2#L15644)

  accessors for obscure and undocumented functionality

  **Call shape [`evrpc_request_get_pool`](../../docs/core_catalog/bindings/net.lm2#L15644):**

  ```lm2
  net.event\libevent\evrpc_request_get_pool(input_ctx)
  ```

  **C implementation:** [evrpc.c:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1152)

  Source: [evrpc.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1150) · [rpc.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-611) · [LMX adapter: net.lm2:15637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15637)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_dae3e0961d4f59c2).

  <a id="reading-method-capi_dae3e0961d4f59c2"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`server` is the HTTP server used to create an RPC server; `base` is the event loop of a new client RPC pool.

- [`net.event\evrpc_init`](../../docs/core_catalog/bindings/net.lm2#L15384)

  Creates a new rpc base from which RPC requests can be received

  **Result:** a newly allocated evrpc_base struct or NULL if an error occurred

  **Call shape [`evrpc_init`](../../docs/core_catalog/bindings/net.lm2#L15384):**

  ```lm2
  net.event\libevent\evrpc_init(input_server)
  ```

  <a id="worked-capi_6b81032c41204fcf"></a>
  **LMX example · `evrpc_init`**

  Save the address returned by `evrpc_init` and check it before accessing the data.

  ```lm2
  address :@net.event\libevent\struct_evrpc_base net.event\libevent\evrpc_init(server)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  see: evrpc_free()

  </details>

  **C implementation:** [evrpc.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-72)

  Source: [rpc.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-294) · [LMX adapter: net.lm2:15377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15377) · [rpc.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-301) · [LMX adapter: net.lm2:15377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15377)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b81032c41204fcf).

  <a id="reading-method-capi_6b81032c41204fcf"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_pool_new`](../../docs/core_catalog/bindings/net.lm2#L15330)

  creates an rpc connection pool

  **Result:** a newly allocated struct evrpc_pool object or NULL if an error
  occurred

  **Call shape [`evrpc_pool_new`](../../docs/core_catalog/bindings/net.lm2#L15330):**

  ```lm2
  net.event\libevent\evrpc_pool_new(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  a pool has a number of connections associated with it.
  rpc requests are always made via a pool.

  see: evrpc_pool_free()

  </details>

  **C implementation:** [evrpc.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-508)

  Source: [rpc.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-404) · [LMX adapter: net.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15322) · [rpc.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-416) · [LMX adapter: net.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15322)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4ff2a7debf22c301).

  <a id="reading-method-capi_4ff2a7debf22c301"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `pool`, `timeout_in_secs`, `ctx` | Pool is the client pool; timeout_in_secs sets the request timeout in seconds. Set_pool associates request wrapper ctx with pool. |
| `cb`, `cb_arg` | Cb receives status, request, reply, and cb_arg when the call completes. |

- [`net.event\evrpc_pool_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L13972)

  Sets the timeout in secs after which a request has to complete. The RPC is completely aborted if it does not complete by then. Setting the timeout to 0 means that it never timeouts and can be used to implement callback type RPCs.

  **Call shape [`evrpc_pool_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L13972):**

  ```lm2
  net.event\libevent\evrpc_pool_set_timeout(input_pool input_timeout_in_secs)
  ```

  <a id="worked-capi_e49265ae8f42a141"></a>
  **LMX example · `evrpc_pool_set_timeout`**

  Call `evrpc_pool_set_timeout` only after a settings change.

  ```lm2
  if: settingsChanged
      net.event\libevent\evrpc_pool_set_timeout(pool timeout_in_secs)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  Any connection already in the pool will be updated with the new
  timeout.  Connections added to the pool after set_timeout has be
  called receive the pool timeout only if no timeout has been set
  for the connection itself.

  </details>

  **C implementation:** [evrpc.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-620)

  Source: [rpc.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-449) · [LMX adapter: net.lm2:13962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13962) · [rpc.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-465) · [LMX adapter: net.lm2:13962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13962)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e49265ae8f42a141).

  <a id="reading-method-capi_e49265ae8f42a141"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_request_set_cb`](../../docs/core_catalog/bindings/net.lm2#L14064)

  **Call shape [`evrpc_request_set_cb`](../../docs/core_catalog/bindings/net.lm2#L14064):**

  ```lm2
  net.event\libevent\evrpc_request_set_cb(input_ctx input_cb input_cb_arg)
  ```

  **C implementation:** [evrpc.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1165)

  Source: [rpc.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-618) · [LMX adapter: net.lm2:14054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14054)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0ce11ee461b67cb5).

  <a id="reading-method-capi_0ce11ee461b67cb5"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.event\evrpc_request_set_pool`](../../docs/core_catalog/bindings/net.lm2#L14076)

  **Call shape [`evrpc_request_set_pool`](../../docs/core_catalog/bindings/net.lm2#L14076):**

  ```lm2
  net.event\libevent\evrpc_request_set_pool(input_ctx input_pool)
  ```

  **C implementation:** [evrpc.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1158)

  Source: [rpc.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-615) · [LMX adapter: net.lm2:14069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14069)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4d6e230c82bc12f).

  <a id="reading-method-capi_b4d6e230c82bc12f"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

[All operator groups](../operators.en.md)
