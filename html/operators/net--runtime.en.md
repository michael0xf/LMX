# Buffers, timers and system services

Buffers, timers and system services — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A network loop needs buffers, queues, timers and error information. These operations manage shared communication infrastructure: allocate state, schedule the next step and release completed resources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4772) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L22088) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L10193) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-runtime"></a>
## Buffers, timers and system services

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

`details`, `result`, `err` — Details supplies a Cute Net failure message; is_error tests result. Err is a lwIP code to convert to errno or text. Success and the ENet version query take no arguments.

- [`net\cn_error_failure`](../../docs/core_catalog/bindings/net.lm2#L42097)
- [`net\cn_error_success`](../../docs/core_catalog/bindings/net.lm2#L42098)
- [`net\cn_is_error`](../../docs/core_catalog/bindings/net.lm2#L42100)
- [`net\enet_linked_version`](../../docs/core_catalog/bindings/net.lm2#L42301) — Gives the linked version of the ENet library.
- [`net\err_to_errno`](../../docs/core_catalog/bindings/net.lm2#L42353)
- [`net\lwip_strerr`](../../docs/core_catalog/bindings/net.lm2#L42484)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `version`, `inits` | Version selects the ENet API version; inits supplies allocation, deallocation, and out-of-memory callbacks. |
| `ifindex`, `ifname`, `result`, `bufsize`, `number`, `buffer`, `token`, `n` | Index-to-name writes ifname; name-to-index reads it. Itoa formats number into result with bufsize-byte capacity. Strnstr/strnistr searches for token within the first n bytes of buffer. |
| `head`, `tail`, `buf`, `dataptr`, `len`, `size` | Head/tail joins netbuf chains. Data returns the current span through dataptr and its length through len; ref references size bytes at dataptr from buf. First/next changes the current span. |
| `proto`, `name`, `sys` | Proto/sys holds the counters to print; name labels the protocol group. |
| `sem`, `mutex`, `count`, `timeout`, `ms`, `pval` | Sem/mutex is a synchronization object; count sets the initial semaphore state. Timeout and ms are milliseconds; zero timeout waits indefinitely. Unprotect restores pval returned by protect. |

- [`net\enet_deinitialize`](../../docs/core_catalog/bindings/net.lm2#L42283) — Shuts down ENet globally.
- [`net\enet_initialize`](../../docs/core_catalog/bindings/net.lm2#L42299)
- [`net\enet_initialize_with_callbacks`](../../docs/core_catalog/bindings/net.lm2#L42300)
- [`net\lwip_fuzz_rand`](../../docs/core_catalog/bindings/net.lm2#L42451)
- [`net\lwip_if_indextoname`](../../docs/core_catalog/bindings/net.lm2#L42460)
- [`net\lwip_if_nametoindex`](../../docs/core_catalog/bindings/net.lm2#L42461)
- [`net\lwip_init`](../../docs/core_catalog/bindings/net.lm2#L42464)
- [`net\lwip_itoa`](../../docs/core_catalog/bindings/net.lm2#L42466)
- [`net\lwip_strnistr`](../../docs/core_catalog/bindings/net.lm2#L42487)
- [`net\lwip_strnstr`](../../docs/core_catalog/bindings/net.lm2#L42488)
- [`net\netbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L42550)
- [`net\netbuf_data`](../../docs/core_catalog/bindings/net.lm2#L42551)
- [`net\netbuf_delete`](../../docs/core_catalog/bindings/net.lm2#L42552)
- [`net\netbuf_first`](../../docs/core_catalog/bindings/net.lm2#L42553)
- [`net\netbuf_new`](../../docs/core_catalog/bindings/net.lm2#L42555)
- [`net\netbuf_next`](../../docs/core_catalog/bindings/net.lm2#L42556)
- [`net\netbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L42557)
- [`net\stats_display`](../../docs/core_catalog/bindings/net.lm2#L42716)
- [`net\stats_display_proto`](../../docs/core_catalog/bindings/net.lm2#L42720)
- [`net\stats_display_sys`](../../docs/core_catalog/bindings/net.lm2#L42721)
- [`net\stats_init`](../../docs/core_catalog/bindings/net.lm2#L42722)
- [`net\sys_arch_protect`](../../docs/core_catalog/bindings/net.lm2#L42727)
- [`net\sys_arch_sem_wait`](../../docs/core_catalog/bindings/net.lm2#L42728) — Blocks the thread while waiting for the semaphore to be signaled.
- [`net\sys_arch_unprotect`](../../docs/core_catalog/bindings/net.lm2#L42729)
- [`net\sys_init`](../../docs/core_catalog/bindings/net.lm2#L42731) — sys_init() must be called before anything else.
- [`net\sys_jiffies`](../../docs/core_catalog/bindings/net.lm2#L42732) — Ticks/jiffies since power up.
- [`net\sys_msleep`](../../docs/core_catalog/bindings/net.lm2#L42740) — Sleep for specified number of ms
- [`net\sys_mutex_lock`](../../docs/core_catalog/bindings/net.lm2#L42742) — Blocks the thread until the mutex can be grabbed.
- [`net\sys_mutex_new`](../../docs/core_catalog/bindings/net.lm2#L42743) — Create a new mutex.
- [`net\sys_mutex_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L42744) — Invalidate a mutex so that sys_mutex_valid() returns 0.
- [`net\sys_mutex_unlock`](../../docs/core_catalog/bindings/net.lm2#L42745) — Releases the mutex previously locked through 'sys_mutex_lock()'.
- [`net\sys_mutex_valid`](../../docs/core_catalog/bindings/net.lm2#L42746) — Returns 1 if the mutes is valid, 0 if it is not valid.
- [`net\sys_now`](../../docs/core_catalog/bindings/net.lm2#L42747) — Returns the current time in milliseconds, may be the same as sys_jiffies or at least based on it.
- [`net\sys_sem_new`](../../docs/core_catalog/bindings/net.lm2#L42750) — Create a new semaphore Creates a new semaphore.
- [`net\sys_sem_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L42751) — Invalidate a semaphore so that sys_sem_valid() returns 0.
- [`net\sys_sem_signal`](../../docs/core_catalog/bindings/net.lm2#L42752)
- [`net\sys_sem_valid`](../../docs/core_catalog/bindings/net.lm2#L42753) — Returns 1 if the semaphore is valid, 0 if it is not valid.

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

| Arguments | Purpose and use |
| --- | --- |
| `size`, `count`, `memory`, `mem`, `m` | Malloc/calloc allocates size bytes or count elements of size bytes. Trim resizes mem; free releases the corresponding memory/mem/m allocation. |
| `type`, `file`, `line` | Memp type selects a fixed-size object pool; file/line identifies the allocation site for diagnostics. |
| `buf`, `mutex`, `sem` | Buf is the netbuf whose payload alloc/free creates or releases. Mutex/sem is the synchronization object to release. |
| `name`, `index` | Stats_display reads mem statistics; name labels memory, and index identifies the pool. |

- [`net\enet_free`](../../docs/core_catalog/bindings/net.lm2#L42284)
- [`net\enet_malloc`](../../docs/core_catalog/bindings/net.lm2#L42307)
- [`net\mem_calloc`](../../docs/core_catalog/bindings/net.lm2#L42510)
- [`net\mem_free`](../../docs/core_catalog/bindings/net.lm2#L42511)
- [`net\mem_free_callback`](../../docs/core_catalog/bindings/net.lm2#L42512)
- [`net\mem_init`](../../docs/core_catalog/bindings/net.lm2#L42513)
- [`net\mem_malloc`](../../docs/core_catalog/bindings/net.lm2#L42514)
- [`net\mem_trim`](../../docs/core_catalog/bindings/net.lm2#L42515)
- [`net\memp_free`](../../docs/core_catalog/bindings/net.lm2#L42516)
- [`net\memp_init`](../../docs/core_catalog/bindings/net.lm2#L42517)
- [`net\memp_malloc`](../../docs/core_catalog/bindings/net.lm2#L42518)
- [`net\memp_malloc_fn`](../../docs/core_catalog/bindings/net.lm2#L42519)
- [`net\netbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L42549)
- [`net\netbuf_free`](../../docs/core_catalog/bindings/net.lm2#L42554)
- [`net\stats_display_mem`](../../docs/core_catalog/bindings/net.lm2#L42718)
- [`net\stats_display_memp`](../../docs/core_catalog/bindings/net.lm2#L42719)
- [`net\sys_mutex_free`](../../docs/core_catalog/bindings/net.lm2#L42741)
- [`net\sys_sem_free`](../../docs/core_catalog/bindings/net.lm2#L42749)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `list`, `position`, `data`, `dataFirst`, `dataLast` | List is an ENet list. Insert places data before position; move transfers dataFirst…dataLast before position. Remove removes the element at position. |
| `mbox`, `size`, `msg`, `timeout` | Mbox is a message queue with size-entry capacity. Post submits pointer msg; fetch returns it through msg. Timeout is milliseconds to wait; zero waits indefinitely. |

- [`net\enet_list_clear`](../../docs/core_catalog/bindings/net.lm2#L42302)
- [`net\enet_list_insert`](../../docs/core_catalog/bindings/net.lm2#L42303)
- [`net\enet_list_move`](../../docs/core_catalog/bindings/net.lm2#L42304)
- [`net\enet_list_remove`](../../docs/core_catalog/bindings/net.lm2#L42305)
- [`net\enet_list_size`](../../docs/core_catalog/bindings/net.lm2#L42306)
- [`net\sys_arch_mbox_fetch`](../../docs/core_catalog/bindings/net.lm2#L42725) — Blocks the thread until a message arrives in the mailbox, but does not block the thread longer than "timeout" milliseconds (similar to the sys_arch_sem_wait() function).
- [`net\sys_arch_mbox_tryfetch`](../../docs/core_catalog/bindings/net.lm2#L42726) — This is similar to sys_arch_mbox_fetch, however if a message is not present in the mailbox, it immediately returns with the code SYS_MBOX_EMPTY.
- [`net\sys_mbox_free`](../../docs/core_catalog/bindings/net.lm2#L42733)
- [`net\sys_mbox_new`](../../docs/core_catalog/bindings/net.lm2#L42734) — Creates an empty mailbox for maximum "size" elements.
- [`net\sys_mbox_post`](../../docs/core_catalog/bindings/net.lm2#L42735) — Post a message to an mbox - may not fail -> blocks if full, only to be used from tasks NOT from ISR!
- [`net\sys_mbox_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L42736) — Invalidate a mailbox so that sys_mbox_valid() returns 0.
- [`net\sys_mbox_trypost`](../../docs/core_catalog/bindings/net.lm2#L42737) — Try to post a message to an mbox - may fail if full.
- [`net\sys_mbox_trypost_fromisr`](../../docs/core_catalog/bindings/net.lm2#L42738) — Try to post a message to an mbox - may fail if full.
- [`net\sys_mbox_valid`](../../docs/core_catalog/bindings/net.lm2#L42739) — Returns 1 if the mailbox is valid, 0 if it is not valid.

<a id="example-capi_7c035c48814806b1"></a>
#### Example: `net\enet_list_size`

Count three nodes in an initialized ENet list.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\enet\prepared\enet_list_size(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_arg1` | A live ENetList initialized by enet_list_clear, with three distinct live ENetListNode objects inserted before the sentinel. |

Conditions of this example:

- Each node is inserted only once and belongs to this list. The fixture does not modify the list during counting.
- The list borrows node storage and does not free nodes. Keep the sentinel and every linked node alive until removal or fixture cleanup.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/systems_enet.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/systems_enet.help.lmx#L63)


### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

| Arguments | Purpose and use |
| --- | --- |
| `newTimeBase`, `msecs`, `handler`, `arg`, `handler_name` | NewTimeBase sets the ENet clock in milliseconds. Timeout schedules handler(arg) after msecs milliseconds; untimeout cancels the same pair. Handler_name is a diagnostic label; cyclic_timer takes a cyclic-timer description as arg. |
| `s1`, `s2`, `len` | Memcmp_consttime compares len bytes of spans s1/s2. |

- [`net\enet_time_get`](../../docs/core_catalog/bindings/net.lm2#L42351)
- [`net\enet_time_set`](../../docs/core_catalog/bindings/net.lm2#L42352) — Sets the current wall-time in milliseconds.
- [`net\lwip_cyclic_timer`](../../docs/core_catalog/bindings/net.lm2#L42448)
- [`net\lwip_memcmp_consttime`](../../docs/core_catalog/bindings/net.lm2#L42468)
- [`net\sys_check_timeouts`](../../docs/core_catalog/bindings/net.lm2#L42730)
- [`net\sys_restart_timeouts`](../../docs/core_catalog/bindings/net.lm2#L42748)
- [`net\sys_timeout`](../../docs/core_catalog/bindings/net.lm2#L42755)
- [`net\sys_timeout_debug`](../../docs/core_catalog/bindings/net.lm2#L42756)
- [`net\sys_timeouts_get_next_timeout`](../../docs/core_catalog/bindings/net.lm2#L42757)
- [`net\sys_timeouts_init`](../../docs/core_catalog/bindings/net.lm2#L42758)
- [`net\sys_timeouts_sleeptime`](../../docs/core_catalog/bindings/net.lm2#L42759)
- [`net\sys_untimeout`](../../docs/core_catalog/bindings/net.lm2#L42760)

### Byte order

Conversions translate integers between host byte order and network representation.

`x` — An integer word to convert between host and network byte order; htons handles 16 bits and htonl handles 32.

- [`net\lwip_htonl`](../../docs/core_catalog/bindings/net.lm2#L42458)
- [`net\lwip_htons`](../../docs/core_catalog/bindings/net.lm2#L42459)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
