# IP, ICMP and packets

IP, ICMP and packets — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

IP carries individual packets; ICMP reports network errors and control events. A pbuf holds packet contents, possibly as a chain of chunks. Transfers between handlers retain the buffer ownership rules.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-ip"></a>
## IP, ICMP and packets

### IP packet processing

Input handling, routing and output connect a packet to the appropriate interface.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `inp`, `netif`, `dest`, `src` | P holds the IP packet. Input takes receiving interface inp; output/frag selects netif and destination dest. Src supplies the source address. |
| `ttl`, `tos`, `proto`, `hl`, `tc`, `nexth` | IP-header fields: ttl/hl is the hop limit, tos/tc the traffic class, and proto/nexth the next protocol. |
| `ip_options`, `optlen`, `netif_hint`, `value` | Ip_options holds optlen bytes of IPv4 options. Netif_hint supplies a routing hint. Value sets the IPv6 Router Alert value. |
| `allocator`, `ip_type`, `type` | Allocator supplies ALTCP layer creation; ip_type/type selects IPv4, IPv6, or both families. |

- [`net\altcp_new_ip_type`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4827)
- [`net\altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4969)
- [`net\ip4_debug_print`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6158)
- [`net\ip4_frag`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6170)
- [`net\ip4_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6184)
- [`net\ip4_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6197)
- [`net\ip4_output_hinted`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6214)
- [`net\ip4_output_if`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6232)
- [`net\ip4_output_if_opt`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6250)
- [`net\ip4_output_if_opt_src`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6270)
- [`net\ip4_output_if_src`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6290)
- [`net\ip4_reass`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6308)
- [`net\ip6_debug_print`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6429)
- [`net\ip6_frag`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6441)
- [`net\ip6_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6455)
- [`net\ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6468)
- [`net\ip6_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6482)
- [`net\ip6_output_hinted`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6499)
- [`net\ip6_output_if`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6517)
- [`net\ip6_output_if_src`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6535)
- [`net\ip6_reass`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6553)
- [`net\ip6_reass_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4400)
- [`net\ip_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6663)
- [`net\ip_reass_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4405)
- [`net\ip_reass_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4410)
- [`net\raw_new_ip_type`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9392)
- [`net\tcp_new_ip_type`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10291)
- [`net\udp_new_ip_type`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10693)

### Packet buffers

A buffer can contain one block or a chain of chunks; operations manage lengths, headers and ownership.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `packet`, `buf`, `p_to`, `p_from`, `head`, `tail`, `in`, `rest` | P/packet/buf is the packet being processed; copy reads p_from and writes p_to. Head/tail are chains to join; split_64k returns the remainder through rest. |
| `client`, `server`, `client_index`, `conn`, `new_buf`, `was_sent_reliably` | Client/server and client_index select a Cute Net queue. Pop_packet returns packet, size, and was_sent_reliably. Netconn recv returns a received chain through new_buf. |
| `data`, `payload`, `payload_mem`, `dataptr`, `buffer`, `s2`, `mem`, `substr` | Create/reference reads or references input data. Take/fill_chksum copies dataptr into a pbuf; copy_partial writes dataptr. Get_contiguous uses buffer when the span is not contiguous. S2/mem/substr is a search/comparison pattern; put_at writes byte data. |
| `size`, `dataLength`, `length`, `payload_mem_len`, `len`, `offset`, `copy_len`, `start_offset`, `bufsize`, `n`, `mem_len`, `in_offset`, `out_offset` | Sizes and offsets are byte counts. Pop_packet returns its byte length in size. Skip takes chain offset in_offset and returns out_offset within the located pbuf. |
| `l`, `layer`, `type`, `flags`, `apiflags`, `mtu` | L/layer reserves protocol-header space; type/flags selects packet storage. Apiflags controls netconn recv; mtu is the allowed IP-packet size for ICMPv6 Too Big. |
| `chksum` | Fill_chksum updates the supplied checksum while copying. |

- [`net\cn_client_free_packet`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L455)
- [`net\cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L492)
- [`net\cn_client_pop_packet`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L516)
- [`net\cn_server_free_packet`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L784)
- [`net\cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L824)
- [`net\enet_packet_create`](../../docs/core_catalog/bindings/systems_enet.lm3#L1041)
- [`net\enet_packet_destroy`](../../docs/core_catalog/bindings/systems_enet.lm3#L1055)
- [`net\enet_packet_resize`](../../docs/core_catalog/bindings/systems_enet.lm3#L1067)
- [`net\icmp6_packet_too_big`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5866)
- [`net\netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8161)
- [`net\netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8174)
- [`net\pbuf_alloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8881)
- [`net\pbuf_alloc_reference`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8895)
- [`net\pbuf_alloced_custom`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8909)
- [`net\pbuf_cat`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8926)
- [`net\pbuf_chain`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8939)
- [`net\pbuf_clen`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8952)
- [`net\pbuf_clone`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8964)
- [`net\pbuf_coalesce`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8978)
- [`net\pbuf_copy`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8991)
- [`net\pbuf_copy_partial`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9004)
- [`net\pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9019)
- [`net\pbuf_dechain`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9034)
- [`net\pbuf_fill_chksum`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9046)
- [`net\pbuf_free`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9062)
- [`net\pbuf_free_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9074)
- [`net\pbuf_free_ooseq`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9099)
- [`net\pbuf_get_at`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9110)
- [`net\pbuf_get_contiguous`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9123)
- [`net\pbuf_memcmp`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9165)
- [`net\pbuf_memfind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9180)
- [`net\pbuf_put_at`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9195)
- [`net\pbuf_realloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9209)
- [`net\pbuf_ref`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9222)
- [`net\pbuf_skip`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9247)
- [`net\pbuf_split_64k`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9261)
- [`net\pbuf_strstr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9274)
- [`net\pbuf_take`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9287)
- [`net\pbuf_take_at`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9301)
- [`net\pbuf_try_get_at`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9316)

### ICMP control messages

ICMP handles control replies and reports problems delivering IP packets.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `inp`, `c`, `t`, `pointer` | P holds the original packet; inp is its receiving interface. C/t selects the ICMP response reason. Pointer identifies the offending field within the packet for Parameter Problem. |
| `str1`, `str2`, `len` | Stricmp compares two strings case-insensitively; strnicmp limits comparison to the first len characters. |

- [`net\icmp6_dest_unreach`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5840)
- [`net\icmp6_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5853)
- [`net\icmp6_param_problem`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5879)
- [`net\icmp6_time_exceeded`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5893)
- [`net\icmp_dest_unreach`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5921)
- [`net\icmp_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5934)
- [`net\icmp_time_exceeded`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5947)
- [`net\lwip_stricmp`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7292)
- [`net\lwip_strnicmp`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7305)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
