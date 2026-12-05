# Network events

Network events — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md)

Group: `net\event`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Catalog](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |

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

- [`net\event\evconnlistener_disable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L265) — Stop listening for connections on an evconnlistener.
- [`net\event\evconnlistener_enable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L266) — Re-enable an evconnlistener that has been disabled.
- [`net\event\evconnlistener_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L268) — Disable and deallocate an evconnlistener.
- [`net\event\evconnlistener_get_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L269)
- [`net\event\evconnlistener_get_fd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L270)
- [`net\event\evconnlistener_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L271) — Allocate a new evconnlistener object to listen for incoming TCP connections on a given file descriptor.
- [`net\event\evconnlistener_new_bind`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L272) — Allocate a new evconnlistener object to listen for incoming TCP connections on a given address.
- [`net\event\evconnlistener_set_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L273) — Change the callback on the listener to cb and its user_data to arg.
- [`net\event\evconnlistener_set_error_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L274) — Set an evconnlistener's error callback.
- [`net\event\evutil_closesocket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L603) — Do the platform-specific call needed to close a socket returned from socket() or accept().
- [`net\event\evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L615) — Set ipv6 only bind socket option to make listener work only in ipv6 sockets.
- [`net\event\evutil_make_listen_socket_reuseable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L616) — Do platform-specific operations to make a listener socket reusable.
- [`net\event\evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L617) — Do platform-specific operations to make a listener port reusable.
- [`net\event\evutil_make_socket_closeonexec`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L618) — Do platform-specific operations as needed to close a socket upon a successful execution of one of the exec*() functions.
- [`net\event\evutil_make_socket_nonblocking`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L619) — Do platform-specific operations as needed to make a socket nonblocking.
- [`net\event\evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L620) — Do platform-specific operations, if possible, to make a tcp listener socket defer accept()s until there is data to read.
- [`net\event\evutil_socket_error_to_string`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L631) — Convert a socket error to a string.
- [`net\event\evutil_socket_geterror`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L633)
- [`net\event\evutil_socketpair`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L635) — Create two new sockets that are connected to each other.

<a id="purpose-timers"></a>
## Timers and timeouts

- [`net\event\apr_wait_for_io_or_timeout`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L864) — Wait for IO to occur or timeout.
- [`net\event\event_base_init_common_timeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L357) — Prepare an event_base to use a large number of timeouts with the same duration.
- [`net\event\event_gettime_monotonic`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L401) — Query the current monotonic time from a the timer for a struct event_base.
- [`net\event\event_remove_timer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L414) — Remove a timer from a pending event without removing the event itself.
- [`net\event\evtag_marshal_timeval`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L570)
- [`net\event\evtag_unmarshal_timeval`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L580)
- [`net\event\evutil_gettime_monotonic`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L609) — Query the current monotonic time from a struct evutil_monotonic_timer previously configured with evutil_configure_monotonic_time().
- [`net\event\evutil_monotonic_timer_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L621) — Free a struct evutil_monotonic_timer that was allocated using evutil_monotonic_timer_new().
- [`net\event\evutil_monotonic_timer_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L622) — Allocate a new struct evutil_monotonic_timer for use with the evutil_configure_monotonic_time() and evutil_gettime_monotonic() functions.

<a id="purpose-signals"></a>
## Signals

- [`net\event\event_base_active_by_signal`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L341) — Activates all pending signals with a given signal number

<a id="purpose-rpc"></a>
## Remote procedure calls

- [`net\event\evrpc_add_hook`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L529) — adds a processing hook to either an rpc base or rpc pool
- [`net\event\evrpc_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L530) — Frees the evrpc base
- [`net\event\evrpc_get_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L531)
- [`net\event\evrpc_get_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L532) — accessors for request and reply
- [`net\event\evrpc_hook_add_meta`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L533) — adds meta data to request
- [`net\event\evrpc_hook_find_meta`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L534) — retrieves meta data previously associated
- [`net\event\evrpc_hook_get_connection`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L535)
- [`net\event\evrpc_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L536) — Creates a new rpc base from which RPC requests can be received
- [`net\event\evrpc_make_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L537) — Makes an RPC request based on the provided context.
- [`net\event\evrpc_make_request_ctx`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L538)
- [`net\event\evrpc_pool_add_connection`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L539) — Adds a connection over which rpc can be dispatched to the pool.
- [`net\event\evrpc_pool_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L540) — frees an rpc connection pool
- [`net\event\evrpc_pool_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L541) — creates an rpc connection pool
- [`net\event\evrpc_pool_remove_connection`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L542) — Removes a connection from the pool.
- [`net\event\evrpc_pool_set_timeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L543) — Sets the timeout in secs after which a request has to complete.
- [`net\event\evrpc_register_generic`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L544)
- [`net\event\evrpc_register_rpc`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L545) — Low level function for registering an RPC with a server.
- [`net\event\evrpc_remove_hook`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L546) — removes a previously added hook
- [`net\event\evrpc_request_done`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L547) — completes the server response to an rpc request
- [`net\event\evrpc_request_get_pool`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L548)
- [`net\event\evrpc_request_set_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L549)
- [`net\event\evrpc_request_set_pool`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L550)
- [`net\event\evrpc_resume_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L551) — resume a paused request
- [`net\event\evrpc_send_request_generic`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L552)
- [`net\event\evrpc_unregister_rpc`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L553)

[All operator groups](../operators.en.md)
