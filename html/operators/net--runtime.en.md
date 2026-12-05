# Buffers, timers and system services

Buffers, timers and system services — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx) |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | [Catalog](../../docs/core_catalog/catalog/control_extra_lwip.lmx) |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_enet.lmx) |

<a id="purpose-runtime"></a>
## Buffers, timers and system services

- [`net\cn_error_failure`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L193)
- [`net\cn_error_success`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L194)
- [`net\cn_is_error`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L222)
- [`net\enet_deinitialize`](../../docs/core_catalog/catalog/systems_enet.lmx#L81) — Shuts down ENet globally.
- [`net\enet_free`](../../docs/core_catalog/catalog/systems_enet.lmx#L82)
- [`net\enet_initialize`](../../docs/core_catalog/catalog/systems_enet.lmx#L97)
- [`net\enet_initialize_with_callbacks`](../../docs/core_catalog/catalog/systems_enet.lmx#L98)
- [`net\enet_linked_version`](../../docs/core_catalog/catalog/systems_enet.lmx#L99) — Gives the linked version of the ENet library.
- [`net\enet_list_clear`](../../docs/core_catalog/catalog/systems_enet.lmx#L102)
- [`net\enet_list_insert`](../../docs/core_catalog/catalog/systems_enet.lmx#L106)
- [`net\enet_list_move`](../../docs/core_catalog/catalog/systems_enet.lmx#L107)
- [`net\enet_list_remove`](../../docs/core_catalog/catalog/systems_enet.lmx#L110)
- [`net\enet_list_size`](../../docs/core_catalog/catalog/systems_enet.lmx#L111)
- [`net\enet_malloc`](../../docs/core_catalog/catalog/systems_enet.lmx#L112)
- [`net\enet_time_get`](../../docs/core_catalog/catalog/systems_enet.lmx#L156)
- [`net\enet_time_set`](../../docs/core_catalog/catalog/systems_enet.lmx#L157) — Sets the current wall-time in milliseconds.
- [`net\err_to_errno`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L539)
- [`net\lwip_cyclic_timer`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L847)
- [`net\lwip_fuzz_rand`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L851)
- [`net\lwip_htonl`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L858)
- [`net\lwip_htons`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L860)
- [`net\lwip_if_indextoname`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L862)
- [`net\lwip_if_nametoindex`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L863)
- [`net\lwip_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L867)
- [`net\lwip_itoa`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L874)
- [`net\lwip_memcmp_consttime`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L876)
- [`net\lwip_strerr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L895)
- [`net\lwip_strnistr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L899)
- [`net\lwip_strnstr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L900)
- [`net\mem_calloc`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L907)
- [`net\mem_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L908)
- [`net\mem_free_callback`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L909)
- [`net\mem_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L910)
- [`net\mem_malloc`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L911)
- [`net\mem_trim`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L912)
- [`net\memp_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L913)
- [`net\memp_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L914)
- [`net\memp_malloc`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L915)
- [`net\memp_malloc_fn`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L917)
- [`net\netbuf_alloc`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L957)
- [`net\netbuf_chain`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L958)
- [`net\netbuf_data`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L961)
- [`net\netbuf_delete`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L962)
- [`net\netbuf_first`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L965)
- [`net\netbuf_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L966)
- [`net\netbuf_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L970)
- [`net\netbuf_next`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L971)
- [`net\netbuf_ref`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L972)
- [`net\stats_display`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1240)
- [`net\stats_display_mem`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1244)
- [`net\stats_display_memp`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1246)
- [`net\stats_display_proto`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1248)
- [`net\stats_display_sys`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1250)
- [`net\stats_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1252)
- [`net\sys_arch_mbox_fetch`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1254) — Blocks the thread until a message arrives in the mailbox, but does not block the thread longer than "timeout" milliseconds (similar to the sys_arch_sem_wait() function).
- [`net\sys_arch_mbox_tryfetch`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1255) — This is similar to sys_arch_mbox_fetch, however if a message is not present in the mailbox, it immediately returns with the code SYS_MBOX_EMPTY.
- [`net\sys_arch_protect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1256)
- [`net\sys_arch_sem_wait`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1257) — Blocks the thread while waiting for the semaphore to be signaled.
- [`net\sys_arch_unprotect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1259)
- [`net\sys_check_timeouts`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1260)
- [`net\sys_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1261) — sys_init() must be called before anything else.
- [`net\sys_jiffies`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1262) — Ticks/jiffies since power up.
- [`net\sys_mbox_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1264)
- [`net\sys_mbox_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1266) — Creates an empty mailbox for maximum "size" elements.
- [`net\sys_mbox_post`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1268) — Post a message to an mbox - may not fail -> blocks if full, only to be used from tasks NOT from ISR!
- [`net\sys_mbox_set_invalid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1270) — Invalidate a mailbox so that sys_mbox_valid() returns 0.
- [`net\sys_mbox_trypost`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1274) — Try to post a message to an mbox - may fail if full.
- [`net\sys_mbox_trypost_fromisr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1276) — Try to post a message to an mbox - may fail if full.
- [`net\sys_mbox_valid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1277) — Returns 1 if the mailbox is valid, 0 if it is not valid.
- [`net\sys_msleep`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1280) — Sleep for specified number of ms
- [`net\sys_mutex_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1282)
- [`net\sys_mutex_lock`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1284) — Blocks the thread until the mutex can be grabbed.
- [`net\sys_mutex_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1286) — Create a new mutex.
- [`net\sys_mutex_set_invalid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1288) — Invalidate a mutex so that sys_mutex_valid() returns 0.
- [`net\sys_mutex_unlock`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1290) — Releases the mutex previously locked through 'sys_mutex_lock()'.
- [`net\sys_mutex_valid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1292) — Returns 1 if the mutes is valid, 0 if it is not valid.
- [`net\sys_now`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1294) — Returns the current time in milliseconds, may be the same as sys_jiffies or at least based on it.
- [`net\sys_restart_timeouts`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1295)
- [`net\sys_sem_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1296)
- [`net\sys_sem_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1298) — Create a new semaphore Creates a new semaphore.
- [`net\sys_sem_set_invalid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1300) — Invalidate a semaphore so that sys_sem_valid() returns 0.
- [`net\sys_sem_signal`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1303)
- [`net\sys_sem_valid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1305) — Returns 1 if the semaphore is valid, 0 if it is not valid.
- [`net\sys_timeout`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1311)
- [`net\sys_timeout_debug`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1313)
- [`net\sys_timeouts_get_next_timeout`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1315)
- [`net\sys_timeouts_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1316)
- [`net\sys_timeouts_sleeptime`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1317)
- [`net\sys_untimeout`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1318)

<a id="example-capi_7c035c48814806b1"></a>
### Example: `net\enet_list_size`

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

[Example and result check](../../docs/core_catalog/bindings/systems_enet.help.lmx)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
