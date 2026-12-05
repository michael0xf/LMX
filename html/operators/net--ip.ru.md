# IP, ICMP и пакеты

IP, ICMP и пакеты — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

IP передаёт отдельные пакеты; ICMP сообщает о сетевых ошибках и служебных событиях. Буферы pbuf удерживают содержимое пакета, в том числе цепочкой частей. При передаче между обработчиками сохраняют правила владения буфером.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4310) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19968) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9234) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-ip"></a>
## IP, ICMP и пакеты

### Обработка IP-пакетов

Входная обработка, выбор маршрута и выход связывают пакет с подходящим интерфейсом.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `inp`, `netif`, `dest`, `src` | P содержит IP-пакет. Input получает интерфейс inp; output/frag выбирает netif и адрес назначения dest. Src задаёт адрес отправителя. |
| `ttl`, `tos`, `proto`, `hl`, `tc`, `nexth` | Поля IP-заголовка: ttl/hl — предел переходов, tos/tc — класс трафика, proto/nexth — следующий протокол. |
| `ip_options`, `optlen`, `netif_hint`, `value` | Ip_options содержит IPv4 options длиной optlen байтов. Netif_hint передаёт подсказку маршрутизации. Value задаёт значение IPv6 Router Alert. |
| `allocator`, `ip_type`, `type` | Allocator задаёт создание слоёв ALTCP; ip_type/type выбирает IPv4, IPv6 либо оба семейства. |

- [`net\altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L22047)
- [`net\altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24396)
- [`net\ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L23885)
- [`net\ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L24016)
- [`net\ip4_input`](../../docs/core_catalog/bindings/net.lm2#L23946)
- [`net\ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21064)
- [`net\ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21156)
- [`net\ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21135)
- [`net\ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21351)
- [`net\ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21356)
- [`net\ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21140)
- [`net\ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L23890)
- [`net\ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L23895)
- [`net\ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L24021)
- [`net\ip6_input`](../../docs/core_catalog/bindings/net.lm2#L23951)
- [`net\ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22299)
- [`net\ip6_output`](../../docs/core_catalog/bindings/net.lm2#L21049)
- [`net\ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21119)
- [`net\ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L21098)
- [`net\ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21103)
- [`net\ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L23900)
- [`net\ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L24468)
- [`net\ip_input`](../../docs/core_catalog/bindings/net.lm2#L23956)
- [`net\ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L24470)
- [`net\ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L24472)
- [`net\raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24442)
- [`net\tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24426)
- [`net\udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24431)

### Буферы пакетов

Буфер может содержать один блок или цепочку частей; операции меняют длину, заголовок и владение этими частями.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `packet`, `buf`, `p_to`, `p_from`, `head`, `tail`, `in`, `rest` | P/packet/buf — обрабатываемый пакет; copy читает p_from и пишет p_to. Head/tail задают соединяемые цепочки; split_64k возвращает остаток через rest. |
| `client`, `server`, `client_index`, `conn`, `new_buf`, `was_sent_reliably` | Client/server и client_index выбирают очередь Cute Net. Pop_packet возвращает packet, size и was_sent_reliably. Netconn recv возвращает принятую цепочку через new_buf. |
| `data`, `payload`, `payload_mem`, `dataptr`, `buffer`, `s2`, `mem`, `substr` | Create/reference читает или связывает входные данные. Take/fill_chksum копирует dataptr в pbuf; copy_partial пишет в dataptr. Get_contiguous использует buffer, если участок не непрерывен. S2/mem/substr — образец поиска/сравнения; put_at записывает байт data. |
| `size`, `dataLength`, `length`, `payload_mem_len`, `len`, `offset`, `copy_len`, `start_offset`, `bufsize`, `n`, `mem_len`, `in_offset`, `out_offset` | Размеры и смещения измеряются в байтах. В pop_packet size — выходная длина. Skip получает смещение in_offset во всей цепочке и возвращает out_offset внутри найденного pbuf. |
| `l`, `layer`, `type`, `flags`, `apiflags`, `mtu` | L/layer резервирует место под заголовки протокола; type/flags выбирает хранение пакета. Apiflags задаёт режим netconn recv; mtu — допустимый размер IP-пакета для ICMPv6 Too Big. |
| `chksum` | Fill_chksum обновляет переданную контрольную сумму одновременно с копированием. |

- [`net\cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4631)
- [`net\cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4599)
- [`net\cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L4644)
- [`net\cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4441)
- [`net\cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4405)
- [`net\enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L9528)
- [`net\enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9741)
- [`net\enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L9500)
- [`net\icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22010)
- [`net\netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L22960)
- [`net\netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L21681)
- [`net\pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20458)
- [`net\pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L21931)
- [`net\pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L20445)
- [`net\pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L23053)
- [`net\pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L23058)
- [`net\pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L23905)
- [`net\pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L20381)
- [`net\pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L20905)
- [`net\pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L24054)
- [`net\pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L21587)
- [`net\pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L21613)
- [`net\pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L23910)
- [`net\pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L21985)
- [`net\pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L23915)
- [`net\pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L23920)
- [`net\pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L22522)
- [`net\pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L21880)
- [`net\pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L21430)
- [`net\pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L21970)
- [`net\pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L21600)
- [`net\pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L21998)
- [`net\pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L21896)
- [`net\pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L23925)
- [`net\pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L21944)
- [`net\pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L24032)
- [`net\pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L24043)
- [`net\pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21458)
- [`net\pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21574)
- [`net\pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L21885)

### Служебные сообщения ICMP

ICMP обрабатывает служебные ответы и сообщения о невозможности доставки IP-пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `inp`, `c`, `t`, `pointer` | P содержит исходный пакет; inp — интерфейс приёма. C/t выбирает причину ICMP-ответа. Pointer указывает ошибочное поле внутри пакета для Parameter Problem. |
| `str1`, `str2`, `len` | Stricmp сравнивает две строки без учёта регистра; strnicmp ограничивает сравнение первыми len символами. |

- [`net\icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L20834)
- [`net\icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L23936)
- [`net\icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L20868)
- [`net\icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L20839)
- [`net\icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L20850)
- [`net\icmp_input`](../../docs/core_catalog/bindings/net.lm2#L23941)
- [`net\icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L20855)
- [`net\lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L24283)
- [`net\lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L21398)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
