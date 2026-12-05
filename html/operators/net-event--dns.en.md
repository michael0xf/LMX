# Name resolution

Name resolution — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

Associate an asynchronous resolver with an event base, configure DNS servers and submit a query. Results arrive through a callback; cancellation and resolver release end the corresponding resources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Portable event dispatch and buffered I/O. |

<a id="purpose-dns"></a>
## Name resolution

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `event_base`, `bev`, `initialize_nameservers`, `fail_requests` | Base is the libevent resolver; event_base services its events. Initialize_nameservers selects loading system nameservers; fail_requests selects notifying unfinished requests during release. Bev selects the connection whose DNS error is queried. |
| `idx`, `sa`, `len`, `address`, `ip_as_string` | Add reads a nameserver address; get_nameserver_addr writes server idx into sa with len-byte capacity. Address is binary IPv4; ip_as_string is a textual address. |
| `hosts_fname`, `filename`, `flags`, `domain`, `ndots`, `option`, `val` | Hosts_fname/filename selects hosts/resolv.conf. Domain extends the search list; ndots sets the dot threshold for search. Option/val supplies a setting; flags selects configuration sections to read. |
| `fn`, `port`, `ai`, `err` | Fn sets the logging, random-byte, or query-ID callback according to the setter. Port/ai is the DNS server port or addrinfo to release; err is converted to a message. |

- [`net\event\bufferevent_socket_get_dns_error`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4902)
- [`net\event\evdns_base_clear_host_addresses`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5899) — Remove all hosts entries that have been loaded into the event_base via evdns_base_load_hosts or via event_base_resolv_conf_parse.
- [`net\event\evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5911) — Remove all configured nameservers, and suspend all pending resolves.
- [`net\event\evdns_base_config_windows_nameservers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5923) — Obtain nameserver information using the Windows API.
- [`net\event\evdns_base_count_nameservers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5935) — Get the number of configured nameservers.
- [`net\event\evdns_base_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5947) — Shut down the asynchronous DNS resolver and terminate all active requests.
- [`net\event\evdns_base_get_nameserver_addr`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5960) — Retrieve the address of the 'idx'th configured nameserver.
- [`net\event\evdns_base_load_hosts`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5975) — Load an /etc/hosts-style file from 'hosts_fname' into 'base'.
- [`net\event\evdns_base_nameserver_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5988)
- [`net\event\evdns_base_nameserver_ip_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6001) — Add a nameserver by string address.
- [`net\event\evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6014) — Add a nameserver by sockaddr.
- [`net\event\evdns_base_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6029) — Initialize the asynchronous DNS library.
- [`net\event\evdns_base_resolv_conf_parse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6042) — Parse a resolv.conf file.
- [`net\event\evdns_base_resume`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6120) — Resume normal operation and continue any suspended resolve requests.
- [`net\event\evdns_base_search_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6132) — Add a domain to the list of search domains
- [`net\event\evdns_base_search_clear`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6145) — Clear the list of search domains.
- [`net\event\evdns_base_search_ndots_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6157) — Set the 'ndots' parameter for searches.
- [`net\event\evdns_base_set_option`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6170) — Set the value of a configuration option.
- [`net\event\evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3975)
- [`net\event\evdns_close_server_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6197) — Close down a DNS server port, and free associated structures.
- [`net\event\evdns_config_windows_nameservers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3981)
- [`net\event\evdns_count_nameservers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3987)
- [`net\event\evdns_err_to_string`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6209) — Convert a DNS error code to a string.
- [`net\event\evdns_get_global_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6221)
- [`net\event\evdns_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3993)
- [`net\event\evdns_nameserver_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6261)
- [`net\event\evdns_nameserver_ip_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6273)
- [`net\event\evdns_resolv_conf_parse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6285)
- [`net\event\evdns_resume`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3999)
- [`net\event\evdns_search_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6358)
- [`net\event\evdns_search_clear`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4005)
- [`net\event\evdns_search_ndots_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4010)
- [`net\event\evdns_set_log_fn`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6505) — Set the callback function to handle DNS log messages.
- [`net\event\evdns_set_option`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6517)
- [`net\event\evdns_set_random_bytes_fn`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6531)
- [`net\event\evdns_set_transaction_id_fn`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6543)
- [`net\event\evdns_shutdown`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4017)
- [`net\event\evutil_freeaddrinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9564) — Release storage allocated by evutil_getaddrinfo or evdns_getaddrinfo.

### DNS records and responses

Parsing reads fields of a particular record type; server operations construct a response.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `socket`, `flags`, `callback`, `user_data`, `req` | Socket is the DNS server socket; base services its events, and callback receives requests with user_data. Req is the request being processed; flags selects server behavior or response flags. |
| `name`, `n`, `addrs`, `cname`, `in`, `inaddr_name`, `hostname`, `ttl` | Name supplies the record name. A/AAAA reads n addresses from addrs; CNAME reads cname. PTR associates in/inaddr_name with hostname. Ttl is in seconds. |
| `section`, `type`, `dns_class`, `datalen`, `is_name`, `data` | Add_reply selects the record section, type, and class; data contains datalen bytes or a DNS name when is_name is set. |
| `sa`, `addr_len`, `err` | Get_requesting_addr writes the sender address into sa with addr_len-byte capacity. Respond sends the response with DNS result code err. |

- [`net\event\evdns_add_server_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5868)
- [`net\event\evdns_add_server_port_with_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5883) — Create a new DNS server port.
- [`net\event\evdns_server_request_add_a_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6370)
- [`net\event\evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6386)
- [`net\event\evdns_server_request_add_cname_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6402)
- [`net\event\evdns_server_request_add_ptr_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6417)
- [`net\event\evdns_server_request_add_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6433)
- [`net\event\evdns_server_request_drop`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6453) — Free a DNS request without sending back a reply.
- [`net\event\evdns_server_request_get_requesting_addr`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6465) — Get the address that made a DNS request.
- [`net\event\evdns_server_request_respond`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6479) — Send back a response to a DNS request, and free the request structure.
- [`net\event\evdns_server_request_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6492) — Sets some flags in a reply we're building.

### Queries and cancellation

A query retains the record type and callback; cancellation ends its pending result.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `dns_base`, `name`, `in`, `nodename`, `servname`, `hints_in`, `flags` | Base/dns_base selects the resolver. Name/nodename and servname supplies the name/service; in is the reverse-lookup address. Hints_in constrains address family/type; flags controls resolution. |
| `callback`, `ptr`, `cb`, `arg`, `res`, `req` | Asynchronous callback/cb receives the result with ptr/arg. Evutil_getaddrinfo returns the list through res. Req is the request handle to cancel. |

- [`net\event\evdns_base_resolve_ipv4`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6056) — Lookup an A record for a given name.
- [`net\event\evdns_base_resolve_ipv6`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6072) — Lookup an AAAA record for a given name.
- [`net\event\evdns_base_resolve_reverse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6088) — Lookup a PTR record for a given IP address.
- [`net\event\evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6104) — Lookup a PTR record for a given IPv6 address.
- [`net\event\evdns_cancel_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6184) — Cancels a pending DNS resolution request.
- [`net\event\evdns_getaddrinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6232) — Make a non-blocking getaddrinfo request using the dns_base in 'dns_base'.
- [`net\event\evdns_getaddrinfo_cancel`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6249)
- [`net\event\evdns_resolve_ipv4`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6298)
- [`net\event\evdns_resolve_ipv6`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6313) — Lookup an AAAA record for a given name.
- [`net\event\evdns_resolve_reverse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6328)
- [`net\event\evdns_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6343)
- [`net\event\evutil_getaddrinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9588) — This function clones getaddrinfo for systems that don't have it.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
