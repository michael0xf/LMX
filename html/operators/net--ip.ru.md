# IP, ICMP и пакеты

IP, ICMP и пакеты — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

IP передаёт отдельные пакеты; ICMP сообщает о сетевых ошибках и служебных событиях. Буферы pbuf удерживают содержимое пакета, в том числе цепочкой частей. При передаче между обработчиками сохраняют правила владения буфером.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-ip"></a>
## IP, ICMP и пакеты

### Обработка IP-пакетов

Входная обработка, выбор маршрута и выход связывают пакет с подходящим интерфейсом.

- `net\altcp_new_ip_type`
- `net\altcp_tcp_new_ip_type`
- `net\ip4_debug_print`
- `net\ip4_frag`
- `net\ip4_input`
- `net\ip4_output`
- `net\ip4_output_hinted`
- `net\ip4_output_if`
- `net\ip4_output_if_opt`
- `net\ip4_output_if_opt_src`
- `net\ip4_output_if_src`
- `net\ip4_reass`
- `net\ip6_debug_print`
- `net\ip6_frag`
- `net\ip6_input`
- `net\ip6_options_add_hbh_ra`
- `net\ip6_output`
- `net\ip6_output_hinted`
- `net\ip6_output_if`
- `net\ip6_output_if_src`
- `net\ip6_reass`
- `net\ip6_reass_tmr`
- `net\ip_input`
- `net\ip_reass_init`
- `net\ip_reass_tmr`
- `net\raw_new_ip_type`
- `net\tcp_new_ip_type`
- `net\udp_new_ip_type`

### Буферы пакетов

Буфер может содержать один блок или цепочку частей; операции меняют длину, заголовок и владение этими частями.

- `net\cn_client_free_packet`
- `net\cn_client_get_packet_loss_estimate`
- `net\cn_client_pop_packet`
- `net\cn_server_free_packet`
- `net\cn_server_get_packet_loss_estimate`
- `net\enet_packet_create`
- `net\enet_packet_destroy`
- `net\enet_packet_resize`
- `net\icmp6_packet_too_big`
- `net\netconn_recv_tcp_pbuf`
- `net\netconn_recv_tcp_pbuf_flags`
- `net\pbuf_alloc`
- `net\pbuf_alloc_reference`
- `net\pbuf_alloced_custom`
- `net\pbuf_cat`
- `net\pbuf_chain`
- `net\pbuf_clen`
- `net\pbuf_clone`
- `net\pbuf_coalesce`
- `net\pbuf_copy`
- `net\pbuf_copy_partial`
- `net\pbuf_copy_partial_pbuf`
- `net\pbuf_dechain`
- `net\pbuf_fill_chksum`
- `net\pbuf_free`
- `net\pbuf_free_callback`
- `net\pbuf_free_ooseq`
- `net\pbuf_get_at`
- `net\pbuf_get_contiguous`
- `net\pbuf_memcmp`
- `net\pbuf_memfind`
- `net\pbuf_put_at`
- `net\pbuf_realloc`
- `net\pbuf_ref`
- `net\pbuf_skip`
- `net\pbuf_split_64k`
- `net\pbuf_strstr`
- `net\pbuf_take`
- `net\pbuf_take_at`
- `net\pbuf_try_get_at`

### Служебные сообщения ICMP

ICMP обрабатывает служебные ответы и сообщения о невозможности доставки IP-пакета.

- `net\icmp6_dest_unreach`
- `net\icmp6_input`
- `net\icmp6_param_problem`
- `net\icmp6_time_exceeded`
- `net\icmp_dest_unreach`
- `net\icmp_input`
- `net\icmp_time_exceeded`
- `net\lwip_stricmp`
- `net\lwip_strnicmp`

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
