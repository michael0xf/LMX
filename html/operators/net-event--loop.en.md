# Event loop and handlers

Event loop and handlers — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

A registration connects an event source, a readiness condition and a callback. One loop can service many sources; stopping the loop ends waiting, while deleting an event removes that registration.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L10863) | Portable event dispatch and buffered I/O. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L10513) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |

<a id="purpose-loop"></a>
## Event loop and handlers

### Readiness polling

Registration defines the observed sources; waiting returns ready events.

| Arguments | Purpose and use |
| --- | --- |
| `aprset`, `numsock`, `nsds` | Poll examines numsock entries in aprset; nsds receives the ready-descriptor count. |
| `pollcb`, `pollset`, `size`, `p`, `flags`, `method`, `descriptor` | Create returns pollcb/pollset with size-entry capacity using pool p. Flags/method selects capabilities and backend; descriptor supplies the entry to add or remove. |
| `timeout`, `func`, `baton`, `num`, `descriptors` | Timeout is in microseconds. Pollcb invokes func with baton for ready descriptors; pollset_poll returns their array through descriptors and count through num. |

- [`net\event\poll`](../../docs/core_catalog/bindings/net.lm2#L10536) — Poll the descriptors in the poll structure
- [`net\event\poll_method_defname`](../../docs/core_catalog/bindings/net.lm2#L10628)
- [`net\event\pollcb_add`](../../docs/core_catalog/bindings/net.lm2#L10655) — Add a socket or file descriptor to a pollcb
- [`net\event\pollcb_create`](../../docs/core_catalog/bindings/net.lm2#L10549) — Set up a pollcb object
- [`net\event\pollcb_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10577) — Set up a pollcb object
- [`net\event\pollcb_method_name`](../../docs/core_catalog/bindings/net.lm2#L10639)
- [`net\event\pollcb_poll`](../../docs/core_catalog/bindings/net.lm2#L10605) — Block for activity on the descriptor(s) in a pollcb
- [`net\event\pollcb_remove`](../../docs/core_catalog/bindings/net.lm2#L10660) — Remove a descriptor from a pollcb
- [`net\event\pollcb_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10644) — Interrupt the blocked apr_pollcb_poll() call.
- [`net\event\pollset_add`](../../docs/core_catalog/bindings/net.lm2#L10691) — Add a socket or file descriptor to a pollset
- [`net\event\pollset_create`](../../docs/core_catalog/bindings/net.lm2#L10562) — Set up a pollset object
- [`net\event\pollset_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10591) — Set up a pollset object
- [`net\event\pollset_destroy`](../../docs/core_catalog/bindings/net.lm2#L10670) — Destroy a pollset object
- [`net\event\pollset_method_name`](../../docs/core_catalog/bindings/net.lm2#L10675)
- [`net\event\pollset_poll`](../../docs/core_catalog/bindings/net.lm2#L10522) — Block for activity on the descriptor(s) in a pollset
- [`net\event\pollset_remove`](../../docs/core_catalog/bindings/net.lm2#L10696) — Remove a descriptor from a pollset
- [`net\event\pollset_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10680) — Interrupt the blocked apr_pollset_poll() call.

### Event registration and dispatch

An event associates a source with a handler and the base that services it.

| Arguments | Purpose and use |
| --- | --- |
| `ev`, `event`, `base`, `fd`, `events`, `callback`, `cb`, `arg` | Ev/event is the event object; base is its loop, fd its socket/signal, and events its activation conditions. Callback/cb receives the event with arg; finalize cb runs after event servicing ends. |
| `res`, `ncalls`, `timeout`, `tv`, `flags`, `npriorities`, `pri` | Active passes res flags to the callback; ncalls is unused. Add/once/loopexit reads timeout/tv; pending writes the deadline into tv. Flags selects loop/finalize behavior. Npriorities sets the number of priorities; pri is the event priority. |
| `base_out`, `fd_out`, `events_out`, `callback_out`, `arg_out` | Get_assignment returns the event’s assigned parameters through these output pointers. |
| `cfg`, `method`, `feature`, `flag`, `cpus`, `max_interval`, `max_callbacks`, `min_priority` | Cfg holds loop configuration. Method excludes a backend, feature requires capabilities, flag enables behavior, and cpus supplies a CPU-count hint. Max_interval/max_callbacks bounds a dispatch batch for priorities at or below min_priority. |
| `which`, `malloc_fn`, `realloc_fn`, `free_fn` | Which selects debug-logging categories; malloc_fn/realloc_fn/free_fn supplies libevent memory management. |

- [`net\event\active`](../../docs/core_catalog/bindings/net.lm2#L11465)
- [`net\event\add`](../../docs/core_catalog/bindings/net.lm2#L14186) — Add an event to the set of pending events.
- [`net\event\assign`](../../docs/core_catalog/bindings/net.lm2#L12616) — Prepare a new, already-allocated event structure to be added.
- [`net\event\config_avoid_method`](../../docs/core_catalog/bindings/net.lm2#L14045) — Enters an event method that should be avoided into the configuration.
- [`net\event\config_free`](../../docs/core_catalog/bindings/net.lm2#L14029) — Deallocates all memory associated with an event configuration object
- [`net\event\config_new`](../../docs/core_catalog/bindings/net.lm2#L13224) — Allocates a new event configuration object.
- [`net\event\config_require_features`](../../docs/core_catalog/bindings/net.lm2#L11136) — Enters a required event method feature that the application demands.
- [`net\event\config_set_flag`](../../docs/core_catalog/bindings/net.lm2#L11147) — Sets one or more flags to configure what parts of the eventual event_base will be initialized, and how they'll work.
- [`net\event\config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/net.lm2#L12308) — Record an interval and/or a number of callbacks after which the event base should check for new events.
- [`net\event\config_set_num_cpus_hint`](../../docs/core_catalog/bindings/net.lm2#L11125) — Records a hint for the number of CPUs in the system.
- [`net\event\debug_unassign`](../../docs/core_catalog/bindings/net.lm2#L13469) — When debugging mode is enabled, informs Libevent that an event should no longer be considered as assigned.
- [`net\event\del`](../../docs/core_catalog/bindings/net.lm2#L13474) — Remove an event from the set of monitored events.
- [`net\event\del_block`](../../docs/core_catalog/bindings/net.lm2#L14130) — As event_del(), but always blocks while the event's callback is running in another thread, even if the event was constructed with the EV_FINALIZE flag.
- [`net\event\del_noblock`](../../docs/core_catalog/bindings/net.lm2#L14135) — As event_del(), but never blocks while the event's callback is running in another thread, even if the event was constructed without the EV_FINALIZE flag.
- [`net\event\dispatch`](../../docs/core_catalog/bindings/net.lm2#L15005)
- [`net\event\enable_debug_logging`](../../docs/core_catalog/bindings/net.lm2#L13388) — Turn on debugging logs and have them sent to the default log handler.
- [`net\event\enable_debug_mode`](../../docs/core_catalog/bindings/net.lm2#L15032) — Enable some relatively expensive debugging checks in Libevent that would normally be turned off.
- [`net\event\finalize`](../../docs/core_catalog/bindings/net.lm2#L13204)
- [`net\event\free`](../../docs/core_catalog/bindings/net.lm2#L13494) — Deallocate a struct event * returned by event_new().
- [`net\event\free_finalize`](../../docs/core_catalog/bindings/net.lm2#L13209)
- [`net\event\get_assignment`](../../docs/core_catalog/bindings/net.lm2#L14323) — Extract _all_ of arguments given to construct a given event.
- [`net\event\get_base`](../../docs/core_catalog/bindings/net.lm2#L14140) — Get the event_base associated with an event.
- [`net\event\get_callback`](../../docs/core_catalog/bindings/net.lm2#L14145)
- [`net\event\get_callback_arg`](../../docs/core_catalog/bindings/net.lm2#L14150)
- [`net\event\get_events`](../../docs/core_catalog/bindings/net.lm2#L14155)
- [`net\event\get_fd`](../../docs/core_catalog/bindings/net.lm2#L14160) — Get the socket or signal assigned to an event, or -1 if the event has no socket.
- [`net\event\get_method`](../../docs/core_catalog/bindings/net.lm2#L13249)
- [`net\event\get_priority`](../../docs/core_catalog/bindings/net.lm2#L14165)
- [`net\event\get_struct_event_size`](../../docs/core_catalog/bindings/net.lm2#L15028)
- [`net\event\get_supported_methods`](../../docs/core_catalog/bindings/net.lm2#L13254) — Gets all event notification mechanisms supported by Libevent.
- [`net\event\get_version`](../../docs/core_catalog/bindings/net.lm2#L13259) — Get the Libevent version.
- [`net\event\get_version_number`](../../docs/core_catalog/bindings/net.lm2#L13264)
- [`net\event\init`](../../docs/core_catalog/bindings/net.lm2#L13269)
- [`net\event\initialized`](../../docs/core_catalog/bindings/net.lm2#L14170) — Test if an event structure might be initialized.
- [`net\event\loop`](../../docs/core_catalog/bindings/net.lm2#L14987)
- [`net\event\loopbreak`](../../docs/core_catalog/bindings/net.lm2#L15023)
- [`net\event\loopexit`](../../docs/core_catalog/bindings/net.lm2#L13499)
- [`net\event\new`](../../docs/core_catalog/bindings/net.lm2#L12191) — Allocate and assign a new event structure, ready to be added.
- [`net\event\once`](../../docs/core_catalog/bindings/net.lm2#L11021)
- [`net\event\pending`](../../docs/core_catalog/bindings/net.lm2#L12976) — Checks if a specific event is pending or scheduled.
- [`net\event\priority_init`](../../docs/core_catalog/bindings/net.lm2#L14989)
- [`net\event\priority_set`](../../docs/core_catalog/bindings/net.lm2#L11043) — Assign a priority to an event.
- [`net\event\reinit`](../../docs/core_catalog/bindings/net.lm2#L13600) — Reinitialize the event base after a fork
- [`net\event\self_cbarg`](../../docs/core_catalog/bindings/net.lm2#L13274)
- [`net\event\set`](../../docs/core_catalog/bindings/net.lm2#L12196)
- [`net\event\set_fatal_callback`](../../docs/core_catalog/bindings/net.lm2#L13285) — Override Libevent's behavior in the event of a fatal internal error.
- [`net\event\set_log_callback`](../../docs/core_catalog/bindings/net.lm2#L13290) — Redirect Libevent's log messages.
- [`net\event\set_mem_functions`](../../docs/core_catalog/bindings/net.lm2#L13332) — Override the functions that Libevent uses for memory management.
- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/bindings/net.lm2#L15042) — Release up all globally-allocated resources allocated by Libevent.

### Event base and loop

A base retains registrations and dispatches ready events.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `event_base`, `eb`, `cfg`, `ev` | Base/event_base/eb is the event loop; cfg configures a new loop. Set associates ev with base. |
| `fd`, `events`, `callback`, `arg`, `fn` | Fd/events selects a readiness event; callback receives it with arg. Foreach_event invokes fn for registered events with arg. |
| `flags`, `tv`, `npriorities`, `type`, `clear`, `output` | Flags selects loop behavior; tv specifies an once/loopexit delay or receives cached time. Npriorities sets priority levels. Type selects events to count; clear resets the maximum; output is the dump_events stream. |

- [`net\event\base_active_by_fd`](../../docs/core_catalog/bindings/net.lm2#L12160) — Activates all pending events for the given fd and event mask.
- [`net\event\base_dispatch`](../../docs/core_catalog/bindings/net.lm2#L13409)
- [`net\event\base_dump_events`](../../docs/core_catalog/bindings/net.lm2#L13510) — Writes a human-readable description of all inserted and/or active events to a provided stdio stream.
- [`net\event\base_foreach_event`](../../docs/core_catalog/bindings/net.lm2#L11581) — Iterate over all added or active events events in an event loop, and invoke a given callback on each one.
- [`net\event\base_free`](../../docs/core_catalog/bindings/net.lm2#L13414) — Deallocate all memory associated with an event_base, and free the base.
- [`net\event\base_free_nofinalize`](../../docs/core_catalog/bindings/net.lm2#L13419) — As event_base_free, but do not run finalizers.
- [`net\event\base_get_features`](../../docs/core_catalog/bindings/net.lm2#L13540)
- [`net\event\base_get_max_events`](../../docs/core_catalog/bindings/net.lm2#L13176) — Get the maximum number of events in a given event_base as specified in the flags.
- [`net\event\base_get_method`](../../docs/core_catalog/bindings/net.lm2#L13424) — Get the kernel event notification mechanism used by Libevent.
- [`net\event\base_get_npriorities`](../../docs/core_catalog/bindings/net.lm2#L14120) — Get the number of different event priorities.
- [`net\event\base_get_num_events`](../../docs/core_catalog/bindings/net.lm2#L13141) — Gets the number of events in event_base, as specified in the flags.
- [`net\event\base_get_running_event`](../../docs/core_catalog/bindings/net.lm2#L13545) — If called from within the callback for an event, returns that event.
- [`net\event\base_gettimeofday_cached`](../../docs/core_catalog/bindings/net.lm2#L13722) — Sets 'tv' to the current time (as returned by gettimeofday()), looking at the cached value in 'base' if possible, and calling gettimeofday() or clock_gettime() as appropriate if there is no cached time.
- [`net\event\base_got_break`](../../docs/core_catalog/bindings/net.lm2#L13429) — Checks if the event loop was told to abort immediately by event_base_loopbreak().
- [`net\event\base_got_exit`](../../docs/core_catalog/bindings/net.lm2#L13434) — Checks if the event loop was told to exit by event_base_loopexit().
- [`net\event\base_loop`](../../docs/core_catalog/bindings/net.lm2#L11033) — Wait for events to become active, and run their callbacks.
- [`net\event\base_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L13439) — Abort the active event_base_loop() immediately.
- [`net\event\base_loopcontinue`](../../docs/core_catalog/bindings/net.lm2#L13444) — Tell the active event_base_loop() to scan for new events immediately.
- [`net\event\base_loopexit`](../../docs/core_catalog/bindings/net.lm2#L13515) — Exit the event loop after the specified time
- [`net\event\base_new`](../../docs/core_catalog/bindings/net.lm2#L13219) — Create and return a new event_base to use with the rest of Libevent.
- [`net\event\base_new_with_config`](../../docs/core_catalog/bindings/net.lm2#L13449) — Initialize the event API.
- [`net\event\base_once`](../../docs/core_catalog/bindings/net.lm2#L12176) — Schedule a one-time event
- [`net\event\base_priority_init`](../../docs/core_catalog/bindings/net.lm2#L11038) — Set the number of different event priorities
- [`net\event\base_set`](../../docs/core_catalog/bindings/net.lm2#L13520) — Associate a different event base with an event.
- [`net\event\base_update_cache_time`](../../docs/core_catalog/bindings/net.lm2#L13550) — Update cached_tv in the 'base' to the current time

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

| Arguments | Purpose and use |
| --- | --- |
| `evbuf`, `buf`, `src`, `dst`, `tag`, `need_tag`, `ptag` | Marshal appends a record with tag to evbuf/buf. Unmarshal reads src/evbuf, checks need_tag or returns ptag, and transfers payload into dst. |
| `data`, `len`, `number`, `integer`, `string`, `pinteger`, `pstring`, `plength` | Marshal reads data/number/integer/string; unmarshal writes data/pinteger/pstring. Len counts bytes. Plength receives record length or payload length according to the query. |
| `base`, `cbs`, `id_fn` | Base is the loop made notifiable across threads. Cbs supplies lock/condition callbacks; id_fn returns the current thread ID. |
| `str1`, `str2`, `n`, `s`, `endptr` | Strcasecmp/strncasecmp compares strings ignoring ASCII case; n limits length. Strtoll reads a number from s and returns the ending position through endptr; its base selects the radix. |
| `date`, `datelen`, `tm`, `err`, `buflen`, `format`, `varargs`, `ap` | Date receives RFC1123 text for tm within datelen bytes. Snprintf/vsnprintf formats into buf with buflen-byte capacity; format and its arguments supply content. Err is a resolver error code. |

- [`net\event\evtag_consume`](../../docs/core_catalog/bindings/net.lm2#L14196)
- [`net\event\evtag_encode_int`](../../docs/core_catalog/bindings/net.lm2#L11828) — Encode an integer and store it in an evbuffer.
- [`net\event\evtag_encode_int64`](../../docs/core_catalog/bindings/net.lm2#L11833)
- [`net\event\evtag_init`](../../docs/core_catalog/bindings/net.lm2#L15036)
- [`net\event\evtag_marshal`](../../docs/core_catalog/bindings/net.lm2#L11981)
- [`net\event\evtag_marshal_int`](../../docs/core_catalog/bindings/net.lm2#L12050)
- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12055)
- [`net\event\evtag_marshal_string`](../../docs/core_catalog/bindings/net.lm2#L12068)
- [`net\event\evtag_payload_length`](../../docs/core_catalog/bindings/net.lm2#L14207)
- [`net\event\evtag_peek`](../../docs/core_catalog/bindings/net.lm2#L14223)
- [`net\event\evtag_peek_length`](../../docs/core_catalog/bindings/net.lm2#L14212)
- [`net\event\evtag_unmarshal`](../../docs/core_catalog/bindings/net.lm2#L14769)
- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/net.lm2#L11995)
- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/bindings/net.lm2#L14228) — Unmarshals the header and returns the length of the payload
- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/bindings/net.lm2#L12080)
- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12085)
- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/bindings/net.lm2#L12097)
- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/net.lm2#L15038) — Enable debugging wrappers around the current lock callbacks.
- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/net.lm2#L15040)
- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/bindings/net.lm2#L13595) — Make sure it's safe to tell an event base to wake up from another thread or a signal handler.
- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/net.lm2#L13484) — Sets a group of functions that Libevent should use for condition variables.
- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/bindings/net.lm2#L13320) — Sets the function for determining the thread id.
- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/net.lm2#L13489) — Sets a group of functions that Libevent should use for locking.
- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/bindings/net.lm2#L15017) — Sets up Libevent for use with Pthreads locking and thread ID functions.
- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/bindings/net.lm2#L15019) — Sets up Libevent for use with Windows builtin locking and thread ID functions.
- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L14790) — As strcasecmp, but always compares the characters in locale-independent ASCII.
- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L12838) — As strncasecmp, but always compares the characters in locale-independent ASCII.
- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/bindings/net.lm2#L13089) — Format a date string using RFC 1123 format (used in HTTP).
- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/bindings/net.lm2#L10874)
- [`net\event\evutil_snprintf`](../../docs/core_catalog/bindings/net.lm2#L13103) — Replacement for snprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.
- [`net\event\evutil_strtoll`](../../docs/core_catalog/bindings/net.lm2#L12282) — Parse a 64-bit value from a string.
- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/bindings/net.lm2#L13117) — Replacement for vsnprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

| Arguments | Purpose and use |
| --- | --- |
| `timer`, `flags` | Timer is the monotonic-clock object; flags selects the requested time-source behavior. |
| `tv`, `tz` | Gettimeofday writes the current time into tv; pass NULL for tz. |

- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/net.lm2#L11268) — Set up a struct evutil_monotonic_timer; flags can include EV_MONOT_PRECISE and EV_MONOT_FALLBACK.
- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/bindings/net.lm2#L14834)

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `af`, `src`, `dst`, `len`, `indexp` | Ntop reads binary src and writes text into dst with len-byte capacity. Pton does the reverse; af selects IPv4/IPv6. Pton_scope also returns the interface index through indexp. |
| `str`, `out`, `outlen`, `sa1`, `sa2`, `include_port` | Parse_sockaddr_port reads str and fills out; outlen supplies capacity and receives the address size. Compare compares sa1/sa2, including the port when include_port is set. |

- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L10965) — Replacement for inet_ntop for platforms which lack it.
- [`net\event\evutil_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L10937) — Replacement for inet_pton for platforms which lack it.
- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/bindings/net.lm2#L10951) — Variation of inet_pton that also parses IPv6 scopes.
- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/net.lm2#L14802) — Parse an IPv4 or IPv6 address, with optional port, from a string.
- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/net.lm2#L12294) — Compare two sockaddrs; return 0 if they are equal, or less than 0 if sa1 preceeds sa2, or greater than 0 if sa1 follows sa2.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`dat`, `datlen`, `buf`, `n`, `fname` — Add_bytes mixes datlen input bytes from dat. Get_bytes fills buf with n random bytes. Fname selects the randomness-source file.

- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/net.lm2#L13076) — Seed the random number generator with extra random bytes.
- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/net.lm2#L13065) — Generate n bytes of secure pseudorandom data, and store them in buf.
- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/bindings/net.lm2#L15021) — Seed the secure random number generator if needed, and return 0 on success or -1 on failure.
- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/net.lm2#L14333) — Set a filename to use in place of /dev/urandom for seeding the secure PRNG.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
