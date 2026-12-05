# Буферы, таймеры и системные службы

Буферы, таймеры и системные службы — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx) |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | [Каталог](../../docs/core_catalog/catalog/control_extra_lwip.lmx) |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_enet.lmx) |

<a id="purpose-runtime"></a>
## Буферы, таймеры и системные службы

- [`net\cn_error_failure`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L193)
- [`net\cn_error_success`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L194)
- [`net\cn_is_error`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L222)
- [`net\enet_deinitialize`](../../docs/core_catalog/catalog/systems_enet.lmx#L81) — Завершить работу ENet во всём процессе.
- [`net\enet_free`](../../docs/core_catalog/catalog/systems_enet.lmx#L82)
- [`net\enet_initialize`](../../docs/core_catalog/catalog/systems_enet.lmx#L97)
- [`net\enet_initialize_with_callbacks`](../../docs/core_catalog/catalog/systems_enet.lmx#L98)
- [`net\enet_linked_version`](../../docs/core_catalog/catalog/systems_enet.lmx#L99) — Получить версию подключённой библиотеки ENet.
- [`net\enet_list_clear`](../../docs/core_catalog/catalog/systems_enet.lmx#L102)
- [`net\enet_list_insert`](../../docs/core_catalog/catalog/systems_enet.lmx#L106)
- [`net\enet_list_move`](../../docs/core_catalog/catalog/systems_enet.lmx#L107)
- [`net\enet_list_remove`](../../docs/core_catalog/catalog/systems_enet.lmx#L110)
- [`net\enet_list_size`](../../docs/core_catalog/catalog/systems_enet.lmx#L111)
- [`net\enet_malloc`](../../docs/core_catalog/catalog/systems_enet.lmx#L112)
- [`net\enet_time_get`](../../docs/core_catalog/catalog/systems_enet.lmx#L156)
- [`net\enet_time_set`](../../docs/core_catalog/catalog/systems_enet.lmx#L157) — Задать текущее календарное время в миллисекундах.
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
- [`net\sys_arch_mbox_fetch`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1254) — Блокировать поток до поступления сообщения в почтовый ящик, но не дольше `timeout` миллисекунд, аналогично `sys_arch_sem_wait()`.
- [`net\sys_arch_mbox_tryfetch`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1255) — Получить сообщение как в `sys_arch_mbox_fetch`; если очередь пуста, немедленно вернуть `SYS_MBOX_EMPTY`.
- [`net\sys_arch_protect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1256)
- [`net\sys_arch_sem_wait`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1257) — Блокировать поток в ожидании сигнала семафора.
- [`net\sys_arch_unprotect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1259)
- [`net\sys_check_timeouts`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1260)
- [`net\sys_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1261) — Вызвать `sys_init()` до остальных операций.
- [`net\sys_jiffies`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1262) — Получить число тиков с момента включения.
- [`net\sys_mbox_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1264)
- [`net\sys_mbox_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1266) — Создать пустой почтовый ящик вместимостью до `size` элементов.
- [`net\sys_mbox_post`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1268) — Поместить сообщение в `mbox`; при заполнении ждать свободного места. Допустимо из задач, но не из ISR.
- [`net\sys_mbox_set_invalid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1270) — Сделать почтовый ящик недействительным, чтобы `sys_mbox_valid()` возвращал 0.
- [`net\sys_mbox_trypost`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1274) — Попытаться отправить сообщение в `mbox`; при заполненной очереди операция может завершиться неудачей.
- [`net\sys_mbox_trypost_fromisr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1276) — Попытаться отправить сообщение в `mbox`; при заполненной очереди операция может завершиться неудачей.
- [`net\sys_mbox_valid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1277) — Вернуть 1 для действительного почтового ящика и 0 для недействительного.
- [`net\sys_msleep`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1280) — Приостановить выполнение на указанное число миллисекунд.
- [`net\sys_mutex_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1282)
- [`net\sys_mutex_lock`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1284) — Блокировать поток до возможности захватить mutex.
- [`net\sys_mutex_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1286) — Создать mutex.
- [`net\sys_mutex_set_invalid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1288) — Сделать mutex недействительным, чтобы `sys_mutex_valid()` возвращал 0.
- [`net\sys_mutex_unlock`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1290) — Освободить mutex, захваченный через `sys_mutex_lock()`.
- [`net\sys_mutex_valid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1292) — Вернуть 1 для действительного mutex и 0 для недействительного.
- [`net\sys_now`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1294) — Получить текущее время в миллисекундах на основе `sys_jiffies`.
- [`net\sys_restart_timeouts`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1295)
- [`net\sys_sem_free`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1296)
- [`net\sys_sem_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1298) — Создать семафор.
- [`net\sys_sem_set_invalid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1300) — Сделать семафор недействительным, чтобы `sys_sem_valid()` возвращал 0.
- [`net\sys_sem_signal`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1303)
- [`net\sys_sem_valid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1305) — Вернуть 1 для действительного семафора и 0 для недействительного.
- [`net\sys_timeout`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1311)
- [`net\sys_timeout_debug`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1313)
- [`net\sys_timeouts_get_next_timeout`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1315)
- [`net\sys_timeouts_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1316)
- [`net\sys_timeouts_sleeptime`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1317)
- [`net\sys_untimeout`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1318)

<a id="example-capi_7c035c48814806b1"></a>
### Пример: `net\enet_list_size`

Подсчёт трёх узлов в инициализированном списке ENet.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_arg1` | Живой `ENetList`, инициализированный через `enet_list_clear`, с тремя различными живыми `ENetListNode`, вставленными перед сторожевым узлом. |

Условия примера:

- Каждый узел вставлен один раз и принадлежит этому списку. Во время подсчёта пример не меняет список.
- Список заимствует хранилище узлов и не освобождает их. Сторожевой узел и все связанные узлы должны жить до удаления или очистки примера.

В проверке примера ожидается: `3`.

[Пример и проверка результата](../../docs/core_catalog/bindings/systems_enet.help.lmx)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
