# Buffers, timers and system services

Buffers, timers and system services — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A network loop needs buffers, queues, timers and error information. These operations manage shared communication infrastructure: allocate state, schedule the next step and release completed resources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-runtime"></a>
## Buffers, timers and system services

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

`details`, `result`, `err` — Details supplies a Cute Net failure message; is_error tests result. Err is a lwIP code to convert to errno or text. Success and the ENet version query take no arguments.

- [`net\cn_error_failure`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L661)
- [`net\cn_error_success`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L673)
- [`net\cn_is_error`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L707)
- [`net\enet_linked_version`](../../docs/core_catalog/bindings/systems_enet.lm3#L955) — Gives the linked version of the ENet library.
- [`net\err_to_errno`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5653)
- [`net\lwip_strerr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7280)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `version`, `inits` | Version selects the ENet API version; inits supplies allocation, deallocation, and out-of-memory callbacks. |
| `ifindex`, `ifname`, `result`, `bufsize`, `number`, `buffer`, `token`, `n` | Index-to-name writes ifname; name-to-index reads it. Itoa formats number into result with bufsize-byte capacity. Strnstr/strnistr searches for token within the first n bytes of buffer. |
| `head`, `tail`, `buf`, `dataptr`, `len`, `size` | Head/tail joins netbuf chains. Data returns the current span through dataptr and its length through len; ref references size bytes at dataptr from buf. First/next changes the current span. |
| `proto`, `name`, `sys` | Proto/sys holds the counters to print; name labels the protocol group. |
| `sem`, `mutex`, `count`, `timeout`, `ms`, `pval` | Sem/mutex is a synchronization object; count sets the initial semaphore state. Timeout and ms are milliseconds; zero timeout waits indefinitely. Unprotect restores pval returned by protect. |

- [`net\enet_deinitialize`](../../docs/core_catalog/bindings/systems_enet.lm3#L667) — Shuts down ENet globally.
- [`net\enet_initialize`](../../docs/core_catalog/bindings/systems_enet.lm3#L672)
- [`net\enet_initialize_with_callbacks`](../../docs/core_catalog/bindings/systems_enet.lm3#L942)
- [`net\lwip_fuzz_rand`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6833)
- [`net\lwip_if_indextoname`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6956)
- [`net\lwip_if_nametoindex`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6969)
- [`net\lwip_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4415)
- [`net\lwip_itoa`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7024)
- [`net\lwip_strnistr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7319)
- [`net\lwip_strnstr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7333)
- [`net\netbuf_chain`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7835)
- [`net\netbuf_data`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7848)
- [`net\netbuf_delete`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7862)
- [`net\netbuf_first`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7874)
- [`net\netbuf_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7898)
- [`net\netbuf_next`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7909)
- [`net\netbuf_ref`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7921)
- [`net\stats_display`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9565)
- [`net\stats_display_proto`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9615)
- [`net\stats_display_sys`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9628)
- [`net\stats_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9640)
- [`net\sys_arch_protect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9678)
- [`net\sys_arch_sem_wait`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9689) — Blocks the thread while waiting for the semaphore to be signaled.
- [`net\sys_arch_unprotect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9702)
- [`net\sys_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4455) — sys_init() must be called before anything else.
- [`net\sys_jiffies`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9725) — Ticks/jiffies since power up.
- [`net\sys_msleep`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9824) — Sleep for specified number of ms
- [`net\sys_mutex_lock`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9848) — Blocks the thread until the mutex can be grabbed.
- [`net\sys_mutex_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9860) — Create a new mutex.
- [`net\sys_mutex_set_invalid`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9872) — Invalidate a mutex so that sys_mutex_valid() returns 0.
- [`net\sys_mutex_unlock`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9884) — Releases the mutex previously locked through 'sys_mutex_lock()'.
- [`net\sys_mutex_valid`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9896) — Returns 1 if the mutes is valid, 0 if it is not valid.
- [`net\sys_now`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9908) — Returns the current time in milliseconds, may be the same as sys_jiffies or at least based on it.
- [`net\sys_sem_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9931) — Create a new semaphore Creates a new semaphore.
- [`net\sys_sem_set_invalid`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9944) — Invalidate a semaphore so that sys_sem_valid() returns 0.
- [`net\sys_sem_signal`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9956)
- [`net\sys_sem_valid`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9968) — Returns 1 if the semaphore is valid, 0 if it is not valid.

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

| Arguments | Purpose and use |
| --- | --- |
| `size`, `count`, `memory`, `mem`, `m` | Malloc/calloc allocates size bytes or count elements of size bytes. Trim resizes mem; free releases the corresponding memory/mem/m allocation. |
| `type`, `file`, `line` | Memp type selects a fixed-size object pool; file/line identifies the allocation site for diagnostics. |
| `buf`, `mutex`, `sem` | Buf is the netbuf whose payload alloc/free creates or releases. Mutex/sem is the synchronization object to release. |
| `name`, `index` | Stats_display reads mem statistics; name labels memory, and index identifies the pool. |

- [`net\enet_free`](../../docs/core_catalog/bindings/systems_enet.lm3#L747)
- [`net\enet_malloc`](../../docs/core_catalog/bindings/systems_enet.lm3#L1029)
- [`net\mem_calloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7392)
- [`net\mem_free`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7405)
- [`net\mem_free_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7417)
- [`net\mem_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4420)
- [`net\mem_malloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7429)
- [`net\mem_trim`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7441)
- [`net\memp_free`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7454)
- [`net\memp_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4425)
- [`net\memp_malloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7467)
- [`net\memp_malloc_fn`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7479)
- [`net\netbuf_alloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7822)
- [`net\netbuf_free`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7886)
- [`net\stats_display_mem`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9589)
- [`net\stats_display_memp`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9602)
- [`net\sys_mutex_free`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9836)
- [`net\sys_sem_free`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9919)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `list`, `position`, `data`, `dataFirst`, `dataLast` | List is an ENet list. Insert places data before position; move transfers dataFirst…dataLast before position. Remove removes the element at position. |
| `mbox`, `size`, `msg`, `timeout` | Mbox is a message queue with size-entry capacity. Post submits pointer msg; fetch returns it through msg. Timeout is milliseconds to wait; zero waits indefinitely. |

- [`net\enet_list_clear`](../../docs/core_catalog/bindings/systems_enet.lm3#L966)
- [`net\enet_list_insert`](../../docs/core_catalog/bindings/systems_enet.lm3#L978)
- [`net\enet_list_move`](../../docs/core_catalog/bindings/systems_enet.lm3#L991)
- [`net\enet_list_remove`](../../docs/core_catalog/bindings/systems_enet.lm3#L1005)
- [`net\enet_list_size`](../../docs/core_catalog/bindings/systems_enet.lm3#L1017)
- [`net\sys_arch_mbox_fetch`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9651) — Blocks the thread until a message arrives in the mailbox, but does not block the thread longer than "timeout" milliseconds (similar to the sys_arch_sem_wait() function).
- [`net\sys_arch_mbox_tryfetch`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9665) — This is similar to sys_arch_mbox_fetch, however if a message is not present in the mailbox, it immediately returns with the code SYS_MBOX_EMPTY.
- [`net\sys_mbox_free`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9736)
- [`net\sys_mbox_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9748) — Creates an empty mailbox for maximum "size" elements.
- [`net\sys_mbox_post`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9761) — Post a message to an mbox - may not fail -> blocks if full, only to be used from tasks NOT from ISR!
- [`net\sys_mbox_set_invalid`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9774) — Invalidate a mailbox so that sys_mbox_valid() returns 0.
- [`net\sys_mbox_trypost`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9786) — Try to post a message to an mbox - may fail if full.
- [`net\sys_mbox_trypost_fromisr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9799) — Try to post a message to an mbox - may fail if full.
- [`net\sys_mbox_valid`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9812) — Returns 1 if the mailbox is valid, 0 if it is not valid.

<a id="example-capi_7c035c48814806b1"></a>
#### Example: `net\enet_list_size`

Count three nodes in an initialized ENet list.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_enet\capi_7c035c48814806b1(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_arg1` | A live ENetList initialized by enet_list_clear, with three distinct live ENetListNode objects inserted before the sentinel. |

Conditions of this example:

- Each node is inserted only once and belongs to this list. The fixture does not modify the list during counting.
- The list borrows node storage and does not free nodes. Keep the sentinel and every linked node alive until removal or fixture cleanup.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/systems_enet.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/systems_enet.help.lmx#L62)


### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

| Arguments | Purpose and use |
| --- | --- |
| `newTimeBase`, `msecs`, `handler`, `arg`, `handler_name` | NewTimeBase sets the ENet clock in milliseconds. Timeout schedules handler(arg) after msecs milliseconds; untimeout cancels the same pair. Handler_name is a diagnostic label; cyclic_timer takes a cyclic-timer description as arg. |
| `s1`, `s2`, `len` | Memcmp_consttime compares len bytes of spans s1/s2. |

- [`net\enet_time_get`](../../docs/core_catalog/bindings/systems_enet.lm3#L1619)
- [`net\enet_time_set`](../../docs/core_catalog/bindings/systems_enet.lm3#L1630) — Sets the current wall-time in milliseconds.
- [`net\lwip_cyclic_timer`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6795)
- [`net\lwip_memcmp_consttime`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7051)
- [`net\sys_check_timeouts`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9714)
- [`net\sys_restart_timeouts`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4460)
- [`net\sys_timeout`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9996)
- [`net\sys_timeout_debug`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10010)
- [`net\sys_timeouts_get_next_timeout`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10025)
- [`net\sys_timeouts_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4465)
- [`net\sys_timeouts_sleeptime`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10036)
- [`net\sys_untimeout`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10047)

### Byte order

Conversions translate integers between host byte order and network representation.

`x` — An integer word to convert between host and network byte order; htons handles 16 bits and htonl handles 32.

- [`net\lwip_htonl`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6932)
- [`net\lwip_htons`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6944)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
