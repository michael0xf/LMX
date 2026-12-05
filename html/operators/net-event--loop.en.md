# Event loop and handlers

Event loop and handlers — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `aprset`, `numsock`, `nsds` | Poll examines numsock entries in aprset; nsds receives the ready-descriptor count. |
| `pollcb`, `pollset`, `size`, `p`, `flags`, `method`, `descriptor` | Create returns pollcb/pollset with size-entry capacity using pool p. Flags/method selects capabilities and backend; descriptor supplies the entry to add or remove. |
| `timeout`, `func`, `baton`, `num`, `descriptors` | Timeout is in microseconds. Pollcb invokes func with baton for ready descriptors; pollset_poll returns their array through descriptors and count through num. |

- [`net\event\apr_poll`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8718) — Poll the descriptors in the poll structure
- [`net\event\apr_poll_method_defname`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8733)
- [`net\event\apr_pollcb_add`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8744) — Add a socket or file descriptor to a pollcb
- [`net\event\apr_pollcb_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8757) — Set up a pollcb object
- [`net\event\apr_pollcb_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8772) — Set up a pollcb object
- [`net\event\apr_pollcb_method_name`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8788)
- [`net\event\apr_pollcb_poll`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8800) — Block for activity on the descriptor(s) in a pollcb
- [`net\event\apr_pollcb_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8815) — Remove a descriptor from a pollcb
- [`net\event\apr_pollcb_wakeup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8828) — Interrupt the blocked apr_pollcb_poll() call.
- [`net\event\apr_pollset_add`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8840) — Add a socket or file descriptor to a pollset
- [`net\event\apr_pollset_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8853) — Set up a pollset object
- [`net\event\apr_pollset_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8868) — Set up a pollset object
- [`net\event\apr_pollset_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8884) — Destroy a pollset object
- [`net\event\apr_pollset_method_name`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8896)
- [`net\event\apr_pollset_poll`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8908) — Block for activity on the descriptor(s) in a pollset
- [`net\event\apr_pollset_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8923) — Remove a descriptor from a pollset
- [`net\event\apr_pollset_wakeup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8936) — Interrupt the blocked apr_pollset_poll() call.

### Event registration and dispatch

An event associates a source with a handler and the base that services it.

| Arguments | Purpose and use |
| --- | --- |
| `ev`, `event`, `base`, `fd`, `events`, `callback`, `cb`, `arg` | Ev/event is the event object; base is its loop, fd its socket/signal, and events its activation conditions. Callback/cb receives the event with arg; finalize cb runs after event servicing ends. |
| `res`, `ncalls`, `timeout`, `tv`, `flags`, `npriorities`, `pri` | Active passes res flags to the callback; ncalls is unused. Add/once/loopexit reads timeout/tv; pending writes the deadline into tv. Flags selects loop/finalize behavior. Npriorities sets the number of priorities; pri is the event priority. |
| `base_out`, `fd_out`, `events_out`, `callback_out`, `arg_out` | Get_assignment returns the event’s assigned parameters through these output pointers. |
| `cfg`, `method`, `feature`, `flag`, `cpus`, `max_interval`, `max_callbacks`, `min_priority` | Cfg holds loop configuration. Method excludes a backend, feature requires capabilities, flag enables behavior, and cpus supplies a CPU-count hint. Max_interval/max_callbacks bounds a dispatch batch for priorities at or below min_priority. |
| `which`, `malloc_fn`, `realloc_fn`, `free_fn` | Which selects debug-logging categories; malloc_fn/realloc_fn/free_fn supplies libevent memory management. |

- [`net\event\event_active`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6555)
- [`net\event\event_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6569) — Add an event to the set of pending events.
- [`net\event\event_assign`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6582) — Prepare a new, already-allocated event structure to be added.
- [`net\event\event_config_avoid_method`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6942) — Enters an event method that should be avoided into the configuration.
- [`net\event\event_config_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6955) — Deallocates all memory associated with an event configuration object
- [`net\event\event_config_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6967) — Allocates a new event configuration object.
- [`net\event\event_config_require_features`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6978) — Enters a required event method feature that the application demands.
- [`net\event\event_config_set_flag`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6991) — Sets one or more flags to configure what parts of the eventual event_base will be initialized, and how they'll work.
- [`net\event\event_config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7004) — Record an interval and/or a number of callbacks after which the event base should check for new events.
- [`net\event\event_config_set_num_cpus_hint`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7019) — Records a hint for the number of CPUs in the system.
- [`net\event\event_debug_unassign`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7032) — When debugging mode is enabled, informs Libevent that an event should no longer be considered as assigned.
- [`net\event\event_del`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7044) — Remove an event from the set of monitored events.
- [`net\event\event_del_block`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7056) — As event_del(), but always blocks while the event's callback is running in another thread, even if the event was constructed with the EV_FINALIZE flag.
- [`net\event\event_del_noblock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7068) — As event_del(), but never blocks while the event's callback is running in another thread, even if the event was constructed without the EV_FINALIZE flag.
- [`net\event\event_dispatch`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4024)
- [`net\event\event_enable_debug_logging`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7080) — Turn on debugging logs and have them sent to the default log handler.
- [`net\event\event_enable_debug_mode`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4030) — Enable some relatively expensive debugging checks in Libevent that would normally be turned off.
- [`net\event\event_finalize`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7092)
- [`net\event\event_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7106) — Deallocate a struct event * returned by event_new().
- [`net\event\event_free_finalize`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7118)
- [`net\event\event_get_assignment`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7132) — Extract _all_ of arguments given to construct a given event.
- [`net\event\event_get_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7149) — Get the event_base associated with an event.
- [`net\event\event_get_callback`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7161)
- [`net\event\event_get_callback_arg`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7173)
- [`net\event\event_get_events`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7185)
- [`net\event\event_get_fd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7197) — Get the socket or signal assigned to an event, or -1 if the event has no socket.
- [`net\event\event_get_method`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7209)
- [`net\event\event_get_priority`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7220)
- [`net\event\event_get_struct_event_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4035)
- [`net\event\event_get_supported_methods`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7232) — Gets all event notification mechanisms supported by Libevent.
- [`net\event\event_get_version`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7243) — Get the Libevent version.
- [`net\event\event_get_version_number`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7254)
- [`net\event\event_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7278)
- [`net\event\event_initialized`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7289) — Test if an event structure might be initialized.
- [`net\event\event_loop`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4041)
- [`net\event\event_loopbreak`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4049)
- [`net\event\event_loopexit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7301)
- [`net\event\event_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7313) — Allocate and assign a new event structure, ready to be added.
- [`net\event\event_once`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7329)
- [`net\event\event_pending`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7345) — Checks if a specific event is pending or scheduled.
- [`net\event\event_priority_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4055)
- [`net\event\event_priority_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7359) — Assign a priority to an event.
- [`net\event\event_reinit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7372) — Reinitialize the event base after a fork
- [`net\event\event_self_cbarg`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7396)
- [`net\event\event_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7407)
- [`net\event\event_set_fatal_callback`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7423) — Override Libevent's behavior in the event of a fatal internal error.
- [`net\event\event_set_log_callback`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7435) — Redirect Libevent's log messages.
- [`net\event\event_set_mem_functions`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7447) — Override the functions that Libevent uses for memory management.
- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4096) — Release up all globally-allocated resources allocated by Libevent.

### Event base and loop

A base retains registrations and dispatches ready events.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `event_base`, `eb`, `cfg`, `ev` | Base/event_base/eb is the event loop; cfg configures a new loop. Set associates ev with base. |
| `fd`, `events`, `callback`, `arg`, `fn` | Fd/events selects a readiness event; callback receives it with arg. Foreach_event invokes fn for registered events with arg. |
| `flags`, `tv`, `npriorities`, `type`, `clear`, `output` | Flags selects loop behavior; tv specifies an once/loopexit delay or receives cached time. Npriorities sets priority levels. Type selects events to count; clear resets the maximum; output is the dump_events stream. |

- [`net\event\event_base_active_by_fd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6599) — Activates all pending events for the given fd and event mask.
- [`net\event\event_base_dispatch`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6626)
- [`net\event\event_base_dump_events`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6638) — Writes a human-readable description of all inserted and/or active events to a provided stdio stream.
- [`net\event\event_base_foreach_event`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6651) — Iterate over all added or active events events in an event loop, and invoke a given callback on each one.
- [`net\event\event_base_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6665) — Deallocate all memory associated with an event_base, and free the base.
- [`net\event\event_base_free_nofinalize`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6677) — As event_base_free, but do not run finalizers.
- [`net\event\event_base_get_features`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6689)
- [`net\event\event_base_get_max_events`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6701) — Get the maximum number of events in a given event_base as specified in the flags.
- [`net\event\event_base_get_method`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6715) — Get the kernel event notification mechanism used by Libevent.
- [`net\event\event_base_get_npriorities`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6727) — Get the number of different event priorities.
- [`net\event\event_base_get_num_events`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6739) — Gets the number of events in event_base, as specified in the flags.
- [`net\event\event_base_get_running_event`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6752) — If called from within the callback for an event, returns that event.
- [`net\event\event_base_gettimeofday_cached`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6764) — Sets 'tv' to the current time (as returned by gettimeofday()), looking at the cached value in 'base' if possible, and calling gettimeofday() or clock_gettime() as appropriate if there is no cached time.
- [`net\event\event_base_got_break`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6777) — Checks if the event loop was told to abort immediately by event_base_loopbreak().
- [`net\event\event_base_got_exit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6789) — Checks if the event loop was told to exit by event_base_loopexit().
- [`net\event\event_base_loop`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6814) — Wait for events to become active, and run their callbacks.
- [`net\event\event_base_loopbreak`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6827) — Abort the active event_base_loop() immediately.
- [`net\event\event_base_loopcontinue`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6839) — Tell the active event_base_loop() to scan for new events immediately.
- [`net\event\event_base_loopexit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6851) — Exit the event loop after the specified time
- [`net\event\event_base_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6864) — Create and return a new event_base to use with the rest of Libevent.
- [`net\event\event_base_new_with_config`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6875) — Initialize the event API.
- [`net\event\event_base_once`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6887) — Schedule a one-time event
- [`net\event\event_base_priority_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6904) — Set the number of different event priorities
- [`net\event\event_base_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6917) — Associate a different event base with an event.
- [`net\event\event_base_update_cache_time`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6930) — Update cached_tv in the 'base' to the current time

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

| Arguments | Purpose and use |
| --- | --- |
| `evbuf`, `buf`, `src`, `dst`, `tag`, `need_tag`, `ptag` | Marshal appends a record with tag to evbuf/buf. Unmarshal reads src/evbuf, checks need_tag or returns ptag, and transfers payload into dst. |
| `data`, `len`, `number`, `integer`, `string`, `pinteger`, `pstring`, `plength` | Marshal reads data/number/integer/string; unmarshal writes data/pinteger/pstring. Len counts bytes. Plength receives record length or payload length according to the query. |
| `base`, `cbs`, `id_fn` | Base is the loop made notifiable across threads. Cbs supplies lock/condition callbacks; id_fn returns the current thread ID. |
| `str1`, `str2`, `n`, `s`, `endptr` | Strcasecmp/strncasecmp compares strings ignoring ASCII case; n limits length. Strtoll reads a number from s and returns the ending position through endptr; its base selects the radix. |
| `date`, `datelen`, `tm`, `err`, `buflen`, `format`, `varargs`, `ap` | Date receives RFC1123 text for tm within datelen bytes. Snprintf/vsnprintf formats into buf with buflen-byte capacity; format and its arguments supply content. Err is a resolver error code. |

- [`net\event\evtag_consume`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9190)
- [`net\event\evtag_encode_int`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9202) — Encode an integer and store it in an evbuffer.
- [`net\event\evtag_encode_int64`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9215)
- [`net\event\evtag_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4063)
- [`net\event\evtag_marshal`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9228)
- [`net\event\evtag_marshal_int`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9257)
- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9271)
- [`net\event\evtag_marshal_string`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9285)
- [`net\event\evtag_payload_length`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9313)
- [`net\event\evtag_peek`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9326)
- [`net\event\evtag_peek_length`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9339)
- [`net\event\evtag_unmarshal`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9352)
- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9366)
- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9381) — Unmarshals the header and returns the length of the payload
- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9394)
- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9408)
- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9422)
- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4068) — Enable debugging wrappers around the current lock callbacks.
- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4073)
- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9450) — Make sure it's safe to tell an event base to wake up from another thread or a signal handler.
- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9462) — Sets a group of functions that Libevent should use for condition variables.
- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9474) — Sets the function for determining the thread id.
- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9486) — Sets a group of functions that Libevent should use for locking.
- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4078) — Sets up Libevent for use with Pthreads locking and thread ID functions.
- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4084) — Sets up Libevent for use with Windows builtin locking and thread ID functions.
- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9498) — As strcasecmp, but always compares the characters in locale-independent ASCII.
- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9511) — As strncasecmp, but always compares the characters in locale-independent ASCII.
- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9550) — Format a date string using RFC 1123 format (used in HTTP).
- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9576)
- [`net\event\evutil_snprintf`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9820) — Replacement for snprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.
- [`net\event\evutil_strtoll`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9888) — Parse a 64-bit value from a string.
- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9902) — Replacement for vsnprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

| Arguments | Purpose and use |
| --- | --- |
| `timer`, `flags` | Timer is the monotonic-clock object; flags selects the requested time-source behavior. |
| `tv`, `tz` | Gettimeofday writes the current time into tv; pass NULL for tz. |

- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9537) — Set up a struct evutil_monotonic_timer; flags can include EV_MONOT_PRECISE and EV_MONOT_FALLBACK.
- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9616)

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `af`, `src`, `dst`, `len`, `indexp` | Ntop reads binary src and writes text into dst with len-byte capacity. Pton does the reverse; af selects IPv4/IPv6. Pton_scope also returns the interface index through indexp. |
| `str`, `out`, `outlen`, `sa1`, `sa2`, `include_port` | Parse_sockaddr_port reads str and fills out; outlen supplies capacity and receives the address size. Compare compares sa1/sa2, including the port when include_port is set. |

- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9629) — Replacement for inet_ntop for platforms which lack it.
- [`net\event\evutil_inet_pton`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9644) — Replacement for inet_pton for platforms which lack it.
- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9658) — Variation of inet_pton that also parses IPv6 scopes.
- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9768) — Parse an IPv4 or IPv6 address, with optional port, from a string.
- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9835) — Compare two sockaddrs; return 0 if they are equal, or less than 0 if sa1 preceeds sa2, or greater than 0 if sa1 follows sa2.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`dat`, `datlen`, `buf`, `n`, `fname` — Add_bytes mixes datlen input bytes from dat. Get_bytes fills buf with n random bytes. Fname selects the randomness-source file.

- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9782) — Seed the random number generator with extra random bytes.
- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9795) — Generate n bytes of secure pseudorandom data, and store them in buf.
- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4090) — Seed the secure random number generator if needed, and return 0 on success or -1 on failure.
- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9808) — Set a filename to use in place of /dev/urandom for seeding the secure PRNG.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
