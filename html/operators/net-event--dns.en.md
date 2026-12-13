# Name resolution

Name resolution — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

Associate an asynchronous resolver with an event base, configure DNS servers and submit a query. Results arrive through a callback; cancellation and resolver release end the corresponding resources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Example](../../docs/core_catalog/bindings/help/network_extra_libevent.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L10293) | Portable event dispatch and buffered I/O. |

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

- [`net\event\bufferevent_socket_get_dns_error`](../../docs/core_catalog/bindings/net.lm2#L16018)

  Return the error code for the last failed DNS lookup attempt made by bufferevent_socket_connect_hostname().

  **Result:** DNS error code.

  **Call shape [`bufferevent_socket_get_dns_error`](../../docs/core_catalog/bindings/net.lm2#L16018):**

  ```lm2
  net\event\libevent\bufferevent_socket_get_dns_error(input_bev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evutil_gai_strerror()

  </details>

  **C implementation:** [bufferevent_sock.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-535)

  Source: [bufferevent.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-245) · [LMX adapter: net.lm2:15999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999) · [bufferevent.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-254) · [LMX adapter: net.lm2:15999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_efd64d25a278d60a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_clear_host_addresses`](../../docs/core_catalog/bindings/net.lm2#L16374)

  Remove all hosts entries that have been loaded into the event_base via evdns_base_load_hosts or via event_base_resolv_conf_parse.

  **Call shape [`evdns_base_clear_host_addresses`](../../docs/core_catalog/bindings/net.lm2#L16374):**

  ```lm2
  net\event\libevent\evdns_base_clear_host_addresses(input_base)
  ```

  **C implementation:** [evdns.c:4173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4173)

  Source: [dns.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-276) · [LMX adapter: net.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16368) · [dns.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-283) · [LMX adapter: net.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16368)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_006dd407b75d3f05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L16350)

  Remove all configured nameservers, and suspend all pending resolves.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L16350):**

  ```lm2
  net\event\libevent\evdns_base_clear_nameservers_and_suspend(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Resolves will not necessarily be re-attempted until evdns_base_resume() is called.

  exported function

  see: evdns_base_resume()

  </details>

  **C implementation:** [evdns.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2416)

  Source: [evdns.c:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2414) · [dns.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-325) · [LMX adapter: net.lm2:16343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d945bf513b071b85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L16339)

  Obtain nameserver information using the Windows API.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_base_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L16339):**

  ```lm2
  net\event\libevent\evdns_base_config_windows_nameservers(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Attempt to configure a set of nameservers based on platform settings on
  a win32 host.  Preferentially tries to use GetNetworkParams; if that fails,
  looks in the registry.

  see: evdns_resolv_conf_parse()

  </details>

  **C implementation:** [evdns.c:3928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3928)

  Source: [dns.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-515) · [LMX adapter: net.lm2:16332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16332) · [dns.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-526) · [LMX adapter: net.lm2:16332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16332)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e1fe4c94a7706979).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L16357)

  Get the number of configured nameservers.

  **Result:** the number of configured nameservers

  **Call shape [`evdns_base_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L16357):**

  ```lm2
  net\event\libevent\evdns_base_count_nameservers(input_base)
  ```

  <a id="worked-capi_34eb19bbe7fc2b7f"></a>
  **LMX example · `evdns_base_count_nameservers`**

  Compare the result of `evdns_base_count_nameservers` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := net\event\libevent\evdns_base_count_nameservers(base)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  This returns the number of configured nameservers (not necessarily the
  number of running nameservers).  This is useful for double-checking
  whether our calls to the various nameserver configuration functions
  have been successful.

  exported function

  see: evdns_base_nameserver_add()

  </details>

  **C implementation:** [evdns.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2390)

  Source: [evdns.c:2388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2388) · [dns.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-310) · [LMX adapter: net.lm2:16343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_34eb19bbe7fc2b7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_free`](../../docs/core_catalog/bindings/net.lm2#L13547)

  Shut down the asynchronous DNS resolver and terminate all active requests.

  **Call shape [`evdns_base_free`](../../docs/core_catalog/bindings/net.lm2#L13547):**

  ```lm2
  net\event\libevent\evdns_base_free(input_base input_fail_requests)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the 'fail_requests' option is enabled, all active requests will return
  an empty result with the error flag set to DNS_ERR_SHUTDOWN. Otherwise,
  the requests will be silently discarded.

  see: evdns_base_new()

  </details>

  **C implementation:** [evdns.c:4166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4166)

  Source: [dns.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-261) · [LMX adapter: net.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13539) · [dns.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-274) · [LMX adapter: net.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13539)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5c3183154252f58f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_get_nameserver_addr`](../../docs/core_catalog/bindings/net.lm2#L13583)

  Retrieve the address of the 'idx'th configured nameserver.

  **Result:** the number of bytes written into sa on success.  On failure, returns
  -1 if idx is greater than the number of configured nameservers, or a
  value greater than 'len' if len was not high enough.

  **Call shape [`evdns_base_get_nameserver_addr`](../../docs/core_catalog/bindings/net.lm2#L13583):**

  ```lm2
  net\event\libevent\evdns_base_get_nameserver_addr(input_base input_idx input_sa input_len)
  ```

  **C implementation:** [evdns.c:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2691)

  Source: [dns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-731) · [LMX adapter: net.lm2:13569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13569) · [dns.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-744) · [LMX adapter: net.lm2:13569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13569)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5cc04eb8f8ad92bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_load_hosts`](../../docs/core_catalog/bindings/net.lm2#L13442)

  Load an /etc/hosts-style file from 'hosts_fname' into 'base'.

  **Call shape [`evdns_base_load_hosts`](../../docs/core_catalog/bindings/net.lm2#L13442):**

  ```lm2
  net\event\libevent\evdns_base_load_hosts(input_base input_hosts_fname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If hosts_fname is NULL, add minimal entries for localhost, and nothing
  else.

  Note that only evdns_getaddrinfo uses the /etc/hosts entries.

  This function does not replace previously loaded hosts entries; to do that,
  call evdns_base_clear_host_addresses first.

  Return 0 on success, negative on failure.

  </details>

  **C implementation:** [evdns.c:4289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4289)

  Source: [dns.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-498) · [LMX adapter: net.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13434) · [dns.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-512) · [LMX adapter: net.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13434)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4fade54cf054025b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L13666)

  Add a nameserver.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_base_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L13666):**

  ```lm2
  net\event\libevent\evdns_base_nameserver_add(input_base input_address)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The address should be an IPv4 address in network byte order.
  The type of address is chosen so that it matches in_addr.s_addr.

  exported function

  see: evdns_base_nameserver_ip_add()

  </details>

  **C implementation:** [evdns.c:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2605)

  Source: [evdns.c:2603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2603) · [dns.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-295) · [LMX adapter: net.lm2:13657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13657)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cf5d9cd26e0346cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L13455)

  Add a nameserver by string address.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_base_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L13455):**

  ```lm2
  net\event\libevent\evdns_base_nameserver_ip_add(input_base input_ip_as_string)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function parses a n IPv4 or IPv6 address from a string and adds it as a
  nameserver.  It supports the following formats:
  - [IPv6Address]:port
  - [IPv6Address]
  - IPv6Address
  - IPv4Address:port
  - IPv4Address

  If no port is specified, it defaults to 53.

  exported function

  see: evdns_base_nameserver_add()

  </details>

  **C implementation:** [evdns.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2650)

  Source: [evdns.c:2648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2648) · [dns.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-351) · [LMX adapter: net.lm2:13446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3824488bd37c7c83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/bindings/net.lm2#L13640)

  Add a nameserver by sockaddr.

  **Call shape [`evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/bindings/net.lm2#L13640):**

  ```lm2
  net\event\libevent\evdns_base_nameserver_sockaddr_add(input_base input_sa input_len input_flags)
  ```

  **C implementation:** [evdns.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2679)

  Source: [dns.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-372) · [LMX adapter: net.lm2:13628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13628) · [dns.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-377) · [LMX adapter: net.lm2:13628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13628)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7f24a65f8ff2e9d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_new`](../../docs/core_catalog/bindings/net.lm2#L14017)

  Initialize the asynchronous DNS library.

  **Result:** evdns_base object if successful, or NULL if an error occurred.

  **Call shape [`evdns_base_new`](../../docs/core_catalog/bindings/net.lm2#L14017):**

  ```lm2
  net\event\libevent\evdns_base_new(input_event_base input_initialize_nameservers)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function initializes support for non-blocking name resolution by
  calling evdns_resolv_conf_parse() on UNIX and
  evdns_config_windows_nameservers() on Windows.

  see: evdns_base_free()

  </details>

  **C implementation:** [evdns.c:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3966)

  Source: [dns.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-244) · [LMX adapter: net.lm2:14008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14008) · [dns.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-258) · [LMX adapter: net.lm2:14008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14008)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1bcfab65d6580d34).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L13564)

  Parse a resolv.conf file.

  **Result:** 0 if successful, or various positive error codes if an error
  occurred (see above)

  **Call shape [`evdns_base_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L13564):**

  ```lm2
  net\event\libevent\evdns_base_resolv_conf_parse(input_base input_flags input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The 'flags' parameter determines what information is parsed from the
  resolv.conf file. See the man page for resolv.conf for the format of this
  file.

  The following directives are not parsed from the file: sortlist, rotate,
  no-check-names, inet6, debug.

  If this function encounters an error, the possible return values are: 1 =
  failed to open file, 2 = failed to stat file, 3 = file too large, 4 = out of
  memory, 5 = short read from file, 6 = no nameservers listed in the file

  5 short read from file

  see: resolv.conf(3), evdns_config_windows_nameservers()

  </details>

  **C implementation:** [evdns.c:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3632)

  Source: [evdns.c:3630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3630) · [dns.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-473) · [LMX adapter: net.lm2:13552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13552)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ab972531dc51df6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resume`](../../docs/core_catalog/bindings/net.lm2#L16364)

  Resume normal operation and continue any suspended resolve requests.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_base_resume`](../../docs/core_catalog/bindings/net.lm2#L16364):**

  ```lm2
  net\event\libevent\evdns_base_resume(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Re-attempt resolves left in limbo after an earlier call to
  evdns_base_clear_nameservers_and_suspend().

  exported function

  see: evdns_base_clear_nameservers_and_suspend()

  </details>

  **C implementation:** [evdns.c:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2489)

  Source: [evdns.c:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2487) · [dns.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-338) · [LMX adapter: net.lm2:16343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2b924d11610d13b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_search_add`](../../docs/core_catalog/bindings/net.lm2#L13430)

  Add a domain to the list of search domains

  **Call shape [`evdns_base_search_add`](../../docs/core_catalog/bindings/net.lm2#L13430):**

  ```lm2
  net\event\libevent\evdns_base_search_add(input_base input_domain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3175)

  Source: [evdns.c:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3173) · [dns.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-538) · [LMX adapter: net.lm2:13423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13423)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_46bd7f292c672611).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_search_clear`](../../docs/core_catalog/bindings/net.lm2#L16380)

  Clear the list of search domains.

  **Call shape [`evdns_base_search_clear`](../../docs/core_catalog/bindings/net.lm2#L16380):**

  ```lm2
  net\event\libevent\evdns_base_search_clear(input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3123)

  Source: [evdns.c:3121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3121) · [dns.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-531) · [LMX adapter: net.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16368)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f0510649d1dafadd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L13534)

  Set the 'ndots' parameter for searches.

  **Call shape [`evdns_base_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L13534):**

  ```lm2
  net\event\libevent\evdns_base_search_ndots_set(input_base input_ndots)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the number of dots which, when found in a name, causes
  the first query to be without any search domain.

  exported function

  </details>

  **C implementation:** [evdns.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3187)

  Source: [evdns.c:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3185) · [dns.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-547) · [LMX adapter: net.lm2:13527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13527)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f9cdd4c5d977a792).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_set_option`](../../docs/core_catalog/bindings/net.lm2#L13470)

  Set the value of a configuration option.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_base_set_option`](../../docs/core_catalog/bindings/net.lm2#L13470):**

  ```lm2
  net\event\libevent\evdns_base_set_option(input_base input_option input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The currently available configuration options are:

  ndots, timeout, max-timeouts, max-inflight, attempts, randomize-case,
  bind-to, initial-probe-timeout, getaddrinfo-allow-skew,
  so-rcvbuf, so-sndbuf.

  In versions before Libevent 2.0.3-alpha, the option name needed to end with
  a colon.

  exported function

  </details>

  **C implementation:** [evdns.c:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3461)

  Source: [evdns.c:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3459) · [dns.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-452) · [LMX adapter: net.lm2:13460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13460)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a4c06117174516a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L15459)

  Remove all configured nameservers, and suspend all pending resolves.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L15459):**

  ```lm2
  net\event\libevent\evdns_clear_nameservers_and_suspend()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Resolves will not necessarily be re-attempted until evdns_resume() is called.

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_clear_nameservers_and_suspend().

  see: evdns_resume()

  </details>

  **C implementation:** [evdns.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2481)

  Source: [dns_compat.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-137) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [dns_compat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-150) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3380e5269ae40c3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_close_server_port`](../../docs/core_catalog/bindings/net.lm2#L16401)

  Close down a DNS server port, and free associated structures.

  **Call shape [`evdns_close_server_port`](../../docs/core_catalog/bindings/net.lm2#L16401):**

  ```lm2
  net\event\libevent\evdns_close_server_port(input_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1764)

  Source: [evdns.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1762) · [dns.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-656) · [LMX adapter: net.lm2:16396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16396)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_039eb0cadd5352fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L15464)

  **Call shape [`evdns_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L15464):**

  ```lm2
  net\event\libevent\evdns_config_windows_nameservers()
  ```

  **C implementation:** [evdns.c:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3954)

  Source: [dns_compat.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-350) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ee87eee98a881e67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L15471)

  Get the number of configured nameservers.

  **Result:** the number of configured nameservers

  **Call shape [`evdns_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L15471):**

  ```lm2
  net\event\libevent\evdns_count_nameservers()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns the number of configured nameservers (not necessarily the
  number of running nameservers).  This is useful for double-checking
  whether our calls to the various nameserver configuration functions
  have been successful.

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_count_nameservers().

  see: evdns_nameserver_add()

  </details>

  **C implementation:** [evdns.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2409)

  Source: [dns_compat.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-119) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [dns_compat.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-135) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_de13133b74486fb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_err_to_string`](../../docs/core_catalog/bindings/net.lm2#L11439)

  Convert a DNS error code to a string.

  **Result:** a string containing an explanation of the error code

  **Call shape [`evdns_err_to_string`](../../docs/core_catalog/bindings/net.lm2#L11439):**

  ```lm2
  net\event\libevent\evdns_err_to_string(input_err)
  ```

  **C implementation:** [evdns.c:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4067)

  Source: [dns.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-285) · [LMX adapter: net.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11432) · [dns.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-292) · [LMX adapter: net.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11432)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8cfa2f49ac4f6674).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_get_global_base`](../../docs/core_catalog/bindings/net.lm2#L15542)

  Return the global evdns_base created by event_init() and used by the other deprecated functions.

  **Call shape [`evdns_get_global_base`](../../docs/core_catalog/bindings/net.lm2#L15542):**

  ```lm2
  net\event\libevent\evdns_get_global_base()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated because use of the global
  evdns_base is error-prone.

  </details>

  **C implementation:** [evdns.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-383)

  Source: [dns_compat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-74) · [LMX adapter: net.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15536) · [dns_compat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-82) · [LMX adapter: net.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15536)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c28b906639162a8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_init`](../../docs/core_catalog/bindings/net.lm2#L15478)

  Initialize the asynchronous DNS library.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_init`](../../docs/core_catalog/bindings/net.lm2#L15478):**

  ```lm2
  net\event\libevent\evdns_init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function initializes support for non-blocking name resolution by
  calling evdns_resolv_conf_parse() on UNIX and
  evdns_config_windows_nameservers() on Windows.

  deprecated: This function is deprecated because it always uses the current
  event base, and is easily confused by multiple calls to event_init(), and
  so is not safe for multithreaded use.  Additionally, it allocates a global
  structure that only one thread can use. The replacement is
  evdns_base_new().

  see: evdns_shutdown()

  </details>

  **C implementation:** [evdns.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4055)

  Source: [dns_compat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-54) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [dns_compat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-71) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ed1be4a534686786).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L17381)

  Add a nameserver.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L17381):**

  ```lm2
  net\event\libevent\evdns_nameserver_add(input_address)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The address should be an IPv4 address in network byte order.
  The type of address is chosen so that it matches in_addr.s_addr.

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_nameserver_add().

  see: evdns_nameserver_ip_add()

  </details>

  **C implementation:** [evdns.c:2620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2620)

  Source: [dns_compat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-102) · [LMX adapter: net.lm2:17374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-17374) · [dns_compat.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-117) · [LMX adapter: net.lm2:17374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-17374)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0a8e0a2dc3c013b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L10371)

  Add a nameserver.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L10371):**

  ```lm2
  net\event\libevent\evdns_nameserver_ip_add(input_ip_as_string)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This wraps the evdns_nameserver_add() function by parsing a string as an IP
  address and adds it as a nameserver.

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_nameserver_ip_add().

  see: evdns_nameserver_add()

  </details>

  **C implementation:** [evdns.c:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2672)

  Source: [dns_compat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-168) · [LMX adapter: net.lm2:10364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10364) · [dns_compat.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-182) · [LMX adapter: net.lm2:10364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10364)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_85c60de4273b12f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L11781)

  Parse a resolv.conf file.

  **Result:** 0 if successful, or various positive error codes if an error
  occurred (see above)

  **Call shape [`evdns_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L11781):**

  ```lm2
  net\event\libevent\evdns_resolv_conf_parse(input_flags input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The 'flags' parameter determines what information is parsed from the
  resolv.conf file. See the man page for resolv.conf for the format of this
  file.

  The following directives are not parsed from the file: sortlist, rotate,
  no-check-names, inet6, debug.

  If this function encounters an error, the possible return values are: 1 =
  failed to open file, 2 = failed to stat file, 3 = file too large, 4 = out of
  memory, 5 = short read from file, 6 = no nameservers listed in the file

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_resolv_conf_parse().

  see: resolv.conf(3), evdns_config_windows_nameservers()

  </details>

  **C implementation:** [evdns.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3728)

  Source: [dns_compat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-270) · [LMX adapter: net.lm2:11772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11772) · [dns_compat.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-296) · [LMX adapter: net.lm2:11772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11772)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b64b653ea7facd00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resume`](../../docs/core_catalog/bindings/net.lm2#L15485)

  Resume normal operation and continue any suspended resolve requests.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_resume`](../../docs/core_catalog/bindings/net.lm2#L15485):**

  ```lm2
  net\event\libevent\evdns_resume()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Re-attempt resolves left in limbo after an earlier call to
  evdns_clear_nameservers_and_suspend().

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_resume().

  see: evdns_clear_nameservers_and_suspend()

  </details>

  **C implementation:** [evdns.c:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2499)

  Source: [dns_compat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-152) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [dns_compat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-166) · [LMX adapter: net.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_981755167c6bbbd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_search_add`](../../docs/core_catalog/bindings/net.lm2#L10349)

  Add a domain to the list of search domains

  **Call shape [`evdns_search_add`](../../docs/core_catalog/bindings/net.lm2#L10349):**

  ```lm2
  net\event\libevent\evdns_search_add(input_domain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_search_add().

  </details>

  **C implementation:** [evdns.c:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3181)

  Source: [dns_compat.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-308) · [LMX adapter: net.lm2:10344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10344) · [dns_compat.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-318) · [LMX adapter: net.lm2:10344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10344)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eb6a83188878671b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_search_clear`](../../docs/core_catalog/bindings/net.lm2#L15613)

  Clear the list of search domains.

  **Call shape [`evdns_search_clear`](../../docs/core_catalog/bindings/net.lm2#L15613):**

  ```lm2
  net\event\libevent\evdns_search_clear()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_search_clear().

  </details>

  **C implementation:** [evdns.c:3131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3131)

  Source: [dns_compat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-298) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [dns_compat.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-306) · [LMX adapter: net.lm2:15600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_afe93db6ce0b69e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L10429)

  Set the 'ndots' parameter for searches.

  **Call shape [`evdns_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L10429):**

  ```lm2
  net\event\libevent\evdns_search_ndots_set(input_ndots)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the number of dots which, when found in a name, causes
  the first query to be without any search domain.

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_search_ndots_set().

  </details>

  **C implementation:** [evdns.c:3195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3195)

  Source: [dns_compat.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-320) · [LMX adapter: net.lm2:10424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10424) · [dns_compat.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-333) · [LMX adapter: net.lm2:10424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10424)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f2e3f52ddc9703a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_set_log_fn`](../../docs/core_catalog/bindings/net.lm2#L10728)

  Set the callback function to handle DNS log messages. If this callback is not set, evdns log messages are handled with the regular Libevent logging system.

  **Call shape [`evdns_set_log_fn`](../../docs/core_catalog/bindings/net.lm2#L10728):**

  ```lm2
  net\event\libevent\evdns_set_log_fn(input_fn)
  ```

  **C implementation:** [evdns.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-439)

  Source: [dns.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-567) · [LMX adapter: net.lm2:10722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10722) · [dns.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-575) · [LMX adapter: net.lm2:10722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10722)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_14a2f8295f36de73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_set_option`](../../docs/core_catalog/bindings/net.lm2#L11479)

  Set the value of a configuration option.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_set_option`](../../docs/core_catalog/bindings/net.lm2#L11479):**

  ```lm2
  net\event\libevent\evdns_set_option(input_option input_val input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The currently available configuration options are:

  ndots, timeout, max-timeouts, max-inflight, and attempts

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_set_option().

  </details>

  **C implementation:** [evdns.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3576)

  Source: [dns_compat.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-251) · [LMX adapter: net.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11469) · [dns_compat.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-268) · [LMX adapter: net.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11469)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7bc999be1e9ea6bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_set_random_bytes_fn`](../../docs/core_catalog/bindings/net.lm2#L10776)

  Set a callback used to generate random bytes. By default, we use the same function as passed to evdns_set_transaction_id_fn to generate bytes two at a time. If a function is provided here, it's also used to generate transaction IDs.

  **Call shape [`evdns_set_random_bytes_fn`](../../docs/core_catalog/bindings/net.lm2#L10776):**

  ```lm2
  net\event\libevent\evdns_set_random_bytes_fn(input_fn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: This function has no effect in Libevent 2.0.4-alpha and later,
  since Libevent now provides its own secure RNG.

  </details>

  **C implementation:** [evdns.c:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1327)

  Source: [dns.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-590) · [LMX adapter: net.lm2:10769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10769) · [dns.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-600) · [LMX adapter: net.lm2:10769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10769)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e681641ccf39b6aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_set_transaction_id_fn`](../../docs/core_catalog/bindings/net.lm2#L10800)

  Set a callback that will be invoked to generate transaction IDs. By default, we pick transaction IDs based on the current clock time, which is bad for security.

  **Call shape [`evdns_set_transaction_id_fn`](../../docs/core_catalog/bindings/net.lm2#L10800):**

  ```lm2
  net\event\libevent\evdns_set_transaction_id_fn(input_fn)
  ```

  **C implementation:** [evdns.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1322)

  Source: [dns.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-577) · [LMX adapter: net.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10793) · [dns.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-588) · [LMX adapter: net.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10793)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_95dccda8052e2146).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_shutdown`](../../docs/core_catalog/bindings/net.lm2#L11464)

  Shut down the asynchronous DNS resolver and terminate all active requests.

  **Call shape [`evdns_shutdown`](../../docs/core_catalog/bindings/net.lm2#L11464):**

  ```lm2
  net\event\libevent\evdns_shutdown(input_fail_requests)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the 'fail_requests' option is enabled, all active requests will return
  an empty result with the error flag set to DNS_ERR_SHUTDOWN. Otherwise,
  the requests will be silently discarded.

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_shutdown().

  see: evdns_init()

  </details>

  **C implementation:** [evdns.c:4185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4185)

  Source: [dns_compat.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-84) · [LMX adapter: net.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11458) · [dns_compat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-100) · [LMX adapter: net.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11458)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b761cb3f5bd608a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L16902)

  Release storage allocated by evutil_getaddrinfo or evdns_getaddrinfo.

  **Call shape [`evutil_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L16902):**

  ```lm2
  net\event\libevent\evutil_freeaddrinfo(input_ai)
  ```

  **C implementation:** [evutil.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1577)

  Source: [util.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-811) · [LMX adapter: net.lm2:16897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16897) · [util.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-813) · [LMX adapter: net.lm2:16897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16897)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ce9665dc2743099c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### DNS records and responses

Parsing reads fields of a particular record type; server operations construct a response.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `socket`, `flags`, `callback`, `user_data`, `req` | Socket is the DNS server socket; base services its events, and callback receives requests with user_data. Req is the request being processed; flags selects server behavior or response flags. |
| `name`, `n`, `addrs`, `cname`, `in`, `inaddr_name`, `hostname`, `ttl` | Name supplies the record name. A/AAAA reads n addresses from addrs; CNAME reads cname. PTR associates in/inaddr_name with hostname. Ttl is in seconds. |
| `section`, `type`, `dns_class`, `datalen`, `is_name`, `data` | Add_reply selects the record section, type, and class; data contains datalen bytes or a DNS name when is_name is set. |
| `sa`, `addr_len`, `err` | Get_requesting_addr writes the sender address into sa with addr_len-byte capacity. Respond sends the response with DNS result code err. |

- [`net\event\evdns_add_server_port`](../../docs/core_catalog/bindings/net.lm2#L11748)

  As evdns_server_new_with_base.

  **Call shape [`evdns_add_server_port`](../../docs/core_catalog/bindings/net.lm2#L11748):**

  ```lm2
  net\event\libevent\evdns_add_server_port(input_socket input_flags input_callback input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated because it does not allow the
  caller to specify which even_base it uses.  The recommended
  function is evdns_add_server_port_with_base().

  </details>

  **C implementation:** [evdns.c:1757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1757)

  Source: [dns_compat.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-335) · [LMX adapter: net.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11736) · [dns_compat.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-345) · [LMX adapter: net.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11736)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8fa483fc2c17b195).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_add_server_port_with_base`](../../docs/core_catalog/bindings/net.lm2#L13895)

  Create a new DNS server port.

  **Result:** an evdns_server_port structure for this server port or NULL if
  an error occurred.

  **Call shape [`evdns_add_server_port_with_base`](../../docs/core_catalog/bindings/net.lm2#L13895):**

  ```lm2
  net\event\libevent\evdns_add_server_port_with_base(input_base input_socket input_flags input_callback input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1726)

  Source: [evdns.c:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1724) · [dns.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-643) · [LMX adapter: net.lm2:13880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13880)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_799f57d505f061f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_a_reply`](../../docs/core_catalog/bindings/net.lm2#L13701)

  exported function

  **Call shape [`evdns_server_request_add_a_reply`](../../docs/core_catalog/bindings/net.lm2#L13701):**

  ```lm2
  net\event\libevent\evdns_server_request_add_a_reply(input_req input_name input_n input_addrs input_ttl)
  ```

  **C implementation:** [evdns.c:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1851)

  Source: [evdns.c:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1849) · [dns.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-671) · [LMX adapter: net.lm2:13687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13687)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_381cc6042d1846c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/bindings/net.lm2#L13711)

  exported function

  **Call shape [`evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/bindings/net.lm2#L13711):**

  ```lm2
  net\event\libevent\evdns_server_request_add_aaaa_reply(input_req input_name input_n input_addrs input_ttl)
  ```

  **C implementation:** [evdns.c:1860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1860)

  Source: [evdns.c:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1858) · [dns.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-673) · [LMX adapter: net.lm2:13687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13687)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2e5760c67a7bafc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_cname_reply`](../../docs/core_catalog/bindings/net.lm2#L13682)

  exported function

  **Call shape [`evdns_server_request_add_cname_reply`](../../docs/core_catalog/bindings/net.lm2#L13682):**

  ```lm2
  net\event\libevent\evdns_server_request_add_cname_reply(input_req input_name input_cname input_ttl)
  ```

  **C implementation:** [evdns.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1893)

  Source: [evdns.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1891) · [dns.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-677) · [LMX adapter: net.lm2:13671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13671)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b81c8bbe519985c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_ptr_reply`](../../docs/core_catalog/bindings/net.lm2#L13776)

  exported function

  **Call shape [`evdns_server_request_add_ptr_reply`](../../docs/core_catalog/bindings/net.lm2#L13776):**

  ```lm2
  net\event\libevent\evdns_server_request_add_ptr_reply(input_req input_in input_inaddr_name input_hostname input_ttl)
  ```

  **C implementation:** [evdns.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1869)

  Source: [evdns.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1867) · [dns.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-675) · [LMX adapter: net.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13763)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_66b6066da8cddcab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_reply`](../../docs/core_catalog/bindings/net.lm2#L13758)

  Functions to add an answer to an in-progress DNS reply.

  **Call shape [`evdns_server_request_add_reply`](../../docs/core_catalog/bindings/net.lm2#L13758):**

  ```lm2
  net\event\libevent\evdns_server_request_add_reply(input_req input_section input_name input_type input_dns_class input_ttl input_datalen input_is_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1778)

  Source: [evdns.c:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1776) · [dns.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-666) · [LMX adapter: net.lm2:13740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13740)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_43ea2308600523bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_drop`](../../docs/core_catalog/bindings/net.lm2#L16412)

  Free a DNS request without sending back a reply.

  **Call shape [`evdns_server_request_drop`](../../docs/core_catalog/bindings/net.lm2#L16412):**

  ```lm2
  net\event\libevent\evdns_server_request_drop(input_req)
  ```

  <a id="worked-capi_ac091d22e584d78b"></a>
  **LMX example · `evdns_server_request_drop`**

  Compare the result of `evdns_server_request_drop` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net\event\libevent\evdns_server_request_drop(req)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2156)

  Source: [evdns.c:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2154) · [dns.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-684) · [LMX adapter: net.lm2:16406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16406)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ac091d22e584d78b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_get_requesting_addr`](../../docs/core_catalog/bindings/net.lm2#L13791)

  Get the address that made a DNS request.

  **Call shape [`evdns_server_request_get_requesting_addr`](../../docs/core_catalog/bindings/net.lm2#L13791):**

  ```lm2
  net\event\libevent\evdns_server_request_get_requesting_addr(input_req input_sa input_addr_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:2165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2165)

  Source: [evdns.c:2163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2163) · [dns.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-690) · [LMX adapter: net.lm2:13781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13781)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0cbbb6b3e89a932b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_respond`](../../docs/core_catalog/bindings/net.lm2#L13724)

  Send back a response to a DNS request, and free the request structure.

  **Call shape [`evdns_server_request_respond`](../../docs/core_catalog/bindings/net.lm2#L13724):**

  ```lm2
  net\event\libevent\evdns_server_request_respond(input_req input_err)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2008)

  Source: [evdns.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2006) · [dns.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-679) · [LMX adapter: net.lm2:13716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13716)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a1a786dcc153bc7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_set_flags`](../../docs/core_catalog/bindings/net.lm2#L13735)

  Sets some flags in a reply we're building. Allows setting of the AA or RD flags

  **Call shape [`evdns_server_request_set_flags`](../../docs/core_catalog/bindings/net.lm2#L13735):**

  ```lm2
  net\event\libevent\evdns_server_request_set_flags(input_req input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  </details>

  **C implementation:** [evdns.c:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1902)

  Source: [evdns.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1900) · [dns.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-660) · [LMX adapter: net.lm2:13728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13728)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_10e2d0e9ad3ea970).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

### Queries and cancellation

A query retains the record type and callback; cancellation ends its pending result.

| Arguments | Purpose and use |
| --- | --- |
| `base`, `dns_base`, `name`, `in`, `nodename`, `servname`, `hints_in`, `flags` | Base/dns_base selects the resolver. Name/nodename and servname supplies the name/service; in is the reverse-lookup address. Hints_in constrains address family/type; flags controls resolution. |
| `callback`, `ptr`, `cb`, `arg`, `res`, `req` | Asynchronous callback/cb receives the result with ptr/arg. Evutil_getaddrinfo returns the list through res. Req is the request handle to cancel. |

- [`net\event\evdns_base_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L13511)

  Lookup an A record for a given name.

  **Result:** an evdns_request object if successful, or NULL if an error occurred.

  **Call shape [`evdns_base_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L13511):**

  ```lm2
  net\event\libevent\evdns_base_resolve_ipv4(input_base input_name input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  see: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

  </details>

  **C implementation:** [evdns.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2918)

  Source: [evdns.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2916) · [dns.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-382) · [LMX adapter: net.lm2:13496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13496)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_02cc02a7111188e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L13522)

  Lookup an AAAA record for a given name.

  **Result:** an evdns_request object if successful, or NULL if an error occurred.

  **Call shape [`evdns_base_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L13522):**

  ```lm2
  net\event\libevent\evdns_base_resolve_ipv6(input_base input_name input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  see: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

  </details>

  **C implementation:** [evdns.c:2955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2955)

  Source: [evdns.c:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2953) · [dns.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-396) · [LMX adapter: net.lm2:13496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13496)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_fbac7dc5f8b88385).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L13623)

  Lookup a PTR record for a given IP address.

  **Result:** an evdns_request object if successful, or NULL if an error occurred.

  **Call shape [`evdns_base_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L13623):**

  ```lm2
  net\event\libevent\evdns_base_resolve_reverse(input_base input_in input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

  </details>

  **C implementation:** [evdns.c:2990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2990)

  Source: [dns.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-413) · [LMX adapter: net.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13608) · [dns.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-425) · [LMX adapter: net.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13608)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8eddfd2058a04b44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L13603)

  Lookup a PTR record for a given IPv6 address.

  **Result:** an evdns_request object if successful, or NULL if an error occurred.

  **Call shape [`evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L13603):**

  ```lm2
  net\event\libevent\evdns_base_resolve_reverse_ipv6(input_base input_in input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

  </details>

  **C implementation:** [evdns.c:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3024)

  Source: [dns.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-428) · [LMX adapter: net.lm2:13588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13588) · [dns.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-440) · [LMX adapter: net.lm2:13588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13588)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_225bcf2b3c13c06d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L13652)

  Cancels a pending DNS resolution request.

  **Call shape [`evdns_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L13652):**

  ```lm2
  net\event\libevent\evdns_cancel_request(input_base input_req)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function

  see: evdns_base_resolve_ipv4(), evdns_base_resolve_ipv6, evdns_base_resolve_reverse

  </details>

  **C implementation:** [evdns.c:2882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2882)

  Source: [evdns.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2880) · [dns.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-442) · [LMX adapter: net.lm2:13645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13645)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_54500d07803e88fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L13491)

  Make a non-blocking getaddrinfo request using the dns_base in 'dns_base'.

  **Call shape [`evdns_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L13491):**

  ```lm2
  net\event\libevent\evdns_getaddrinfo(input_dns_base input_nodename input_servname input_hints_in input_cb input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If we can answer the request immediately (with an error or not!), then we
  invoke cb immediately and return NULL.  Otherwise we return
  an evdns_getaddrinfo_request and invoke cb later.

  When the callback is invoked, we pass as its first argument the error code
  that getaddrinfo would return (or 0 for no error).  As its second argument,
  we pass the evutil_addrinfo structures we found (or NULL on error).  We
  pass 'arg' as the third argument.

  Limitations:

  - The AI_V4MAPPED and AI_ALL flags are not currently implemented.
  - For ai_socktype, we only handle SOCKTYPE_STREAM, SOCKTYPE_UDP, and 0.
  - For ai_protocol, we only handle IPPROTO_TCP, IPPROTO_UDP, and 0.

  </details>

  **C implementation:** [evdns.c:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4704)

  Source: [dns.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-701) · [LMX adapter: net.lm2:13475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13475) · [dns.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-719) · [LMX adapter: net.lm2:13475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13475)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cce549c09fbf80d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_getaddrinfo_cancel`](../../docs/core_catalog/bindings/net.lm2#L16391)

  Cancel an in-progress evdns_getaddrinfo. This MUST NOT be called after the getaddrinfo's callback has been invoked. The resolves will be canceled, and the callback will be invoked with the error EVUTIL_EAI_CANCEL.

  **Call shape [`evdns_getaddrinfo_cancel`](../../docs/core_catalog/bindings/net.lm2#L16391):**

  ```lm2
  net\event\libevent\evdns_getaddrinfo_cancel(input_req)
  ```

  <a id="worked-capi_3b87e7b31e4110b3"></a>
  **LMX example · `evdns_getaddrinfo_cancel`**

  Count calls to `evdns_getaddrinfo_cancel` while processing the next item.

  ```lm2
  if: hasItem
      net\event\libevent\evdns_getaddrinfo_cancel(req)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [evdns.c:4836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4836)

  Source: [dns.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-725) · [LMX adapter: net.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16385) · [dns.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-729) · [LMX adapter: net.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16385)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3b87e7b31e4110b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L11574)

  Lookup an A record for a given name.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L11574):**

  ```lm2
  net\event\libevent\evdns_resolve_ipv4(input_name input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_resolve_ipv4().

  see: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

  </details>

  **C implementation:** [evdns.c:2945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2945)

  Source: [dns_compat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-184) · [LMX adapter: net.lm2:11561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11561) · [dns_compat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-199) · [LMX adapter: net.lm2:11561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11561)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_040544eb9f3899d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L11584)

  Lookup an AAAA record for a given name.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L11584):**

  ```lm2
  net\event\libevent\evdns_resolve_ipv6(input_name input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

  </details>

  **C implementation:** [evdns.c:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2983)

  Source: [dns_compat.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-201) · [LMX adapter: net.lm2:11561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11561) · [dns_compat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-212) · [LMX adapter: net.lm2:11561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11561)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e0a3d05a8394a85c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L12082)

  Lookup a PTR record for a given IP address.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L12082):**

  ```lm2
  net\event\libevent\evdns_resolve_reverse(input_in input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_resolve_reverse().

  see: evdns_resolve_reverse_ipv6()

  </details>

  **C implementation:** [evdns.c:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3018)

  Source: [dns_compat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-217) · [LMX adapter: net.lm2:12069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12069) · [dns_compat.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-232) · [LMX adapter: net.lm2:12069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12069)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_01dc36860f7d1a5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L12064)

  Lookup a PTR record for a given IPv6 address.

  **Result:** 0 if successful, or -1 if an error occurred

  **Call shape [`evdns_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L12064):**

  ```lm2
  net\event\libevent\evdns_resolve_reverse_ipv6(input_in input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated because it does not allow the
  caller to specify which evdns_base it applies to.  The recommended
  function is evdns_base_resolve_reverse_ipv6().

  see: evdns_resolve_reverse_ipv6()

  </details>

  **C implementation:** [evdns.c:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3058)

  Source: [dns_compat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-234) · [LMX adapter: net.lm2:12051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12051) · [dns_compat.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-249) · [LMX adapter: net.lm2:12051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12051)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9fb0ad58aaf8746d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L11497)

  This function clones getaddrinfo for systems that don't have it. For full details, see RFC 3493, section 6.1.

  **Call shape [`evutil_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L11497):**

  ```lm2
  net\event\libevent\evutil_getaddrinfo(input_nodename input_servname input_hints_in input_res)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Limitations:
  - When the system has no getaddrinfo, we fall back to gethostbyname_r or
  gethostbyname, with their attendant issues.
  - The AI_V4MAPPED and AI_ALL flags are not currently implemented.

  For a nonblocking variant, see evdns_getaddrinfo.

  </details>

  **C implementation:** [evutil.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1386)

  Source: [util.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-796) · [LMX adapter: net.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11484) · [util.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-808) · [LMX adapter: net.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11484)

  [Full method reference](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3dea7e5af079b4e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
