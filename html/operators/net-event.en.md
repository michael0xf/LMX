# Network events

Network events — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

An event loop waits for sockets, timers and signals and invokes registered handlers. An event base owns registrations; the application adds events, runs the loop and removes registrations before releasing their data.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L12006) | Portable event dispatch and buffered I/O. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L11620) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |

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

- [`net\event\evconnlistener_disable`](../../docs/core_catalog/bindings/net.lm2#L21077) — Stop listening for connections on an evconnlistener.
- [`net\event\evconnlistener_enable`](../../docs/core_catalog/bindings/net.lm2#L21078) — Re-enable an evconnlistener that has been disabled.
- [`net\event\evconnlistener_set_cb`](../../docs/core_catalog/bindings/net.lm2#L21084) — Change the callback on the listener to cb and its user_data to arg.
- [`net\event\evconnlistener_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L21085) — Set an evconnlistener's error callback.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`lev` is the listener to release. `sock` is the socket to close or mark close-on-exec.

- [`net\event\evconnlistener_free`](../../docs/core_catalog/bindings/net.lm2#L21079) — Disable and deallocate an evconnlistener.
- [`net\event\evutil_closesocket`](../../docs/core_catalog/bindings/net.lm2#L21306) — Do the platform-specific call needed to close a socket returned from socket() or accept().
- [`net\event\evutil_make_socket_closeonexec`](../../docs/core_catalog/bindings/net.lm2#L21320) — Do platform-specific operations as needed to close a socket upon a successful execution of one of the exec*() functions.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`lev` selects the listener whose event base or socket is queried; `sock` selects the socket whose error code is requested.

- [`net\event\evconnlistener_get_base`](../../docs/core_catalog/bindings/net.lm2#L21080)
- [`net\event\evconnlistener_get_fd`](../../docs/core_catalog/bindings/net.lm2#L21081)
- [`net\event\evutil_socket_geterror`](../../docs/core_catalog/bindings/net.lm2#L21333)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`base` services the listener; `cb` receives connections and `ptr` user data. New takes an existing `fd`, while new_bind takes `sa` with size `socklen`. `flags` and `backlog` select behavior and the pending-connection queue.

- [`net\event\evconnlistener_new`](../../docs/core_catalog/bindings/net.lm2#L21082) — Allocate a new evconnlistener object to listen for incoming TCP connections on a given file descriptor.
- [`net\event\evconnlistener_new_bind`](../../docs/core_catalog/bindings/net.lm2#L21083) — Allocate a new evconnlistener object to listen for incoming TCP connections on a given address.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `errcode` | Sock is the socket to configure. Errcode is converted to an error message. |
| `d`, `type`, `protocol`, `sv` | Socketpair creates two sockets of domain d, type, and protocol; sv receives both descriptors. |

- [`net\event\evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/bindings/net.lm2#L21317) — Set ipv6 only bind socket option to make listener work only in ipv6 sockets.
- [`net\event\evutil_make_listen_socket_reuseable`](../../docs/core_catalog/bindings/net.lm2#L21318) — Do platform-specific operations to make a listener socket reusable.
- [`net\event\evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/bindings/net.lm2#L21319) — Do platform-specific operations to make a listener port reusable.
- [`net\event\evutil_make_socket_nonblocking`](../../docs/core_catalog/bindings/net.lm2#L21321) — Do platform-specific operations as needed to make a socket nonblocking.
- [`net\event\evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/bindings/net.lm2#L21322) — Do platform-specific operations, if possible, to make a tcp listener socket defer accept()s until there is data to read.
- [`net\event\evutil_socket_error_to_string`](../../docs/core_catalog/bindings/net.lm2#L21332) — Convert a socket error to a string.
- [`net\event\evutil_socketpair`](../../docs/core_catalog/bindings/net.lm2#L21334) — Create two new sockets that are connected to each other.

<a id="purpose-timers"></a>
## Timers and timeouts

A timeout determines the next handler invocation or the completion of a pending operation.

| Arguments | Purpose and use |
| --- | --- |
| `f`, `s`, `for_read` | APR waits for file f or socket s readiness; for_read selects reading or writing. |
| `base`, `duration`, `ev`, `timer`, `tp` | Base is the event loop. Duration supplies a common timeout as timeval; ev selects the timer to remove. Gettime writes monotonic time into tp using base or timer. |
| `evbuf`, `tag`, `tv`, `need_tag`, `ptv` | Marshal appends tv to evbuf under tag; unmarshal expects need_tag and writes the time value into ptv. |

- [`net\event\wait_for_io_or_timeout`](../../docs/core_catalog/bindings/net.lm2#L21388) — Wait for IO to occur or timeout.
- [`net\event\base_init_common_timeout`](../../docs/core_catalog/bindings/net.lm2#L20929) — Prepare an event_base to use a large number of timeouts with the same duration.
- [`net\event\gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L21352) — Query the current monotonic time from a the timer for a struct event_base.
- [`net\event\remove_timer`](../../docs/core_catalog/bindings/net.lm2#L21382) — Remove a timer from a pending event without removing the event itself.
- [`net\event\evtag_marshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L21285)
- [`net\event\evtag_unmarshal_timeval`](../../docs/core_catalog/bindings/net.lm2#L21295)
- [`net\event\evutil_gettime_monotonic`](../../docs/core_catalog/bindings/net.lm2#L21312) — Query the current monotonic time from a struct evutil_monotonic_timer previously configured with evutil_configure_monotonic_time().
- [`net\event\evutil_monotonic_timer_free`](../../docs/core_catalog/bindings/net.lm2#L21323) — Free a struct evutil_monotonic_timer that was allocated using evutil_monotonic_timer_new().
- [`net\event\evutil_monotonic_timer_new`](../../docs/core_catalog/bindings/net.lm2#L21324) — Allocate a new struct evutil_monotonic_timer for use with the evutil_configure_monotonic_time() and evutil_gettime_monotonic() functions.

<a id="purpose-signals"></a>
## Signals

Registration connects a system signal with handling inside the event loop.

`base` is the event loop; `sig` is the signal number whose registered events are to be activated.

- [`net\event\base_active_by_signal`](../../docs/core_catalog/bindings/net.lm2#L20914) — Activates all pending signals with a given signal number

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

- [`net\event\evrpc_add_hook`](../../docs/core_catalog/bindings/net.lm2#L21251) — adds a processing hook to either an rpc base or rpc pool
- [`net\event\evrpc_hook_add_meta`](../../docs/core_catalog/bindings/net.lm2#L21255) — adds meta data to request
- [`net\event\evrpc_hook_find_meta`](../../docs/core_catalog/bindings/net.lm2#L21256) — retrieves meta data previously associated
- [`net\event\evrpc_make_request`](../../docs/core_catalog/bindings/net.lm2#L21259) — Makes an RPC request based on the provided context.
- [`net\event\evrpc_make_request_ctx`](../../docs/core_catalog/bindings/net.lm2#L21260)
- [`net\event\evrpc_pool_add_connection`](../../docs/core_catalog/bindings/net.lm2#L21261) — Adds a connection over which rpc can be dispatched to the pool.
- [`net\event\evrpc_pool_remove_connection`](../../docs/core_catalog/bindings/net.lm2#L21264) — Removes a connection from the pool.
- [`net\event\evrpc_register_generic`](../../docs/core_catalog/bindings/net.lm2#L21266)
- [`net\event\evrpc_register_rpc`](../../docs/core_catalog/bindings/net.lm2#L21267) — Low level function for registering an RPC with a server.
- [`net\event\evrpc_remove_hook`](../../docs/core_catalog/bindings/net.lm2#L21268) — removes a previously added hook
- [`net\event\evrpc_request_done`](../../docs/core_catalog/bindings/net.lm2#L21269) — completes the server response to an rpc request
- [`net\event\evrpc_resume_request`](../../docs/core_catalog/bindings/net.lm2#L21273) — resume a paused request
- [`net\event\evrpc_send_request_generic`](../../docs/core_catalog/bindings/net.lm2#L21274)
- [`net\event\evrpc_unregister_rpc`](../../docs/core_catalog/bindings/net.lm2#L21275)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`base` is the RPC server to release; `pool` is the client RPC connection pool to release.

- [`net\event\evrpc_free`](../../docs/core_catalog/bindings/net.lm2#L21252) — Frees the evrpc base
- [`net\event\evrpc_pool_free`](../../docs/core_catalog/bindings/net.lm2#L21262) — frees an rpc connection pool

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`req` selects the RPC call whose request/reply is returned. `ctx` selects the hook whose HTTP connection is returned, or the request wrapper whose pool is returned.

- [`net\event\evrpc_get_reply`](../../docs/core_catalog/bindings/net.lm2#L21253)
- [`net\event\evrpc_get_request`](../../docs/core_catalog/bindings/net.lm2#L21254) — accessors for request and reply
- [`net\event\evrpc_hook_get_connection`](../../docs/core_catalog/bindings/net.lm2#L21257)
- [`net\event\evrpc_request_get_pool`](../../docs/core_catalog/bindings/net.lm2#L21270)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`server` is the HTTP server used to create an RPC server; `base` is the event loop of a new client RPC pool.

- [`net\event\evrpc_init`](../../docs/core_catalog/bindings/net.lm2#L21258) — Creates a new rpc base from which RPC requests can be received
- [`net\event\evrpc_pool_new`](../../docs/core_catalog/bindings/net.lm2#L21263) — creates an rpc connection pool

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `pool`, `timeout_in_secs`, `ctx` | Pool is the client pool; timeout_in_secs sets the request timeout in seconds. Set_pool associates request wrapper ctx with pool. |
| `cb`, `cb_arg` | Cb receives status, request, reply, and cb_arg when the call completes. |

- [`net\event\evrpc_pool_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L21265) — Sets the timeout in secs after which a request has to complete.
- [`net\event\evrpc_request_set_cb`](../../docs/core_catalog/bindings/net.lm2#L21271)
- [`net\event\evrpc_request_set_pool`](../../docs/core_catalog/bindings/net.lm2#L21272)

[All operator groups](../operators.en.md)
