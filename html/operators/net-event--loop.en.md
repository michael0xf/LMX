# Event loop and handlers

Event loop and handlers — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

A registration connects an event source, a readiness condition and a callback. One loop can service many sources; stopping the loop ends waiting, while deleting an event removes that registration.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L12006) | Portable event dispatch and buffered I/O. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L11620) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |

<a id="purpose-loop"></a>
## Event loop and handlers

### Readiness polling

Registration defines the observed sources; waiting returns ready events.

| Arguments | Purpose and use |
| --- | --- |
| `aprset`, `numsock`, `nsds` | Poll examines numsock entries in aprset; nsds receives the ready-descriptor count. |
| `pollcb`, `pollset`, `size`, `p`, `flags`, `method`, `descriptor` | Create returns pollcb/pollset with size-entry capacity using pool p. Flags/method selects capabilities and backend; descriptor supplies the entry to add or remove. |
| `timeout`, `func`, `baton`, `num`, `descriptors` | Timeout is in microseconds. Pollcb invokes func with baton for ready descriptors; pollset_poll returns their array through descriptors and count through num. |

- [`net\event\poll`](../../docs/core_catalog/bindings/net.lm2#L21362) — Poll the descriptors in the poll structure
- [`net\event\poll_method_defname`](../../docs/core_catalog/bindings/net.lm2#L21363)
- [`net\event\pollcb_add`](../../docs/core_catalog/bindings/net.lm2#L21364) — Add a socket or file descriptor to a pollcb
- [`net\event\pollcb_create`](../../docs/core_catalog/bindings/net.lm2#L21365) — Set up a pollcb object
- [`net\event\pollcb_create_ex`](../../docs/core_catalog/bindings/net.lm2#L21366) — Set up a pollcb object
- [`net\event\pollcb_method_name`](../../docs/core_catalog/bindings/net.lm2#L21367)
- [`net\event\pollcb_poll`](../../docs/core_catalog/bindings/net.lm2#L21368) — Block for activity on the descriptor(s) in a pollcb
- [`net\event\pollcb_remove`](../../docs/core_catalog/bindings/net.lm2#L21369) — Remove a descriptor from a pollcb
- [`net\event\pollcb_wakeup`](../../docs/core_catalog/bindings/net.lm2#L21370) — Interrupt the blocked apr_pollcb_poll() call.
- [`net\event\pollset_add`](../../docs/core_catalog/bindings/net.lm2#L21371) — Add a socket or file descriptor to a pollset
- [`net\event\pollset_create`](../../docs/core_catalog/bindings/net.lm2#L21372) — Set up a pollset object
- [`net\event\pollset_create_ex`](../../docs/core_catalog/bindings/net.lm2#L21373) — Set up a pollset object
- [`net\event\pollset_destroy`](../../docs/core_catalog/bindings/net.lm2#L21374) — Destroy a pollset object
- [`net\event\pollset_method_name`](../../docs/core_catalog/bindings/net.lm2#L21375)
- [`net\event\pollset_poll`](../../docs/core_catalog/bindings/net.lm2#L21376) — Block for activity on the descriptor(s) in a pollset
- [`net\event\pollset_remove`](../../docs/core_catalog/bindings/net.lm2#L21377) — Remove a descriptor from a pollset
- [`net\event\pollset_wakeup`](../../docs/core_catalog/bindings/net.lm2#L21378) — Interrupt the blocked apr_pollset_poll() call.

### Event registration and dispatch

An event associates a source with a handler and the base that services it.

| Arguments | Purpose and use |
| --- | --- |
| `ev`, `event`, `base`, `fd`, `events`, `callback`, `cb`, `arg` | Ev/event is the event object; base is its loop, fd its socket/signal, and events its activation conditions. Callback/cb receives the event with arg; finalize cb runs after event servicing ends. |
| `res`, `ncalls`, `timeout`, `tv`, `flags`, `npriorities`, `pri` | Active passes res flags to the callback; ncalls is unused. Add/once/loopexit reads timeout/tv; pending writes the deadline into tv. Flags selects loop/finalize behavior. Npriorities sets the number of priorities; pri is the event priority. |
| `base_out`, `fd_out`, `events_out`, `callback_out`, `arg_out` | Get_assignment returns the event’s assigned parameters through these output pointers. |
| `cfg`, `method`, `feature`, `flag`, `cpus`, `max_interval`, `max_callbacks`, `min_priority` | Cfg holds loop configuration. Method excludes a backend, feature requires capabilities, flag enables behavior, and cpus supplies a CPU-count hint. Max_interval/max_callbacks bounds a dispatch batch for priorities at or below min_priority. |
| `which`, `malloc_fn`, `realloc_fn`, `free_fn` | Which selects debug-logging categories; malloc_fn/realloc_fn/free_fn supplies libevent memory management. |

- [`net\event\active`](../../docs/core_catalog/bindings/net.lm2#L20910)
- [`net\event\add`](../../docs/core_catalog/bindings/net.lm2#L20911) — Add an event to the set of pending events.
- [`net\event\assign`](../../docs/core_catalog/bindings/net.lm2#L20912) — Prepare a new, already-allocated event structure to be added.
- [`net\event\config_avoid_method`](../../docs/core_catalog/bindings/net.lm2#L21009) — Enters an event method that should be avoided into the configuration.
- [`net\event\config_free`](../../docs/core_catalog/bindings/net.lm2#L21010) — Deallocates all memory associated with an event configuration object
- [`net\event\config_new`](../../docs/core_catalog/bindings/net.lm2#L21011) — Allocates a new event configuration object.
- [`net\event\config_require_features`](../../docs/core_catalog/bindings/net.lm2#L21012) — Enters a required event method feature that the application demands.
- [`net\event\config_set_flag`](../../docs/core_catalog/bindings/net.lm2#L21013) — Sets one or more flags to configure what parts of the eventual event_base will be initialized, and how they'll work.
- [`net\event\config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/net.lm2#L21014) — Record an interval and/or a number of callbacks after which the event base should check for new events.
- [`net\event\config_set_num_cpus_hint`](../../docs/core_catalog/bindings/net.lm2#L21015) — Records a hint for the number of CPUs in the system.
- [`net\event\debug_unassign`](../../docs/core_catalog/bindings/net.lm2#L21016) — When debugging mode is enabled, informs Libevent that an event should no longer be considered as assigned.
- [`net\event\del`](../../docs/core_catalog/bindings/net.lm2#L21017) — Remove an event from the set of monitored events.
- [`net\event\del_block`](../../docs/core_catalog/bindings/net.lm2#L21018) — As event_del(), but always blocks while the event's callback is running in another thread, even if the event was constructed with the EV_FINALIZE flag.
- [`net\event\del_noblock`](../../docs/core_catalog/bindings/net.lm2#L21019) — As event_del(), but never blocks while the event's callback is running in another thread, even if the event was constructed without the EV_FINALIZE flag.
- [`net\event\dispatch`](../../docs/core_catalog/bindings/net.lm2#L21020)
- [`net\event\enable_debug_logging`](../../docs/core_catalog/bindings/net.lm2#L21021) — Turn on debugging logs and have them sent to the default log handler.
- [`net\event\enable_debug_mode`](../../docs/core_catalog/bindings/net.lm2#L21022) — Enable some relatively expensive debugging checks in Libevent that would normally be turned off.
- [`net\event\finalize`](../../docs/core_catalog/bindings/net.lm2#L21337)
- [`net\event\free`](../../docs/core_catalog/bindings/net.lm2#L21338) — Deallocate a struct event * returned by event_new().
- [`net\event\free_finalize`](../../docs/core_catalog/bindings/net.lm2#L21339)
- [`net\event\get_assignment`](../../docs/core_catalog/bindings/net.lm2#L21340) — Extract _all_ of arguments given to construct a given event.
- [`net\event\get_base`](../../docs/core_catalog/bindings/net.lm2#L21341) — Get the event_base associated with an event.
- [`net\event\get_callback`](../../docs/core_catalog/bindings/net.lm2#L21342)
- [`net\event\get_callback_arg`](../../docs/core_catalog/bindings/net.lm2#L21343)
- [`net\event\get_events`](../../docs/core_catalog/bindings/net.lm2#L21344)
- [`net\event\get_fd`](../../docs/core_catalog/bindings/net.lm2#L21345) — Get the socket or signal assigned to an event, or -1 if the event has no socket.
- [`net\event\get_method`](../../docs/core_catalog/bindings/net.lm2#L21346)
- [`net\event\get_priority`](../../docs/core_catalog/bindings/net.lm2#L21347)
- [`net\event\get_struct_event_size`](../../docs/core_catalog/bindings/net.lm2#L21348)
- [`net\event\get_supported_methods`](../../docs/core_catalog/bindings/net.lm2#L21349) — Gets all event notification mechanisms supported by Libevent.
- [`net\event\get_version`](../../docs/core_catalog/bindings/net.lm2#L21350) — Get the Libevent version.
- [`net\event\get_version_number`](../../docs/core_catalog/bindings/net.lm2#L21351)
- [`net\event\init`](../../docs/core_catalog/bindings/net.lm2#L21353)
- [`net\event\initialized`](../../docs/core_catalog/bindings/net.lm2#L21354) — Test if an event structure might be initialized.
- [`net\event\loop`](../../docs/core_catalog/bindings/net.lm2#L21356)
- [`net\event\loopbreak`](../../docs/core_catalog/bindings/net.lm2#L21357)
- [`net\event\loopexit`](../../docs/core_catalog/bindings/net.lm2#L21358)
- [`net\event\new`](../../docs/core_catalog/bindings/net.lm2#L21359) — Allocate and assign a new event structure, ready to be added.
- [`net\event\once`](../../docs/core_catalog/bindings/net.lm2#L21360)
- [`net\event\pending`](../../docs/core_catalog/bindings/net.lm2#L21361) — Checks if a specific event is pending or scheduled.
- [`net\event\priority_init`](../../docs/core_catalog/bindings/net.lm2#L21379)
- [`net\event\priority_set`](../../docs/core_catalog/bindings/net.lm2#L21380) — Assign a priority to an event.
- [`net\event\reinit`](../../docs/core_catalog/bindings/net.lm2#L21381) — Reinitialize the event base after a fork
- [`net\event\self_cbarg`](../../docs/core_catalog/bindings/net.lm2#L21383)
- [`net\event\set`](../../docs/core_catalog/bindings/net.lm2#L21384)
- [`net\event\set_fatal_callback`](../../docs/core_catalog/bindings/net.lm2#L21385) — Override Libevent's behavior in the event of a fatal internal error.
- [`net\event\set_log_callback`](../../docs/core_catalog/bindings/net.lm2#L21386) — Redirect Libevent's log messages.
- [`net\event\set_mem_functions`](../../docs/core_catalog/bindings/net.lm2#L21387) — Override the functions that Libevent uses for memory management.
- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/bindings/net.lm2#L21355) — Release up all globally-allocated resources allocated by Libevent.

### Event base and loop

A base retains registrations and dispatches ready events.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `event_base`, `eb`, `cfg`, `ev` | Base/event_base/eb is the event loop; cfg configures a new loop. Set associates ev with base. |
| `fd`, `events`, `callback`, `arg`, `fn` | Fd/events selects a readiness event; callback receives it with arg. Foreach_event invokes fn for registered events with arg. |
| `flags`, `tv`, `npriorities`, `type`, `clear`, `output` | Flags selects loop behavior; tv specifies an once/loopexit delay or receives cached time. Npriorities sets priority levels. Type selects events to count; clear resets the maximum; output is the dump_events stream. |

- [`net\event\base_active_by_fd`](../../docs/core_catalog/bindings/net.lm2#L20913) — Activates all pending events for the given fd and event mask.
- [`net\event\base_dispatch`](../../docs/core_catalog/bindings/net.lm2#L20915)
- [`net\event\base_dump_events`](../../docs/core_catalog/bindings/net.lm2#L20916) — Writes a human-readable description of all inserted and/or active events to a provided stdio stream.
- [`net\event\base_foreach_event`](../../docs/core_catalog/bindings/net.lm2#L20917) — Iterate over all added or active events events in an event loop, and invoke a given callback on each one.
- [`net\event\base_free`](../../docs/core_catalog/bindings/net.lm2#L20918) — Deallocate all memory associated with an event_base, and free the base.
- [`net\event\base_free_nofinalize`](../../docs/core_catalog/bindings/net.lm2#L20919) — As event_base_free, but do not run finalizers.
- [`net\event\base_get_features`](../../docs/core_catalog/bindings/net.lm2#L20920)
- [`net\event\base_get_max_events`](../../docs/core_catalog/bindings/net.lm2#L20921) — Get the maximum number of events in a given event_base as specified in the flags.
- [`net\event\base_get_method`](../../docs/core_catalog/bindings/net.lm2#L20922) — Get the kernel event notification mechanism used by Libevent.
- [`net\event\base_get_npriorities`](../../docs/core_catalog/bindings/net.lm2#L20923) — Get the number of different event priorities.
- [`net\event\base_get_num_events`](../../docs/core_catalog/bindings/net.lm2#L20924) — Gets the number of events in event_base, as specified in the flags.
- [`net\event\base_get_running_event`](../../docs/core_catalog/bindings/net.lm2#L20925) — If called from within the callback for an event, returns that event.
- [`net\event\base_gettimeofday_cached`](../../docs/core_catalog/bindings/net.lm2#L20926) — Sets 'tv' to the current time (as returned by gettimeofday()), looking at the cached value in 'base' if possible, and calling gettimeofday() or clock_gettime() as appropriate if there is no cached time.
- [`net\event\base_got_break`](../../docs/core_catalog/bindings/net.lm2#L20927) — Checks if the event loop was told to abort immediately by event_base_loopbreak().
- [`net\event\base_got_exit`](../../docs/core_catalog/bindings/net.lm2#L20928) — Checks if the event loop was told to exit by event_base_loopexit().
- [`net\event\base_loop`](../../docs/core_catalog/bindings/net.lm2#L20930) — Wait for events to become active, and run their callbacks.
- [`net\event\base_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L20931) — Abort the active event_base_loop() immediately.
- [`net\event\base_loopcontinue`](../../docs/core_catalog/bindings/net.lm2#L20932) — Tell the active event_base_loop() to scan for new events immediately.
- [`net\event\base_loopexit`](../../docs/core_catalog/bindings/net.lm2#L20933) — Exit the event loop after the specified time
- [`net\event\base_new`](../../docs/core_catalog/bindings/net.lm2#L20934) — Create and return a new event_base to use with the rest of Libevent.
- [`net\event\base_new_with_config`](../../docs/core_catalog/bindings/net.lm2#L20935) — Initialize the event API.
- [`net\event\base_once`](../../docs/core_catalog/bindings/net.lm2#L20936) — Schedule a one-time event
- [`net\event\base_priority_init`](../../docs/core_catalog/bindings/net.lm2#L20937) — Set the number of different event priorities
- [`net\event\base_set`](../../docs/core_catalog/bindings/net.lm2#L20938) — Associate a different event base with an event.
- [`net\event\base_update_cache_time`](../../docs/core_catalog/bindings/net.lm2#L20939) — Update cached_tv in the 'base' to the current time

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

| Arguments | Purpose and use |
| --- | --- |
| `evbuf`, `buf`, `src`, `dst`, `tag`, `need_tag`, `ptag` | Marshal appends a record with tag to evbuf/buf. Unmarshal reads src/evbuf, checks need_tag or returns ptag, and transfers payload into dst. |
| `data`, `len`, `number`, `integer`, `string`, `pinteger`, `pstring`, `plength` | Marshal reads data/number/integer/string; unmarshal writes data/pinteger/pstring. Len counts bytes. Plength receives record length or payload length according to the query. |
| `base`, `cbs`, `id_fn` | Base is the loop made notifiable across threads. Cbs supplies lock/condition callbacks; id_fn returns the current thread ID. |
| `str1`, `str2`, `n`, `s`, `endptr` | Strcasecmp/strncasecmp compares strings ignoring ASCII case; n limits length. Strtoll reads a number from s and returns the ending position through endptr; its base selects the radix. |
| `date`, `datelen`, `tm`, `err`, `buflen`, `format`, `varargs`, `ap` | Date receives RFC1123 text for tm within datelen bytes. Snprintf/vsnprintf formats into buf with buflen-byte capacity; format and its arguments supply content. Err is a resolver error code. |

- [`net\event\evtag_consume`](../../docs/core_catalog/bindings/net.lm2#L21276)
- [`net\event\evtag_encode_int`](../../docs/core_catalog/bindings/net.lm2#L21277) — Encode an integer and store it in an evbuffer.
- [`net\event\evtag_encode_int64`](../../docs/core_catalog/bindings/net.lm2#L21278)
- [`net\event\evtag_init`](../../docs/core_catalog/bindings/net.lm2#L21279)
- [`net\event\evtag_marshal`](../../docs/core_catalog/bindings/net.lm2#L21280)
- [`net\event\evtag_marshal_int`](../../docs/core_catalog/bindings/net.lm2#L21282)
- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/bindings/net.lm2#L21283)
- [`net\event\evtag_marshal_string`](../../docs/core_catalog/bindings/net.lm2#L21284)
- [`net\event\evtag_payload_length`](../../docs/core_catalog/bindings/net.lm2#L21286)
- [`net\event\evtag_peek`](../../docs/core_catalog/bindings/net.lm2#L21287)
- [`net\event\evtag_peek_length`](../../docs/core_catalog/bindings/net.lm2#L21288)
- [`net\event\evtag_unmarshal`](../../docs/core_catalog/bindings/net.lm2#L21289)
- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/net.lm2#L21290)
- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/bindings/net.lm2#L21291) — Unmarshals the header and returns the length of the payload
- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/bindings/net.lm2#L21292)
- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/bindings/net.lm2#L21293)
- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/bindings/net.lm2#L21294)
- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/net.lm2#L21296) — Enable debugging wrappers around the current lock callbacks.
- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/net.lm2#L21297)
- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/bindings/net.lm2#L21298) — Make sure it's safe to tell an event base to wake up from another thread or a signal handler.
- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/net.lm2#L21299) — Sets a group of functions that Libevent should use for condition variables.
- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/bindings/net.lm2#L21300) — Sets the function for determining the thread id.
- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/net.lm2#L21301) — Sets a group of functions that Libevent should use for locking.
- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/bindings/net.lm2#L21302) — Sets up Libevent for use with Pthreads locking and thread ID functions.
- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/bindings/net.lm2#L21303) — Sets up Libevent for use with Windows builtin locking and thread ID functions.
- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L21304) — As strcasecmp, but always compares the characters in locale-independent ASCII.
- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L21305) — As strncasecmp, but always compares the characters in locale-independent ASCII.
- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/bindings/net.lm2#L21308) — Format a date string using RFC 1123 format (used in HTTP).
- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/bindings/net.lm2#L21310)
- [`net\event\evutil_snprintf`](../../docs/core_catalog/bindings/net.lm2#L21330) — Replacement for snprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.
- [`net\event\evutil_strtoll`](../../docs/core_catalog/bindings/net.lm2#L21335) — Parse a 64-bit value from a string.
- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/bindings/net.lm2#L21336) — Replacement for vsnprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

| Arguments | Purpose and use |
| --- | --- |
| `timer`, `flags` | Timer is the monotonic-clock object; flags selects the requested time-source behavior. |
| `tv`, `tz` | Gettimeofday writes the current time into tv; pass NULL for tz. |

- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/net.lm2#L21307) — Set up a struct evutil_monotonic_timer; flags can include EV_MONOT_PRECISE and EV_MONOT_FALLBACK.
- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/bindings/net.lm2#L21313)

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `af`, `src`, `dst`, `len`, `indexp` | Ntop reads binary src and writes text into dst with len-byte capacity. Pton does the reverse; af selects IPv4/IPv6. Pton_scope also returns the interface index through indexp. |
| `str`, `out`, `outlen`, `sa1`, `sa2`, `include_port` | Parse_sockaddr_port reads str and fills out; outlen supplies capacity and receives the address size. Compare compares sa1/sa2, including the port when include_port is set. |

- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L21314) — Replacement for inet_ntop for platforms which lack it.
- [`net\event\evutil_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L21315) — Replacement for inet_pton for platforms which lack it.
- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/bindings/net.lm2#L21316) — Variation of inet_pton that also parses IPv6 scopes.
- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/net.lm2#L21325) — Parse an IPv4 or IPv6 address, with optional port, from a string.
- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/net.lm2#L21331) — Compare two sockaddrs; return 0 if they are equal, or less than 0 if sa1 preceeds sa2, or greater than 0 if sa1 follows sa2.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`dat`, `datlen`, `buf`, `n`, `fname` — Add_bytes mixes datlen input bytes from dat. Get_bytes fills buf with n random bytes. Fname selects the randomness-source file.

- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/net.lm2#L21326) — Seed the random number generator with extra random bytes.
- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/net.lm2#L21327) — Generate n bytes of secure pseudorandom data, and store them in buf.
- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/bindings/net.lm2#L21328) — Seed the secure random number generator if needed, and return 0 on success or -1 on failure.
- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/net.lm2#L21329) — Set a filename to use in place of /dev/urandom for seeding the secure PRNG.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
