# Буферы, таймеры и системные службы

Буферы, таймеры и системные службы — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

Сетевому циклу нужны буферы, очереди, таймеры и сведения об ошибках. Эти операции обслуживают общую инфраструктуру обмена: выделяют состояние, планируют время следующего шага и освобождают завершённые ресурсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-runtime"></a>
## Буферы, таймеры и системные службы

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

- `net\cn_error_failure`
- `net\cn_error_success`
- `net\cn_is_error`
- `net\enet_linked_version` — Получить версию подключённой библиотеки ENet.
- `net\err_to_errno`
- `net\lwip_strerr`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\enet_deinitialize` — Завершить работу ENet во всём процессе.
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
- `net\sys_arch_sem_wait` — Блокировать поток в ожидании сигнала семафора.
- `net\sys_arch_unprotect`
- `net\sys_init` — Вызвать `sys_init()` до остальных операций.
- `net\sys_jiffies` — Получить число тиков с момента включения.
- `net\sys_msleep` — Приостановить выполнение на указанное число миллисекунд.
- `net\sys_mutex_lock` — Блокировать поток до возможности захватить mutex.
- `net\sys_mutex_new` — Создать mutex.
- `net\sys_mutex_set_invalid` — Сделать mutex недействительным, чтобы `sys_mutex_valid()` возвращал 0.
- `net\sys_mutex_unlock` — Освободить mutex, захваченный через `sys_mutex_lock()`.
- `net\sys_mutex_valid` — Вернуть 1 для действительного mutex и 0 для недействительного.
- `net\sys_now` — Получить текущее время в миллисекундах на основе `sys_jiffies`.
- `net\sys_sem_new` — Создать семафор.
- `net\sys_sem_set_invalid` — Сделать семафор недействительным, чтобы `sys_sem_valid()` возвращал 0.
- `net\sys_sem_signal`
- `net\sys_sem_valid` — Вернуть 1 для действительного семафора и 0 для недействительного.

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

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

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

- `net\enet_list_clear`
- `net\enet_list_insert`
- `net\enet_list_move`
- `net\enet_list_remove`
- `net\enet_list_size`
- `net\sys_arch_mbox_fetch` — Блокировать поток до поступления сообщения в почтовый ящик, но не дольше `timeout` миллисекунд, аналогично `sys_arch_sem_wait()`.
- `net\sys_arch_mbox_tryfetch` — Получить сообщение как в `sys_arch_mbox_fetch`; если очередь пуста, немедленно вернуть `SYS_MBOX_EMPTY`.
- `net\sys_mbox_free`
- `net\sys_mbox_new` — Создать пустой почтовый ящик вместимостью до `size` элементов.
- `net\sys_mbox_post` — Поместить сообщение в `mbox`; при заполнении ждать свободного места. Допустимо из задач, но не из ISR.
- `net\sys_mbox_set_invalid` — Сделать почтовый ящик недействительным, чтобы `sys_mbox_valid()` возвращал 0.
- `net\sys_mbox_trypost` — Попытаться отправить сообщение в `mbox`; при заполненной очереди операция может завершиться неудачей.
- `net\sys_mbox_trypost_fromisr` — Попытаться отправить сообщение в `mbox`; при заполненной очереди операция может завершиться неудачей.
- `net\sys_mbox_valid` — Вернуть 1 для действительного почтового ящика и 0 для недействительного.

<a id="example-capi_7c035c48814806b1"></a>
#### Пример: `net\enet_list_size`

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

[Пример на LMX](../../docs/core_catalog/bindings/systems_enet.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/systems_enet.help.lmx#L62)


### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

- `net\enet_time_get`
- `net\enet_time_set` — Задать текущее календарное время в миллисекундах.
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

### Порядок байтов

Преобразования переводят целое значение между порядком байтов узла и сетевым представлением.

- `net\lwip_htonl`
- `net\lwip_htons`

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
