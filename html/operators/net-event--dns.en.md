# Name resolution

Name resolution — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Group: `net\event`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Catalog](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |

<a id="purpose-dns"></a>
## Name resolution

- [`net\event\bufferevent_socket_get_dns_error`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L189)
- [`net\event\evdns_add_server_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L275)
- [`net\event\evdns_add_server_port_with_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L276) — Create a new DNS server port.
- [`net\event\evdns_base_clear_host_addresses`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L277) — Remove all hosts entries that have been loaded into the event_base via evdns_base_load_hosts or via event_base_resolv_conf_parse.
- [`net\event\evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L278) — Remove all configured nameservers, and suspend all pending resolves.
- [`net\event\evdns_base_config_windows_nameservers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L279) — Obtain nameserver information using the Windows API.
- [`net\event\evdns_base_count_nameservers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L280) — Get the number of configured nameservers.
- [`net\event\evdns_base_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L281) — Shut down the asynchronous DNS resolver and terminate all active requests.
- [`net\event\evdns_base_get_nameserver_addr`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L282) — Retrieve the address of the 'idx'th configured nameserver.
- [`net\event\evdns_base_load_hosts`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L283) — Load an /etc/hosts-style file from 'hosts_fname' into 'base'.
- [`net\event\evdns_base_nameserver_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L284)
- [`net\event\evdns_base_nameserver_ip_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L285) — Add a nameserver by string address.
- [`net\event\evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L286) — Add a nameserver by sockaddr.
- [`net\event\evdns_base_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L287) — Initialize the asynchronous DNS library.
- [`net\event\evdns_base_resolv_conf_parse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L288) — Parse a resolv.conf file.
- [`net\event\evdns_base_resolve_ipv4`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L289) — Lookup an A record for a given name.
- [`net\event\evdns_base_resolve_ipv6`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L290) — Lookup an AAAA record for a given name.
- [`net\event\evdns_base_resolve_reverse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L291) — Lookup a PTR record for a given IP address.
- [`net\event\evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L292) — Lookup a PTR record for a given IPv6 address.
- [`net\event\evdns_base_resume`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L293) — Resume normal operation and continue any suspended resolve requests.
- [`net\event\evdns_base_search_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L294) — Add a domain to the list of search domains
- [`net\event\evdns_base_search_clear`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L295) — Clear the list of search domains.
- [`net\event\evdns_base_search_ndots_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L296) — Set the 'ndots' parameter for searches.
- [`net\event\evdns_base_set_option`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L297) — Set the value of a configuration option.
- [`net\event\evdns_cancel_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L299) — Cancels a pending DNS resolution request.
- [`net\event\evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L300)
- [`net\event\evdns_close_server_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L301) — Close down a DNS server port, and free associated structures.
- [`net\event\evdns_config_windows_nameservers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L302)
- [`net\event\evdns_count_nameservers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L303)
- [`net\event\evdns_err_to_string`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L305) — Convert a DNS error code to a string.
- [`net\event\evdns_get_global_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L306)
- [`net\event\evdns_getaddrinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L307) — Make a non-blocking getaddrinfo request using the dns_base in 'dns_base'.
- [`net\event\evdns_getaddrinfo_cancel`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L308)
- [`net\event\evdns_init`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L310)
- [`net\event\evdns_nameserver_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L311)
- [`net\event\evdns_nameserver_ip_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L312)
- [`net\event\evdns_resolv_conf_parse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L314)
- [`net\event\evdns_resolve_ipv4`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L315)
- [`net\event\evdns_resolve_ipv6`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L316) — Lookup an AAAA record for a given name.
- [`net\event\evdns_resolve_reverse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L317)
- [`net\event\evdns_resolve_reverse_ipv6`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L318)
- [`net\event\evdns_resume`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L319)
- [`net\event\evdns_search_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L320)
- [`net\event\evdns_search_clear`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L321)
- [`net\event\evdns_search_ndots_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L322)
- [`net\event\evdns_server_request_add_a_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L323)
- [`net\event\evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L324)
- [`net\event\evdns_server_request_add_cname_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L325)
- [`net\event\evdns_server_request_add_ptr_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L326)
- [`net\event\evdns_server_request_add_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L327)
- [`net\event\evdns_server_request_drop`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L328) — Free a DNS request without sending back a reply.
- [`net\event\evdns_server_request_get_requesting_addr`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L329) — Get the address that made a DNS request.
- [`net\event\evdns_server_request_respond`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L330) — Send back a response to a DNS request, and free the request structure.
- [`net\event\evdns_server_request_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L331) — Sets some flags in a reply we're building.
- [`net\event\evdns_set_log_fn`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L332) — Set the callback function to handle DNS log messages.
- [`net\event\evdns_set_option`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L333)
- [`net\event\evdns_set_random_bytes_fn`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L334)
- [`net\event\evdns_set_transaction_id_fn`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L335)
- [`net\event\evdns_shutdown`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L336)
- [`net\event\evutil_freeaddrinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L606) — Release storage allocated by evutil_getaddrinfo or evdns_getaddrinfo.
- [`net\event\evutil_getaddrinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L608) — This function clones getaddrinfo for systems that don't have it.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
