# Network events

Network events — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md)

Group: `net\event`.

An event loop waits for sockets, timers and signals and invokes registered handlers. An event base owns registrations; the application adds events, runs the loop and removes registrations before releasing their data.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Portable event dispatch and buffered I/O. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |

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

- `net\event\evconnlistener_disable` — Stop listening for connections on an evconnlistener.
- `net\event\evconnlistener_enable` — Re-enable an evconnlistener that has been disabled.
- `net\event\evconnlistener_set_cb` — Change the callback on the listener to cb and its user_data to arg.
- `net\event\evconnlistener_set_error_cb` — Set an evconnlistener's error callback.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\event\evconnlistener_free` — Disable and deallocate an evconnlistener.
- `net\event\evutil_closesocket` — Do the platform-specific call needed to close a socket returned from socket() or accept().
- `net\event\evutil_make_socket_closeonexec` — Do platform-specific operations as needed to close a socket upon a successful execution of one of the exec*() functions.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\event\evconnlistener_get_base`
- `net\event\evconnlistener_get_fd`
- `net\event\evutil_socket_geterror`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\event\evconnlistener_new` — Allocate a new evconnlistener object to listen for incoming TCP connections on a given file descriptor.
- `net\event\evconnlistener_new_bind` — Allocate a new evconnlistener object to listen for incoming TCP connections on a given address.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\event\evutil_make_listen_socket_ipv6only` — Set ipv6 only bind socket option to make listener work only in ipv6 sockets.
- `net\event\evutil_make_listen_socket_reuseable` — Do platform-specific operations to make a listener socket reusable.
- `net\event\evutil_make_listen_socket_reuseable_port` — Do platform-specific operations to make a listener port reusable.
- `net\event\evutil_make_socket_nonblocking` — Do platform-specific operations as needed to make a socket nonblocking.
- `net\event\evutil_make_tcp_listen_socket_deferred` — Do platform-specific operations, if possible, to make a tcp listener socket defer accept()s until there is data to read.
- `net\event\evutil_socket_error_to_string` — Convert a socket error to a string.
- `net\event\evutil_socketpair` — Create two new sockets that are connected to each other.

<a id="purpose-timers"></a>
## Timers and timeouts

A timeout determines the next handler invocation or the completion of a pending operation.

- `net\event\apr_wait_for_io_or_timeout` — Wait for IO to occur or timeout.
- `net\event\event_base_init_common_timeout` — Prepare an event_base to use a large number of timeouts with the same duration.
- `net\event\event_gettime_monotonic` — Query the current monotonic time from a the timer for a struct event_base.
- `net\event\event_remove_timer` — Remove a timer from a pending event without removing the event itself.
- `net\event\evtag_marshal_timeval`
- `net\event\evtag_unmarshal_timeval`
- `net\event\evutil_gettime_monotonic` — Query the current monotonic time from a struct evutil_monotonic_timer previously configured with evutil_configure_monotonic_time().
- `net\event\evutil_monotonic_timer_free` — Free a struct evutil_monotonic_timer that was allocated using evutil_monotonic_timer_new().
- `net\event\evutil_monotonic_timer_new` — Allocate a new struct evutil_monotonic_timer for use with the evutil_configure_monotonic_time() and evutil_gettime_monotonic() functions.

<a id="purpose-signals"></a>
## Signals

Registration connects a system signal with handling inside the event loop.

- `net\event\event_base_active_by_signal` — Activates all pending signals with a given signal number

<a id="purpose-rpc"></a>
## Remote procedure calls

A request description connects data, serialization, and send and reply handlers.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\event\evrpc_add_hook` — adds a processing hook to either an rpc base or rpc pool
- `net\event\evrpc_hook_add_meta` — adds meta data to request
- `net\event\evrpc_hook_find_meta` — retrieves meta data previously associated
- `net\event\evrpc_make_request` — Makes an RPC request based on the provided context.
- `net\event\evrpc_make_request_ctx`
- `net\event\evrpc_pool_add_connection` — Adds a connection over which rpc can be dispatched to the pool.
- `net\event\evrpc_pool_remove_connection` — Removes a connection from the pool.
- `net\event\evrpc_register_generic`
- `net\event\evrpc_register_rpc` — Low level function for registering an RPC with a server.
- `net\event\evrpc_remove_hook` — removes a previously added hook
- `net\event\evrpc_request_done` — completes the server response to an rpc request
- `net\event\evrpc_resume_request` — resume a paused request
- `net\event\evrpc_send_request_generic`
- `net\event\evrpc_unregister_rpc`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\event\evrpc_free` — Frees the evrpc base
- `net\event\evrpc_pool_free` — frees an rpc connection pool

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\event\evrpc_get_reply`
- `net\event\evrpc_get_request` — accessors for request and reply
- `net\event\evrpc_hook_get_connection`
- `net\event\evrpc_request_get_pool`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\event\evrpc_init` — Creates a new rpc base from which RPC requests can be received
- `net\event\evrpc_pool_new` — creates an rpc connection pool

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\event\evrpc_pool_set_timeout` — Sets the timeout in secs after which a request has to complete.
- `net\event\evrpc_request_set_cb`
- `net\event\evrpc_request_set_pool`

[All operator groups](../operators.en.md)
