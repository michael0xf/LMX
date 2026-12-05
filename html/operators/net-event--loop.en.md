# Event loop and handlers

Event loop and handlers — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Group: `net\event`.

A registration connects an event source, a readiness condition and a callback. One loop can service many sources; stopping the loop ends waiting, while deleting an event removes that registration.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Portable event dispatch and buffered I/O. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |

<a id="purpose-loop"></a>
## Event loop and handlers

### Readiness polling

Registration defines the observed sources; waiting returns ready events.

- `net\event\apr_poll` — Poll the descriptors in the poll structure
- `net\event\apr_poll_method_defname`
- `net\event\apr_pollcb_add` — Add a socket or file descriptor to a pollcb
- `net\event\apr_pollcb_create` — Set up a pollcb object
- `net\event\apr_pollcb_create_ex` — Set up a pollcb object
- `net\event\apr_pollcb_method_name`
- `net\event\apr_pollcb_poll` — Block for activity on the descriptor(s) in a pollcb
- `net\event\apr_pollcb_remove` — Remove a descriptor from a pollcb
- `net\event\apr_pollcb_wakeup` — Interrupt the blocked apr_pollcb_poll() call.
- `net\event\apr_pollset_add` — Add a socket or file descriptor to a pollset
- `net\event\apr_pollset_create` — Set up a pollset object
- `net\event\apr_pollset_create_ex` — Set up a pollset object
- `net\event\apr_pollset_destroy` — Destroy a pollset object
- `net\event\apr_pollset_method_name`
- `net\event\apr_pollset_poll` — Block for activity on the descriptor(s) in a pollset
- `net\event\apr_pollset_remove` — Remove a descriptor from a pollset
- `net\event\apr_pollset_wakeup` — Interrupt the blocked apr_pollset_poll() call.

### Event registration and dispatch

An event associates a source with a handler and the base that services it.

- `net\event\event_active`
- `net\event\event_add` — Add an event to the set of pending events.
- `net\event\event_assign` — Prepare a new, already-allocated event structure to be added.
- `net\event\event_config_avoid_method` — Enters an event method that should be avoided into the configuration.
- `net\event\event_config_free` — Deallocates all memory associated with an event configuration object
- `net\event\event_config_new` — Allocates a new event configuration object.
- `net\event\event_config_require_features` — Enters a required event method feature that the application demands.
- `net\event\event_config_set_flag` — Sets one or more flags to configure what parts of the eventual event_base will be initialized, and how they'll work.
- `net\event\event_config_set_max_dispatch_interval` — Record an interval and/or a number of callbacks after which the event base should check for new events.
- `net\event\event_config_set_num_cpus_hint` — Records a hint for the number of CPUs in the system.
- `net\event\event_debug_unassign` — When debugging mode is enabled, informs Libevent that an event should no longer be considered as assigned.
- `net\event\event_del` — Remove an event from the set of monitored events.
- `net\event\event_del_block` — As event_del(), but always blocks while the event's callback is running in another thread, even if the event was constructed with the EV_FINALIZE flag.
- `net\event\event_del_noblock` — As event_del(), but never blocks while the event's callback is running in another thread, even if the event was constructed without the EV_FINALIZE flag.
- `net\event\event_dispatch`
- `net\event\event_enable_debug_logging` — Turn on debugging logs and have them sent to the default log handler.
- `net\event\event_enable_debug_mode` — Enable some relatively expensive debugging checks in Libevent that would normally be turned off.
- `net\event\event_finalize`
- `net\event\event_free` — Deallocate a struct event * returned by event_new().
- `net\event\event_free_finalize`
- `net\event\event_get_assignment` — Extract _all_ of arguments given to construct a given event.
- `net\event\event_get_base` — Get the event_base associated with an event.
- `net\event\event_get_callback`
- `net\event\event_get_callback_arg`
- `net\event\event_get_events`
- `net\event\event_get_fd` — Get the socket or signal assigned to an event, or -1 if the event has no socket.
- `net\event\event_get_method`
- `net\event\event_get_priority`
- `net\event\event_get_struct_event_size`
- `net\event\event_get_supported_methods` — Gets all event notification mechanisms supported by Libevent.
- `net\event\event_get_version` — Get the Libevent version.
- `net\event\event_get_version_number`
- `net\event\event_init`
- `net\event\event_initialized` — Test if an event structure might be initialized.
- `net\event\event_loop`
- `net\event\event_loopbreak`
- `net\event\event_loopexit`
- `net\event\event_new` — Allocate and assign a new event structure, ready to be added.
- `net\event\event_once`
- `net\event\event_pending` — Checks if a specific event is pending or scheduled.
- `net\event\event_priority_init`
- `net\event\event_priority_set` — Assign a priority to an event.
- `net\event\event_reinit` — Reinitialize the event base after a fork
- `net\event\event_self_cbarg`
- `net\event\event_set`
- `net\event\event_set_fatal_callback` — Override Libevent's behavior in the event of a fatal internal error.
- `net\event\event_set_log_callback` — Redirect Libevent's log messages.
- `net\event\event_set_mem_functions` — Override the functions that Libevent uses for memory management.
- `net\event\libevent_global_shutdown` — Release up all globally-allocated resources allocated by Libevent.

### Event base and loop

A base retains registrations and dispatches ready events.

- `net\event\event_base_active_by_fd` — Activates all pending events for the given fd and event mask.
- `net\event\event_base_dispatch`
- `net\event\event_base_dump_events` — Writes a human-readable description of all inserted and/or active events to a provided stdio stream.
- `net\event\event_base_foreach_event` — Iterate over all added or active events events in an event loop, and invoke a given callback on each one.
- `net\event\event_base_free` — Deallocate all memory associated with an event_base, and free the base.
- `net\event\event_base_free_nofinalize` — As event_base_free, but do not run finalizers.
- `net\event\event_base_get_features`
- `net\event\event_base_get_max_events` — Get the maximum number of events in a given event_base as specified in the flags.
- `net\event\event_base_get_method` — Get the kernel event notification mechanism used by Libevent.
- `net\event\event_base_get_npriorities` — Get the number of different event priorities.
- `net\event\event_base_get_num_events` — Gets the number of events in event_base, as specified in the flags.
- `net\event\event_base_get_running_event` — If called from within the callback for an event, returns that event.
- `net\event\event_base_gettimeofday_cached` — Sets 'tv' to the current time (as returned by gettimeofday()), looking at the cached value in 'base' if possible, and calling gettimeofday() or clock_gettime() as appropriate if there is no cached time.
- `net\event\event_base_got_break` — Checks if the event loop was told to abort immediately by event_base_loopbreak().
- `net\event\event_base_got_exit` — Checks if the event loop was told to exit by event_base_loopexit().
- `net\event\event_base_loop` — Wait for events to become active, and run their callbacks.
- `net\event\event_base_loopbreak` — Abort the active event_base_loop() immediately.
- `net\event\event_base_loopcontinue` — Tell the active event_base_loop() to scan for new events immediately.
- `net\event\event_base_loopexit` — Exit the event loop after the specified time
- `net\event\event_base_new` — Create and return a new event_base to use with the rest of Libevent.
- `net\event\event_base_new_with_config` — Initialize the event API.
- `net\event\event_base_once` — Schedule a one-time event
- `net\event\event_base_priority_init` — Set the number of different event priorities
- `net\event\event_base_set` — Associate a different event base with an event.
- `net\event\event_base_update_cache_time` — Update cached_tv in the 'base' to the current time

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

- `net\event\evtag_consume`
- `net\event\evtag_encode_int` — Encode an integer and store it in an evbuffer.
- `net\event\evtag_encode_int64`
- `net\event\evtag_init`
- `net\event\evtag_marshal`
- `net\event\evtag_marshal_int`
- `net\event\evtag_marshal_int64`
- `net\event\evtag_marshal_string`
- `net\event\evtag_payload_length`
- `net\event\evtag_peek`
- `net\event\evtag_peek_length`
- `net\event\evtag_unmarshal`
- `net\event\evtag_unmarshal_fixed`
- `net\event\evtag_unmarshal_header` — Unmarshals the header and returns the length of the payload
- `net\event\evtag_unmarshal_int`
- `net\event\evtag_unmarshal_int64`
- `net\event\evtag_unmarshal_string`
- `net\event\evthread_enable_lock_debugging` — Enable debugging wrappers around the current lock callbacks.
- `net\event\evthread_enable_lock_debuging`
- `net\event\evthread_make_base_notifiable` — Make sure it's safe to tell an event base to wake up from another thread or a signal handler.
- `net\event\evthread_set_condition_callbacks` — Sets a group of functions that Libevent should use for condition variables.
- `net\event\evthread_set_id_callback` — Sets the function for determining the thread id.
- `net\event\evthread_set_lock_callbacks` — Sets a group of functions that Libevent should use for locking.
- `net\event\evthread_use_pthreads` — Sets up Libevent for use with Pthreads locking and thread ID functions.
- `net\event\evthread_use_windows_threads` — Sets up Libevent for use with Windows builtin locking and thread ID functions.
- `net\event\evutil_ascii_strcasecmp` — As strcasecmp, but always compares the characters in locale-independent ASCII.
- `net\event\evutil_ascii_strncasecmp` — As strncasecmp, but always compares the characters in locale-independent ASCII.
- `net\event\evutil_date_rfc1123` — Format a date string using RFC 1123 format (used in HTTP).
- `net\event\evutil_gai_strerror`
- `net\event\evutil_snprintf` — Replacement for snprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.
- `net\event\evutil_strtoll` — Parse a 64-bit value from a string.
- `net\event\evutil_vsnprintf` — Replacement for vsnprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

- `net\event\evutil_configure_monotonic_time` — Set up a struct evutil_monotonic_timer; flags can include EV_MONOT_PRECISE and EV_MONOT_FALLBACK.
- `net\event\evutil_gettimeofday`

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

- `net\event\evutil_inet_ntop` — Replacement for inet_ntop for platforms which lack it.
- `net\event\evutil_inet_pton` — Replacement for inet_pton for platforms which lack it.
- `net\event\evutil_inet_pton_scope` — Variation of inet_pton that also parses IPv6 scopes.
- `net\event\evutil_parse_sockaddr_port` — Parse an IPv4 or IPv6 address, with optional port, from a string.
- `net\event\evutil_sockaddr_cmp` — Compare two sockaddrs; return 0 if they are equal, or less than 0 if sa1 preceeds sa2, or greater than 0 if sa1 follows sa2.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\event\evutil_secure_rng_add_bytes` — Seed the random number generator with extra random bytes.
- `net\event\evutil_secure_rng_get_bytes` — Generate n bytes of secure pseudorandom data, and store them in buf.
- `net\event\evutil_secure_rng_init` — Seed the secure random number generator if needed, and return 0 on success or -1 on failure.
- `net\event\evutil_secure_rng_set_urandom_device_file` — Set a filename to use in place of /dev/urandom for seeding the secure PRNG.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
