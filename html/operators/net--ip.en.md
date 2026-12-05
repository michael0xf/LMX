# IP, ICMP and packets

IP, ICMP and packets — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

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

### Packet buffers

A buffer can contain one block or a chain of chunks; operations manage lengths, headers and ownership.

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

### ICMP control messages

ICMP handles control replies and reports problems delivering IP packets.

- `net\icmp6_dest_unreach`
- `net\icmp6_input`
- `net\icmp6_param_problem`
- `net\icmp6_time_exceeded`
- `net\icmp_dest_unreach`
- `net\icmp_input`
- `net\icmp_time_exceeded`
- `net\lwip_stricmp`
- `net\lwip_strnicmp`

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
