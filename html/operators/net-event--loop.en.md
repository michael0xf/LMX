# Event loop and handlers

Event loop and handlers — the Apache APR and Libevent libraries.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Group: `net\event`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Catalog](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |

<a id="purpose-loop"></a>
## Event loop and handlers

- [`net\event\apr_poll`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L550) — Poll the descriptors in the poll structure
- [`net\event\apr_poll_method_defname`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L551)
- [`net\event\apr_pollcb_add`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L552) — Add a socket or file descriptor to a pollcb
- [`net\event\apr_pollcb_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L554) — Set up a pollcb object
- [`net\event\apr_pollcb_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L555) — Set up a pollcb object
- [`net\event\apr_pollcb_method_name`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L556)
- [`net\event\apr_pollcb_poll`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L557) — Block for activity on the descriptor(s) in a pollcb
- [`net\event\apr_pollcb_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L558) — Remove a descriptor from a pollcb
- [`net\event\apr_pollcb_wakeup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L559) — Interrupt the blocked apr_pollcb_poll() call.
- [`net\event\apr_pollset_add`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L560) — Add a socket or file descriptor to a pollset
- [`net\event\apr_pollset_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L561) — Set up a pollset object
- [`net\event\apr_pollset_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L562) — Set up a pollset object
- [`net\event\apr_pollset_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L563) — Destroy a pollset object
- [`net\event\apr_pollset_method_name`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L564)
- [`net\event\apr_pollset_poll`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L565) — Block for activity on the descriptor(s) in a pollset
- [`net\event\apr_pollset_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L566) — Remove a descriptor from a pollset
- [`net\event\apr_pollset_wakeup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L567) — Interrupt the blocked apr_pollset_poll() call.
- [`net\event\event_active`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L337)
- [`net\event\event_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L338) — Add an event to the set of pending events.
- [`net\event\event_assign`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L339) — Prepare a new, already-allocated event structure to be added.
- [`net\event\event_base_active_by_fd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L340) — Activates all pending events for the given fd and event mask.
- [`net\event\event_base_dispatch`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L342)
- [`net\event\event_base_dump_events`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L343) — Writes a human-readable description of all inserted and/or active events to a provided stdio stream.
- [`net\event\event_base_foreach_event`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L344) — Iterate over all added or active events events in an event loop, and invoke a given callback on each one.
- [`net\event\event_base_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L346) — Deallocate all memory associated with an event_base, and free the base.
- [`net\event\event_base_free_nofinalize`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L347) — As event_base_free, but do not run finalizers.
- [`net\event\event_base_get_features`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L348)
- [`net\event\event_base_get_max_events`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L349) — Get the maximum number of events in a given event_base as specified in the flags.
- [`net\event\event_base_get_method`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L350) — Get the kernel event notification mechanism used by Libevent.
- [`net\event\event_base_get_npriorities`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L351) — Get the number of different event priorities.
- [`net\event\event_base_get_num_events`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L352) — Gets the number of events in event_base, as specified in the flags.
- [`net\event\event_base_get_running_event`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L353) — If called from within the callback for an event, returns that event.
- [`net\event\event_base_gettimeofday_cached`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L354) — Sets 'tv' to the current time (as returned by gettimeofday()), looking at the cached value in 'base' if possible, and calling gettimeofday() or clock_gettime() as appropriate if there is no cached time.
- [`net\event\event_base_got_break`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L355) — Checks if the event loop was told to abort immediately by event_base_loopbreak().
- [`net\event\event_base_got_exit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L356) — Checks if the event loop was told to exit by event_base_loopexit().
- [`net\event\event_base_loop`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L358) — Wait for events to become active, and run their callbacks.
- [`net\event\event_base_loopbreak`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L359) — Abort the active event_base_loop() immediately.
- [`net\event\event_base_loopcontinue`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L360) — Tell the active event_base_loop() to scan for new events immediately.
- [`net\event\event_base_loopexit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L361) — Exit the event loop after the specified time
- [`net\event\event_base_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L362) — Create and return a new event_base to use with the rest of Libevent.
- [`net\event\event_base_new_with_config`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L363) — Initialize the event API.
- [`net\event\event_base_once`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L364) — Schedule a one-time event
- [`net\event\event_base_priority_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L365) — Set the number of different event priorities
- [`net\event\event_base_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L366) — Associate a different event base with an event.
- [`net\event\event_base_update_cache_time`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L367) — Update cached_tv in the 'base' to the current time
- [`net\event\event_config_avoid_method`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L369) — Enters an event method that should be avoided into the configuration.
- [`net\event\event_config_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L370) — Deallocates all memory associated with an event configuration object
- [`net\event\event_config_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L371) — Allocates a new event configuration object.
- [`net\event\event_config_require_features`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L372) — Enters a required event method feature that the application demands.
- [`net\event\event_config_set_flag`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L373) — Sets one or more flags to configure what parts of the eventual event_base will be initialized, and how they'll work.
- [`net\event\event_config_set_max_dispatch_interval`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L374) — Record an interval and/or a number of callbacks after which the event base should check for new events.
- [`net\event\event_config_set_num_cpus_hint`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L375) — Records a hint for the number of CPUs in the system.
- [`net\event\event_debug_unassign`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L376) — When debugging mode is enabled, informs Libevent that an event should no longer be considered as assigned.
- [`net\event\event_del`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L377) — Remove an event from the set of monitored events.
- [`net\event\event_del_block`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L378) — As event_del(), but always blocks while the event's callback is running in another thread, even if the event was constructed with the EV_FINALIZE flag.
- [`net\event\event_del_noblock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L379) — As event_del(), but never blocks while the event's callback is running in another thread, even if the event was constructed without the EV_FINALIZE flag.
- [`net\event\event_dispatch`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L380)
- [`net\event\event_enable_debug_logging`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L381) — Turn on debugging logs and have them sent to the default log handler.
- [`net\event\event_enable_debug_mode`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L382) — Enable some relatively expensive debugging checks in Libevent that would normally be turned off.
- [`net\event\event_finalize`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L384)
- [`net\event\event_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L386) — Deallocate a struct event * returned by event_new().
- [`net\event\event_free_finalize`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L387)
- [`net\event\event_get_assignment`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L388) — Extract _all_ of arguments given to construct a given event.
- [`net\event\event_get_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L389) — Get the event_base associated with an event.
- [`net\event\event_get_callback`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L390)
- [`net\event\event_get_callback_arg`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L391)
- [`net\event\event_get_events`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L392)
- [`net\event\event_get_fd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L393) — Get the socket or signal assigned to an event, or -1 if the event has no socket.
- [`net\event\event_get_method`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L394)
- [`net\event\event_get_priority`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L395)
- [`net\event\event_get_struct_event_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L397)
- [`net\event\event_get_supported_methods`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L398) — Gets all event notification mechanisms supported by Libevent.
- [`net\event\event_get_version`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L399) — Get the Libevent version.
- [`net\event\event_get_version_number`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L400)
- [`net\event\event_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L402)
- [`net\event\event_initialized`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L403) — Test if an event structure might be initialized.
- [`net\event\event_loop`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L405)
- [`net\event\event_loopbreak`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L406)
- [`net\event\event_loopexit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L407)
- [`net\event\event_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L408) — Allocate and assign a new event structure, ready to be added.
- [`net\event\event_once`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L409)
- [`net\event\event_pending`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L410) — Checks if a specific event is pending or scheduled.
- [`net\event\event_priority_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L411)
- [`net\event\event_priority_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L412) — Assign a priority to an event.
- [`net\event\event_reinit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L413) — Reinitialize the event base after a fork
- [`net\event\event_self_cbarg`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L415)
- [`net\event\event_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L416)
- [`net\event\event_set_fatal_callback`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L417) — Override Libevent's behavior in the event of a fatal internal error.
- [`net\event\event_set_log_callback`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L418) — Redirect Libevent's log messages.
- [`net\event\event_set_mem_functions`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L419) — Override the functions that Libevent uses for memory management.
- [`net\event\evtag_consume`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L561)
- [`net\event\evtag_encode_int`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L562) — Encode an integer and store it in an evbuffer.
- [`net\event\evtag_encode_int64`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L563)
- [`net\event\evtag_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L564)
- [`net\event\evtag_marshal`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L565)
- [`net\event\evtag_marshal_int`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L567)
- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L568)
- [`net\event\evtag_marshal_string`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L569)
- [`net\event\evtag_payload_length`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L571)
- [`net\event\evtag_peek`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L572)
- [`net\event\evtag_peek_length`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L573)
- [`net\event\evtag_unmarshal`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L574)
- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L575)
- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L576) — Unmarshals the header and returns the length of the payload
- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L577)
- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L578)
- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L579)
- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L581) — Enable debugging wrappers around the current lock callbacks.
- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L582)
- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L583) — Make sure it's safe to tell an event base to wake up from another thread or a signal handler.
- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L584) — Sets a group of functions that Libevent should use for condition variables.
- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L585) — Sets the function for determining the thread id.
- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L586) — Sets a group of functions that Libevent should use for locking.
- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L587) — Sets up Libevent for use with Pthreads locking and thread ID functions.
- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L588) — Sets up Libevent for use with Windows builtin locking and thread ID functions.
- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L601) — As strcasecmp, but always compares the characters in locale-independent ASCII.
- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L602) — As strncasecmp, but always compares the characters in locale-independent ASCII.
- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L604) — Set up a struct evutil_monotonic_timer; flags can include EV_MONOT_PRECISE and EV_MONOT_FALLBACK.
- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L605) — Format a date string using RFC 1123 format (used in HTTP).
- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L607)
- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L610)
- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L612) — Replacement for inet_ntop for platforms which lack it.
- [`net\event\evutil_inet_pton`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L613) — Replacement for inet_pton for platforms which lack it.
- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L614) — Variation of inet_pton that also parses IPv6 scopes.
- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L624) — Parse an IPv4 or IPv6 address, with optional port, from a string.
- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L625) — Seed the random number generator with extra random bytes.
- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L626) — Generate n bytes of secure pseudorandom data, and store them in buf.
- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L627) — Seed the secure random number generator if needed, and return 0 on success or -1 on failure.
- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L628) — Set a filename to use in place of /dev/urandom for seeding the secure PRNG.
- [`net\event\evutil_snprintf`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L629) — Replacement for snprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.
- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L630) — Compare two sockaddrs; return 0 if they are equal, or less than 0 if sa1 preceeds sa2, or greater than 0 if sa1 follows sa2.
- [`net\event\evutil_strtoll`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L636) — Parse a 64-bit value from a string.
- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L642) — Replacement for vsnprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.
- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L646) — Release up all globally-allocated resources allocated by Libevent.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
