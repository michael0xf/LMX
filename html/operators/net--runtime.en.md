# Buffers, timers and system services

Buffers, timers and system services — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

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

- `net\cn_error_failure`
- `net\cn_error_success`
- `net\cn_is_error`
- `net\enet_linked_version` — Gives the linked version of the ENet library.
- `net\err_to_errno`
- `net\lwip_strerr`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\enet_deinitialize` — Shuts down ENet globally.
- `net\enet_initialize`
- `net\enet_initialize_with_callbacks`
- `net\lwip_fuzz_rand`
- `net\lwip_if_indextoname`
- `net\lwip_if_nametoindex`
- `net\lwip_init`
- `net\lwip_itoa`
- `net\lwip_strnistr`
- `net\lwip_strnstr`
- `net\netbuf_chain`
- `net\netbuf_data`
- `net\netbuf_delete`
- `net\netbuf_first`
- `net\netbuf_new`
- `net\netbuf_next`
- `net\netbuf_ref`
- `net\stats_display`
- `net\stats_display_proto`
- `net\stats_display_sys`
- `net\stats_init`
- `net\sys_arch_protect`
- `net\sys_arch_sem_wait` — Blocks the thread while waiting for the semaphore to be signaled.
- `net\sys_arch_unprotect`
- `net\sys_init` — sys_init() must be called before anything else.
- `net\sys_jiffies` — Ticks/jiffies since power up.
- `net\sys_msleep` — Sleep for specified number of ms
- `net\sys_mutex_lock` — Blocks the thread until the mutex can be grabbed.
- `net\sys_mutex_new` — Create a new mutex.
- `net\sys_mutex_set_invalid` — Invalidate a mutex so that sys_mutex_valid() returns 0.
- `net\sys_mutex_unlock` — Releases the mutex previously locked through 'sys_mutex_lock()'.
- `net\sys_mutex_valid` — Returns 1 if the mutes is valid, 0 if it is not valid.
- `net\sys_now` — Returns the current time in milliseconds, may be the same as sys_jiffies or at least based on it.
- `net\sys_sem_new` — Create a new semaphore Creates a new semaphore.
- `net\sys_sem_set_invalid` — Invalidate a semaphore so that sys_sem_valid() returns 0.
- `net\sys_sem_signal`
- `net\sys_sem_valid` — Returns 1 if the semaphore is valid, 0 if it is not valid.

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

- `net\enet_free`
- `net\enet_malloc`
- `net\mem_calloc`
- `net\mem_free`
- `net\mem_free_callback`
- `net\mem_init`
- `net\mem_malloc`
- `net\mem_trim`
- `net\memp_free`
- `net\memp_init`
- `net\memp_malloc`
- `net\memp_malloc_fn`
- `net\netbuf_alloc`
- `net\netbuf_free`
- `net\stats_display_mem`
- `net\stats_display_memp`
- `net\sys_mutex_free`
- `net\sys_sem_free`

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

- `net\enet_list_clear`
- `net\enet_list_insert`
- `net\enet_list_move`
- `net\enet_list_remove`
- `net\enet_list_size`
- `net\sys_arch_mbox_fetch` — Blocks the thread until a message arrives in the mailbox, but does not block the thread longer than "timeout" milliseconds (similar to the sys_arch_sem_wait() function).
- `net\sys_arch_mbox_tryfetch` — This is similar to sys_arch_mbox_fetch, however if a message is not present in the mailbox, it immediately returns with the code SYS_MBOX_EMPTY.
- `net\sys_mbox_free`
- `net\sys_mbox_new` — Creates an empty mailbox for maximum "size" elements.
- `net\sys_mbox_post` — Post a message to an mbox - may not fail -> blocks if full, only to be used from tasks NOT from ISR!
- `net\sys_mbox_set_invalid` — Invalidate a mailbox so that sys_mbox_valid() returns 0.
- `net\sys_mbox_trypost` — Try to post a message to an mbox - may fail if full.
- `net\sys_mbox_trypost_fromisr` — Try to post a message to an mbox - may fail if full.
- `net\sys_mbox_valid` — Returns 1 if the mailbox is valid, 0 if it is not valid.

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

- `net\enet_time_get`
- `net\enet_time_set` — Sets the current wall-time in milliseconds.
- `net\lwip_cyclic_timer`
- `net\lwip_memcmp_consttime`
- `net\sys_check_timeouts`
- `net\sys_restart_timeouts`
- `net\sys_timeout`
- `net\sys_timeout_debug`
- `net\sys_timeouts_get_next_timeout`
- `net\sys_timeouts_init`
- `net\sys_timeouts_sleeptime`
- `net\sys_untimeout`

### Byte order

Conversions translate integers between host byte order and network representation.

- `net\lwip_htonl`
- `net\lwip_htons`

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
