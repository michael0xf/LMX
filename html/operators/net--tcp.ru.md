# Соединения TCP

Соединения TCP — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

TCP предоставляет упорядоченный поток байтов. Клиент устанавливает соединение, сервер принимает его через слушающий endpoint; затем обработчики передают данные и подтверждают их потребление. Закрытие соединения и аварийный abort имеют разные последствия для незавершённого обмена.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-tcp"></a>
## Соединения TCP

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

- `net\altcp_abort`
- `net\altcp_accept`
- `net\altcp_bind`
- `net\altcp_close`
- `net\altcp_connect`
- `net\altcp_listen_with_backlog_and_err`
- `net\altcp_new`
- `net\altcp_new_ip6`
- `net\tcp_abort`
- `net\tcp_accept`
- `net\tcp_backlog_accepted`
- `net\tcp_bind`
- `net\tcp_close`
- `net\tcp_connect`
- `net\tcp_listen_with_backlog`
- `net\tcp_listen_with_backlog_and_err`
- `net\tcp_new`

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

- `net\altcp_arg`
- `net\altcp_dbg_get_tcp_state`
- `net\altcp_err`
- `net\altcp_get_ip`
- `net\altcp_get_port`
- `net\altcp_keepalive_disable`
- `net\altcp_keepalive_enable`
- `net\altcp_mss`
- `net\altcp_nagle_disable`
- `net\altcp_nagle_disabled`
- `net\altcp_nagle_enable`
- `net\altcp_poll`
- `net\altcp_sent`
- `net\altcp_setprio`
- `net\altcp_shutdown`
- `net\altcp_sndbuf`
- `net\altcp_sndqueuelen`
- `net\altcp_tcp_alloc`
- `net\altcp_tcp_wrap`
- `net\lwip_tcp_event`
- `net\tcp_arg`
- `net\tcp_backlog_delayed`
- `net\tcp_debug_state_str`
- `net\tcp_err`
- `net\tcp_ext_arg_alloc_id`
- `net\tcp_ext_arg_get`
- `net\tcp_ext_arg_set`
- `net\tcp_poll`
- `net\tcp_sent`
- `net\tcp_setprio`
- `net\tcp_shutdown`

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

- `net\altcp_output`
- `net\altcp_recv`
- `net\altcp_recved`
- `net\altcp_write`
- `net\netconn_tcp_recvd`
- `net\tcp_output`
- `net\tcp_recv`
- `net\tcp_recved`
- `net\tcp_write`

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

- `net\tcp_ext_arg_set_callbacks`
- `net\tcpip_callback`
- `net\tcpip_callback_wait`
- `net\tcpip_callbackmsg_delete`
- `net\tcpip_callbackmsg_new`
- `net\tcpip_callbackmsg_trycallback`
- `net\tcpip_callbackmsg_trycallback_fromisr`
- `net\tcpip_init`
- `net\tcpip_inpkt`
- `net\tcpip_input`
- `net\tcpip_thread_poll_one`
- `net\tcpip_timeout`
- `net\tcpip_try_callback`
- `net\tcpip_untimeout`

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
