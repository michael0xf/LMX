# Соединения TCP

Соединения TCP — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

TCP предоставляет упорядоченный поток байтов. Клиент устанавливает соединение, сервер принимает его через слушающий endpoint; затем обработчики передают данные и подтверждают их потребление. Закрытие соединения и аварийный abort имеют разные последствия для незавершённого обмена.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-tcp"></a>
## Соединения TCP

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `allocator` | Conn/pcb хранит состояние TCP-соединения; allocator создаёт слои ALTCP. |
| `ipaddr`, `port`, `backlog` | Bind задаёт локальный адрес/порт, connect — удалённый. Backlog ограничивает очередь ещё не принятых соединений. |
| `accept`, `connected`, `err` | Accept и connected — callbacks принятия и завершения подключения. В listen_with_backlog_and_err err получает код ошибки. |

- [`net\altcp_abort`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4569)
- [`net\altcp_accept`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4581)
- [`net\altcp_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4607)
- [`net\altcp_close`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4621)
- [`net\altcp_connect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4633)
- [`net\altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4741)
- [`net\altcp_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4803)
- [`net\altcp_new_ip6`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4815)
- [`net\tcp_abort`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10060)
- [`net\tcp_accept`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10072)
- [`net\tcp_backlog_accepted`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10098)
- [`net\tcp_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10122)
- [`net\tcp_close`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10149)
- [`net\tcp_connect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10161)
- [`net\tcp_listen_with_backlog`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10253)
- [`net\tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10266)
- [`net\tcp_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10280)

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `tpcb`, `ip_type`, `local`, `s` | Conn/pcb выбирает соединение; wrap получает существующий tpcb, alloc — семейство ip_type. Local выбирает локальную или удалённую сторону запроса адреса/порта. S — TCP state для текстового представления. |
| `arg`, `id` | Arg связывает данные с callbacks или со слотом дополнительных данных id. У altcp_tcp_alloc arg не используется. |
| `err`, `poll`, `sent`, `interval` | Err/poll/sent устанавливают callbacks ошибки, периодического обслуживания и подтверждения отправленных байтов. Interval у poll задаёт число тактов TCP coarse timer. |
| `idle`, `intvl`, `count` | Keepalive использует idle и intvl в миллисекундах; count — число проверочных пакетов до признания соединения потерянным. |
| `prio`, `shut_rx`, `shut_tx` | Prio задаёт приоритет PCB; shut_rx/shut_tx отдельно отключают приём и передачу. |
| `arg3`, `p`, `size` | В lwip_tcp_event arg3 выбирает событие; p передаёт пакет, size — число подтверждённых байтов, err — код результата события. |

- [`net\altcp_arg`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4594)
- [`net\altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4648)
- [`net\altcp_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4660)
- [`net\altcp_get_ip`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4673)
- [`net\altcp_get_port`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4686)
- [`net\altcp_keepalive_disable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4714)
- [`net\altcp_keepalive_enable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4726)
- [`net\altcp_mss`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4755)
- [`net\altcp_nagle_disable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4767)
- [`net\altcp_nagle_disabled`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4779)
- [`net\altcp_nagle_enable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4791)
- [`net\altcp_poll`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4852)
- [`net\altcp_sent`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4892)
- [`net\altcp_setprio`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4905)
- [`net\altcp_shutdown`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4918)
- [`net\altcp_sndbuf`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4932)
- [`net\altcp_sndqueuelen`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4944)
- [`net\altcp_tcp_alloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4956)
- [`net\altcp_tcp_wrap`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4981)
- [`net\lwip_tcp_event`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7347)
- [`net\tcp_arg`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10085)
- [`net\tcp_backlog_delayed`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10110)
- [`net\tcp_debug_state_str`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10176)
- [`net\tcp_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10188)
- [`net\tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10201)
- [`net\tcp_ext_arg_get`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10212)
- [`net\tcp_ext_arg_set`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10225)
- [`net\tcp_poll`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10315)
- [`net\tcp_sent`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10355)
- [`net\tcp_setprio`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10368)
- [`net\tcp_shutdown`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10381)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `recv` | Conn/pcb выбирает соединение; recv устанавливает callback входящих данных. |
| `dataptr`, `len`, `apiflags` | Write ставит len байтов из dataptr в очередь отправки; apiflags задаёт копирование данных и признак продолжения. Recved/tcp_recvd получает число байтов, уже обработанных приложением, и освобождает место в окне приёма. |

- [`net\altcp_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4840)
- [`net\altcp_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4866)
- [`net\altcp_recved`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4879)
- [`net\altcp_write`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5209)
- [`net\netconn_tcp_recvd`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8257)
- [`net\tcp_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10303)
- [`net\tcp_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10329)
- [`net\tcp_recved`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10342)
- [`net\tcp_write`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10410)

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `function`, `ctx`, `msg`, `tcpip_init_done`, `arg` | Function вызывается с ctx в TCP/IP-контексте; msg хранит подготовленный callback. Tcpip_init_done получает arg после инициализации стека. |
| `pcb`, `id`, `callbacks` | Pcb и id выбирают слот дополнительных данных; callbacks обслуживают его жизненный цикл. |
| `p`, `inp`, `input_fn` | P — входящий пакет, inp — интерфейс приёма; input_fn выбирает обработчик пакета. |
| `msecs`, `h`, `arg` | Timeout назначает h(arg) через msecs миллисекунд; untimeout отменяет таймер по той же паре h/arg. |

- [`net\tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10239)
- [`net\tcpip_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10425)
- [`net\tcpip_callback_wait`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10438)
- [`net\tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10451)
- [`net\tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10463)
- [`net\tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10476)
- [`net\tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10488)
- [`net\tcpip_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10500)
- [`net\tcpip_inpkt`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10513)
- [`net\tcpip_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10527)
- [`net\tcpip_thread_poll_one`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10540)
- [`net\tcpip_timeout`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10551)
- [`net\tcpip_try_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10565)
- [`net\tcpip_untimeout`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10578)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
