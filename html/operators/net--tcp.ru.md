# Соединения TCP

Соединения TCP — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

TCP предоставляет упорядоченный поток байтов. Клиент устанавливает соединение, сервер принимает его через слушающий endpoint; затем обработчики передают данные и подтверждают их потребление. Закрытие соединения и аварийный abort имеют разные последствия для незавершённого обмена.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19968) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-tcp"></a>
## Соединения TCP

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `allocator` | Conn/pcb хранит состояние TCP-соединения; allocator создаёт слои ALTCP. |
| `ipaddr`, `port`, `backlog` | Bind задаёт локальный адрес/порт, connect — удалённый. Backlog ограничивает очередь ещё не принятых соединений. |
| `accept`, `connected`, `err` | Accept и connected — callbacks принятия и завершения подключения. В listen_with_backlog_and_err err получает код ошибки. |

- [`net\altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L22820)
- [`net\altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L20643)
- [`net\altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L21499)
- [`net\altcp_close`](../../docs/core_catalog/bindings/net.lm2#L22825)
- [`net\altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L21547)
- [`net\altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22175)
- [`net\altcp_new`](../../docs/core_catalog/bindings/net.lm2#L22716)
- [`net\altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L22721)
- [`net\tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24084)
- [`net\tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L20720)
- [`net\tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24089)
- [`net\tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L21523)
- [`net\tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24099)
- [`net\tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L21560)
- [`net\tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22129)
- [`net\tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22187)
- [`net\tcp_new`](../../docs/core_catalog/bindings/net.lm2#L22572)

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

- [`net\altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22911)
- [`net\altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L22830)
- [`net\altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20654)
- [`net\altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20541)
- [`net\altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20546)
- [`net\altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L22835)
- [`net\altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L22035)
- [`net\altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L22840)
- [`net\altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L22845)
- [`net\altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L22850)
- [`net\altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L22855)
- [`net\altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20799)
- [`net\altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20676)
- [`net\altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22107)
- [`net\altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20581)
- [`net\altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L22865)
- [`net\altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L22870)
- [`net\altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L22058)
- [`net\altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24303)
- [`net\lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L21273)
- [`net\tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L24125)
- [`net\tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24094)
- [`net\tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L22593)
- [`net\tcp_err`](../../docs/core_catalog/bindings/net.lm2#L20731)
- [`net\tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L22567)
- [`net\tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L22140)
- [`net\tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22199)
- [`net\tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20811)
- [`net\tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20753)
- [`net\tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22151)
- [`net\tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20593)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `recv` | Conn/pcb выбирает соединение; recv устанавливает callback входящих данных. |
| `dataptr`, `len`, `apiflags` | Write ставит len байтов из dataptr в очередь отправки; apiflags задаёт копирование данных и признак продолжения. Recved/tcp_recvd получает число байтов, уже обработанных приложением, и освобождает место в окне приёма. |

- [`net\altcp_output`](../../docs/core_catalog/bindings/net.lm2#L22860)
- [`net\altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20665)
- [`net\altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L21858)
- [`net\altcp_write`](../../docs/core_catalog/bindings/net.lm2#L21627)
- [`net\netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L21761)
- [`net\tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24104)
- [`net\tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20742)
- [`net\tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L21907)
- [`net\tcp_write`](../../docs/core_catalog/bindings/net.lm2#L21640)

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `function`, `ctx`, `msg`, `tcpip_init_done`, `arg` | Function вызывается с ctx в TCP/IP-контексте; msg хранит подготовленный callback. Tcpip_init_done получает arg после инициализации стека. |
| `pcb`, `id`, `callbacks` | Pcb и id выбирают слот дополнительных данных; callbacks обслуживают его жизненный цикл. |
| `p`, `inp`, `input_fn` | P — входящий пакет, inp — интерфейс приёма; input_fn выбирает обработчик пакета. |
| `msecs`, `h`, `arg` | Timeout назначает h(arg) через msecs миллисекунд; untimeout отменяет таймер по той же паре h/arg. |

- [`net\tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22211)
- [`net\tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L20296)
- [`net\tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L20301)
- [`net\tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L23261)
- [`net\tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L20306)
- [`net\tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L23266)
- [`net\tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L23271)
- [`net\tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L20355)
- [`net\tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L20966)
- [`net\tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L23976)
- [`net\tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L22577)
- [`net\tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L22339)
- [`net\tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L20311)
- [`net\tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L20322)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
