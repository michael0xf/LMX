# Буферы, таймеры и системные службы

Буферы, таймеры и системные службы — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Сетевому циклу нужны буферы, очереди, таймеры и сведения об ошибках. Эти операции обслуживают общую инфраструктуру обмена: выделяют состояние, планируют время следующего шага и освобождают завершённые ресурсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4310) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19968) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9234) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-runtime"></a>
## Буферы, таймеры и системные службы

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

`details`, `result`, `err` — Details задаёт сообщение Cute Net failure; result проверяется через is_error. Err — код lwIP для преобразования в errno или текст. Success и запрос версии ENet аргументов не принимают.

- [`net\cn_error_failure`](../../docs/core_catalog/bindings/net.lm2#L4654)
- [`net\cn_error_success`](../../docs/core_catalog/bindings/net.lm2#L4521)
- [`net\cn_is_error`](../../docs/core_catalog/bindings/net.lm2#L4558)
- [`net\enet_linked_version`](../../docs/core_catalog/bindings/net.lm2#L9637) — Получить версию подключённой библиотеки ENet.
- [`net\err_to_errno`](../../docs/core_catalog/bindings/net.lm2#L22615)
- [`net\lwip_strerr`](../../docs/core_catalog/bindings/net.lm2#L22620)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `version`, `inits` | Version задаёт версию ENet API; inits содержит callbacks выделения/освобождения памяти и обработки нехватки памяти. |
| `ifindex`, `ifname`, `result`, `bufsize`, `number`, `buffer`, `token`, `n` | Index-to-name записывает ifname, name-to-index читает его. Itoa форматирует number в result ёмкостью bufsize байтов. Strnstr/strnistr ищет token в первых n байтах buffer. |
| `head`, `tail`, `buf`, `dataptr`, `len`, `size` | Head/tail соединяют netbuf-цепочки. Data возвращает указатель текущего участка через dataptr и его длину через len; ref связывает buf с size байтами dataptr. First/next меняет текущий участок. |
| `proto`, `name`, `sys` | Proto/sys содержит выводимые счётчики; name задаёт подпись группы протокола. |
| `sem`, `mutex`, `count`, `timeout`, `ms`, `pval` | Sem/mutex — объект синхронизации; count задаёт начальное состояние semaphore. Timeout и ms измеряются в миллисекундах; нулевой timeout ждёт без ограничения. Unprotect восстанавливает состояние pval, полученное от protect. |

- [`net\enet_deinitialize`](../../docs/core_catalog/bindings/net.lm2#L9881) — Завершить работу ENet во всём процессе.
- [`net\enet_initialize`](../../docs/core_catalog/bindings/net.lm2#L9877)
- [`net\enet_initialize_with_callbacks`](../../docs/core_catalog/bindings/net.lm2#L9622)
- [`net\lwip_fuzz_rand`](../../docs/core_catalog/bindings/net.lm2#L22482)
- [`net\lwip_if_indextoname`](../../docs/core_catalog/bindings/net.lm2#L22467)
- [`net\lwip_if_nametoindex`](../../docs/core_catalog/bindings/net.lm2#L23100)
- [`net\lwip_init`](../../docs/core_catalog/bindings/net.lm2#L24474)
- [`net\lwip_itoa`](../../docs/core_catalog/bindings/net.lm2#L21801)
- [`net\lwip_strnistr`](../../docs/core_catalog/bindings/net.lm2#L21369)
- [`net\lwip_strnstr`](../../docs/core_catalog/bindings/net.lm2#L21374)
- [`net\netbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L23048)
- [`net\netbuf_data`](../../docs/core_catalog/bindings/net.lm2#L22768)
- [`net\netbuf_delete`](../../docs/core_catalog/bindings/net.lm2#L22741)
- [`net\netbuf_first`](../../docs/core_catalog/bindings/net.lm2#L22746)
- [`net\netbuf_new`](../../docs/core_catalog/bindings/net.lm2#L22497)
- [`net\netbuf_next`](../../docs/core_catalog/bindings/net.lm2#L22756)
- [`net\netbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L21470)
- [`net\stats_display`](../../docs/core_catalog/bindings/net.lm2#L22527)
- [`net\stats_display_proto`](../../docs/core_catalog/bindings/net.lm2#L24215)
- [`net\stats_display_sys`](../../docs/core_catalog/bindings/net.lm2#L24293)
- [`net\stats_init`](../../docs/core_catalog/bindings/net.lm2#L22532)
- [`net\sys_arch_protect`](../../docs/core_catalog/bindings/net.lm2#L22537)
- [`net\sys_arch_sem_wait`](../../docs/core_catalog/bindings/net.lm2#L22021) — Блокировать поток в ожидании сигнала семафора.
- [`net\sys_arch_unprotect`](../../docs/core_catalog/bindings/net.lm2#L22645)
- [`net\sys_init`](../../docs/core_catalog/bindings/net.lm2#L24490) — Вызвать `sys_init()` до остальных операций.
- [`net\sys_jiffies`](../../docs/core_catalog/bindings/net.lm2#L22547) — Получить число тиков с момента включения.
- [`net\sys_msleep`](../../docs/core_catalog/bindings/net.lm2#L24335) — Приостановить выполнение на указанное число миллисекунд.
- [`net\sys_mutex_lock`](../../docs/core_catalog/bindings/net.lm2#L23286) — Блокировать поток до возможности захватить mutex.
- [`net\sys_mutex_new`](../../docs/core_catalog/bindings/net.lm2#L23291) — Создать mutex.
- [`net\sys_mutex_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L23296) — Сделать mutex недействительным, чтобы `sys_mutex_valid()` возвращал 0.
- [`net\sys_mutex_unlock`](../../docs/core_catalog/bindings/net.lm2#L23301) — Освободить mutex, захваченный через `sys_mutex_lock()`.
- [`net\sys_mutex_valid`](../../docs/core_catalog/bindings/net.lm2#L23306) — Вернуть 1 для действительного mutex и 0 для недействительного.
- [`net\sys_now`](../../docs/core_catalog/bindings/net.lm2#L22552) — Получить текущее время в миллисекундах на основе `sys_jiffies`.
- [`net\sys_sem_new`](../../docs/core_catalog/bindings/net.lm2#L22162) — Создать семафор.
- [`net\sys_sem_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L24230) — Сделать семафор недействительным, чтобы `sys_sem_valid()` возвращал 0.
- [`net\sys_sem_signal`](../../docs/core_catalog/bindings/net.lm2#L24235)
- [`net\sys_sem_valid`](../../docs/core_catalog/bindings/net.lm2#L24240) — Вернуть 1 для действительного семафора и 0 для недействительного.

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `size`, `count`, `memory`, `mem`, `m` | Malloc/calloc выделяет size байтов либо count элементов по size байтов. Trim меняет размер mem; free освобождает соответствующий участок memory/mem/m. |
| `type`, `file`, `line` | Memp type выбирает pool объектов фиксированного размера; file/line отмечают место выделения для диагностики. |
| `buf`, `mutex`, `sem` | Buf — netbuf, для которого alloc/free создаёт/освобождает payload. Mutex/sem — освобождаемый объект синхронизации. |
| `name`, `index` | Stats_display читает статистику mem; name подписывает память, index выбирает номер pool. |

- [`net\enet_free`](../../docs/core_catalog/bindings/net.lm2#L9706)
- [`net\enet_malloc`](../../docs/core_catalog/bindings/net.lm2#L9846)
- [`net\mem_calloc`](../../docs/core_catalog/bindings/net.lm2#L22605)
- [`net\mem_free`](../../docs/core_catalog/bindings/net.lm2#L23240)
- [`net\mem_free_callback`](../../docs/core_catalog/bindings/net.lm2#L23184)
- [`net\mem_init`](../../docs/core_catalog/bindings/net.lm2#L24476)
- [`net\mem_malloc`](../../docs/core_catalog/bindings/net.lm2#L22655)
- [`net\mem_trim`](../../docs/core_catalog/bindings/net.lm2#L20894)
- [`net\memp_free`](../../docs/core_catalog/bindings/net.lm2#L20393)
- [`net\memp_init`](../../docs/core_catalog/bindings/net.lm2#L24478)
- [`net\memp_malloc`](../../docs/core_catalog/bindings/net.lm2#L22665)
- [`net\memp_malloc_fn`](../../docs/core_catalog/bindings/net.lm2#L20406)
- [`net\netbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L21847)
- [`net\netbuf_free`](../../docs/core_catalog/bindings/net.lm2#L22751)
- [`net\stats_display_mem`](../../docs/core_catalog/bindings/net.lm2#L23251)
- [`net\stats_display_memp`](../../docs/core_catalog/bindings/net.lm2#L20568)
- [`net\sys_mutex_free`](../../docs/core_catalog/bindings/net.lm2#L23281)
- [`net\sys_sem_free`](../../docs/core_catalog/bindings/net.lm2#L24225)

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `list`, `position`, `data`, `dataFirst`, `dataLast` | List — ENet-список. Insert помещает data перед position; move переносит диапазон dataFirst…dataLast перед position. Remove удаляет элемент position. |
| `mbox`, `size`, `msg`, `timeout` | Mbox — очередь сообщений ёмкостью size элементов. Post передаёт указатель msg; fetch возвращает его через msg. Timeout — миллисекунды ожидания, ноль означает неограниченное ожидание. |

- [`net\enet_list_clear`](../../docs/core_catalog/bindings/net.lm2#L9731)
- [`net\enet_list_insert`](../../docs/core_catalog/bindings/net.lm2#L9279)
- [`net\enet_list_move`](../../docs/core_catalog/bindings/net.lm2#L9345)
- [`net\enet_list_remove`](../../docs/core_catalog/bindings/net.lm2#L9658)
- [`net\enet_list_size`](../../docs/core_catalog/bindings/net.lm2#L9736)
- [`net\sys_arch_mbox_fetch`](../../docs/core_catalog/bindings/net.lm2#L21668) — Блокировать поток до поступления сообщения в почтовый ящик, но не дольше `timeout` миллисекунд, аналогично `sys_arch_sem_wait()`.
- [`net\sys_arch_mbox_tryfetch`](../../docs/core_catalog/bindings/net.lm2#L23215) — Получить сообщение как в `sys_arch_mbox_fetch`; если очередь пуста, немедленно вернуть `SYS_MBOX_EMPTY`.
- [`net\sys_mbox_free`](../../docs/core_catalog/bindings/net.lm2#L23194)
- [`net\sys_mbox_new`](../../docs/core_catalog/bindings/net.lm2#L20557) — Создать пустой почтовый ящик вместимостью до `size` элементов.
- [`net\sys_mbox_post`](../../docs/core_catalog/bindings/net.lm2#L23220) — Поместить сообщение в `mbox`; при заполнении ждать свободного места. Допустимо из задач, но не из ISR.
- [`net\sys_mbox_set_invalid`](../../docs/core_catalog/bindings/net.lm2#L23199) — Сделать почтовый ящик недействительным, чтобы `sys_mbox_valid()` возвращал 0.
- [`net\sys_mbox_trypost`](../../docs/core_catalog/bindings/net.lm2#L23225) — Попытаться отправить сообщение в `mbox`; при заполненной очереди операция может завершиться неудачей.
- [`net\sys_mbox_trypost_fromisr`](../../docs/core_catalog/bindings/net.lm2#L23230) — Попытаться отправить сообщение в `mbox`; при заполненной очереди операция может завершиться неудачей.
- [`net\sys_mbox_valid`](../../docs/core_catalog/bindings/net.lm2#L23204) — Вернуть 1 для действительного почтового ящика и 0 для недействительного.

<a id="example-capi_7c035c48814806b1"></a>
#### Пример: `net\enet_list_size`

Подсчёт трёх узлов в инициализированном списке ENet.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_arg1` | Живой `ENetList`, инициализированный через `enet_list_clear`, с тремя различными живыми `ENetListNode`, вставленными перед сторожевым узлом. |

Условия примера:

- Каждый узел вставлен один раз и принадлежит этому списку. Во время подсчёта пример не меняет список.
- Список заимствует хранилище узлов и не освобождает их. Сторожевой узел и все связанные узлы должны жить до удаления или очистки примера.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_enet.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/systems_enet.help.lmx#L63)


### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

| Аргументы | Назначение и применение |
| --- | --- |
| `newTimeBase`, `msecs`, `handler`, `arg`, `handler_name` | NewTimeBase задаёт часы ENet в миллисекундах. Timeout назначает handler(arg) через msecs миллисекунд; untimeout отменяет ту же пару. Handler_name — диагностическое имя; cyclic_timer получает описание циклического таймера как arg. |
| `s1`, `s2`, `len` | Memcmp_consttime сравнивает len байтов двух участков s1/s2. |

- [`net\enet_time_get`](../../docs/core_catalog/bindings/net.lm2#L9647)
- [`net\enet_time_set`](../../docs/core_catalog/bindings/net.lm2#L9868) — Задать текущее календарное время в миллисекундах.
- [`net\lwip_cyclic_timer`](../../docs/core_catalog/bindings/net.lm2#L22731)
- [`net\lwip_memcmp_consttime`](../../docs/core_catalog/bindings/net.lm2#L21386)
- [`net\sys_check_timeouts`](../../docs/core_catalog/bindings/net.lm2#L22542)
- [`net\sys_restart_timeouts`](../../docs/core_catalog/bindings/net.lm2#L24492)
- [`net\sys_timeout`](../../docs/core_catalog/bindings/net.lm2#L22351)
- [`net\sys_timeout_debug`](../../docs/core_catalog/bindings/net.lm2#L22365)
- [`net\sys_timeouts_get_next_timeout`](../../docs/core_catalog/bindings/net.lm2#L22557)
- [`net\sys_timeouts_init`](../../docs/core_catalog/bindings/net.lm2#L24494)
- [`net\sys_timeouts_sleeptime`](../../docs/core_catalog/bindings/net.lm2#L22562)
- [`net\sys_untimeout`](../../docs/core_catalog/bindings/net.lm2#L20333)

### Порядок байтов

Преобразования переводят целое значение между порядком байтов узла и сетевым представлением.

`x` — Целое слово для преобразования между host и network byte order; htons обрабатывает 16 бит, htonl — 32.

- [`net\lwip_htonl`](../../docs/core_catalog/bindings/net.lm2#L24355)
- [`net\lwip_htons`](../../docs/core_catalog/bindings/net.lm2#L24324)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
