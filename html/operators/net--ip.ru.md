# IP, ICMP и пакеты

IP, ICMP и пакеты — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

IP передаёт отдельные пакеты; ICMP сообщает о сетевых ошибках и служебных событиях. Буферы pbuf удерживают содержимое пакета, в том числе цепочкой частей. При передаче между обработчиками сохраняют правила владения буфером.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4772) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L22088) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10193) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L42038)
- [`net\altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L42049)
- [`net\ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L42399)
- [`net\ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L42400)
- [`net\ip4_input`](../../docs/core_catalog/bindings/net.lm2#L42401)
- [`net\ip4_output`](../../docs/core_catalog/bindings/net.lm2#L42402)
- [`net\ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L42403)
- [`net\ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L42404)
- [`net\ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L42405)
- [`net\ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L42406)
- [`net\ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L42407)
- [`net\ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L42408)
- [`net\ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L42417)
- [`net\ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L42418)
- [`net\ip6_input`](../../docs/core_catalog/bindings/net.lm2#L42419)
- [`net\ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L42420)
- [`net\ip6_output`](../../docs/core_catalog/bindings/net.lm2#L42421)
- [`net\ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L42422)
- [`net\ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L42423)
- [`net\ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L42424)
- [`net\ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L42425)
- [`net\ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L42426)
- [`net\ip_input`](../../docs/core_catalog/bindings/net.lm2#L42434)
- [`net\ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L42435)
- [`net\ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L42436)
- [`net\raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L42670)
- [`net\tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L42779)
- [`net\udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L42811)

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

- [`net\cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L42081)
- [`net\cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L42084)
- [`net\cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L42086)
- [`net\cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L42106)
- [`net\cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L42109)
- [`net\enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L42308)
- [`net\enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L42309)
- [`net\enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L42310)
- [`net\icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L42375)
- [`net\netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L42575)
- [`net\netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L42576)
- [`net\pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L42632)
- [`net\pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L42633)
- [`net\pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L42634)
- [`net\pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L42635)
- [`net\pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L42636)
- [`net\pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L42637)
- [`net\pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L42638)
- [`net\pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L42639)
- [`net\pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L42640)
- [`net\pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L42641)
- [`net\pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L42642)
- [`net\pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L42643)
- [`net\pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L42644)
- [`net\pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L42645)
- [`net\pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L42646)
- [`net\pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L42648)
- [`net\pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L42649)
- [`net\pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L42650)
- [`net\pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L42653)
- [`net\pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L42654)
- [`net\pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L42655)
- [`net\pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L42656)
- [`net\pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L42657)
- [`net\pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L42659)
- [`net\pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L42660)
- [`net\pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L42661)
- [`net\pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L42662)
- [`net\pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L42663)
- [`net\pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L42664)

### Служебные сообщения ICMP

ICMP обрабатывает служебные ответы и сообщения о невозможности доставки IP-пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `inp`, `c`, `t`, `pointer` | P содержит исходный пакет; inp — интерфейс приёма. C/t выбирает причину ICMP-ответа. Pointer указывает ошибочное поле внутри пакета для Parameter Problem. |
| `str1`, `str2`, `len` | Stricmp сравнивает две строки без учёта регистра; strnicmp ограничивает сравнение первыми len символами. |

- [`net\icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L42373)
- [`net\icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L42374)
- [`net\icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L42376)
- [`net\icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L42377)
- [`net\icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L42379)
- [`net\icmp_input`](../../docs/core_catalog/bindings/net.lm2#L42380)
- [`net\icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L42381)
- [`net\lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L42485)
- [`net\lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L42486)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
