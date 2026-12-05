# Name resolution

Name resolution — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Group: `net\event`.

Associate an asynchronous resolver with an event base, configure DNS servers and submit a query. Results arrive through a callback; cancellation and resolver release end the corresponding resources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Portable event dispatch and buffered I/O. |

<a id="purpose-dns"></a>
## Name resolution

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\event\bufferevent_socket_get_dns_error`
- `net\event\evdns_base_clear_host_addresses` — Remove all hosts entries that have been loaded into the event_base via evdns_base_load_hosts or via event_base_resolv_conf_parse.
- `net\event\evdns_base_clear_nameservers_and_suspend` — Remove all configured nameservers, and suspend all pending resolves.
- `net\event\evdns_base_config_windows_nameservers` — Obtain nameserver information using the Windows API.
- `net\event\evdns_base_count_nameservers` — Get the number of configured nameservers.
- `net\event\evdns_base_free` — Shut down the asynchronous DNS resolver and terminate all active requests.
- `net\event\evdns_base_get_nameserver_addr` — Retrieve the address of the 'idx'th configured nameserver.
- `net\event\evdns_base_load_hosts` — Load an /etc/hosts-style file from 'hosts_fname' into 'base'.
- `net\event\evdns_base_nameserver_add`
- `net\event\evdns_base_nameserver_ip_add` — Add a nameserver by string address.
- `net\event\evdns_base_nameserver_sockaddr_add` — Add a nameserver by sockaddr.
- `net\event\evdns_base_new` — Initialize the asynchronous DNS library.
- `net\event\evdns_base_resolv_conf_parse` — Parse a resolv.conf file.
- `net\event\evdns_base_resume` — Resume normal operation and continue any suspended resolve requests.
- `net\event\evdns_base_search_add` — Add a domain to the list of search domains
- `net\event\evdns_base_search_clear` — Clear the list of search domains.
- `net\event\evdns_base_search_ndots_set` — Set the 'ndots' parameter for searches.
- `net\event\evdns_base_set_option` — Set the value of a configuration option.
- `net\event\evdns_clear_nameservers_and_suspend`
- `net\event\evdns_close_server_port` — Close down a DNS server port, and free associated structures.
- `net\event\evdns_config_windows_nameservers`
- `net\event\evdns_count_nameservers`
- `net\event\evdns_err_to_string` — Convert a DNS error code to a string.
- `net\event\evdns_get_global_base`
- `net\event\evdns_init`
- `net\event\evdns_nameserver_add`
- `net\event\evdns_nameserver_ip_add`
- `net\event\evdns_resolv_conf_parse`
- `net\event\evdns_resume`
- `net\event\evdns_search_add`
- `net\event\evdns_search_clear`
- `net\event\evdns_search_ndots_set`
- `net\event\evdns_set_log_fn` — Set the callback function to handle DNS log messages.
- `net\event\evdns_set_option`
- `net\event\evdns_set_random_bytes_fn`
- `net\event\evdns_set_transaction_id_fn`
- `net\event\evdns_shutdown`
- `net\event\evutil_freeaddrinfo` — Release storage allocated by evutil_getaddrinfo or evdns_getaddrinfo.

### DNS records and responses

Parsing reads fields of a particular record type; server operations construct a response.

- `net\event\evdns_add_server_port`
- `net\event\evdns_add_server_port_with_base` — Create a new DNS server port.
- `net\event\evdns_server_request_add_a_reply`
- `net\event\evdns_server_request_add_aaaa_reply`
- `net\event\evdns_server_request_add_cname_reply`
- `net\event\evdns_server_request_add_ptr_reply`
- `net\event\evdns_server_request_add_reply`
- `net\event\evdns_server_request_drop` — Free a DNS request without sending back a reply.
- `net\event\evdns_server_request_get_requesting_addr` — Get the address that made a DNS request.
- `net\event\evdns_server_request_respond` — Send back a response to a DNS request, and free the request structure.
- `net\event\evdns_server_request_set_flags` — Sets some flags in a reply we're building.

### Queries and cancellation

A query retains the record type and callback; cancellation ends its pending result.

- `net\event\evdns_base_resolve_ipv4` — Lookup an A record for a given name.
- `net\event\evdns_base_resolve_ipv6` — Lookup an AAAA record for a given name.
- `net\event\evdns_base_resolve_reverse` — Lookup a PTR record for a given IP address.
- `net\event\evdns_base_resolve_reverse_ipv6` — Lookup a PTR record for a given IPv6 address.
- `net\event\evdns_cancel_request` — Cancels a pending DNS resolution request.
- `net\event\evdns_getaddrinfo` — Make a non-blocking getaddrinfo request using the dns_base in 'dns_base'.
- `net\event\evdns_getaddrinfo_cancel`
- `net\event\evdns_resolve_ipv4`
- `net\event\evdns_resolve_ipv6` — Lookup an AAAA record for a given name.
- `net\event\evdns_resolve_reverse`
- `net\event\evdns_resolve_reverse_ipv6`
- `net\event\evutil_getaddrinfo` — This function clones getaddrinfo for systems that don't have it.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
