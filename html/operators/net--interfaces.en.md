# Network interfaces and routing

Network interfaces and routing — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

An interface represents a device’s network attachment. Configure its address and state before routing and address-configuration protocols. ARP and Neighbor Discovery associate network addresses with neighboring nodes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19306) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-interfaces"></a>
## Network interfaces and routing

### Automatic address configuration

Configuration and conflict detection coordinate an interface address with its network.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif is the interface on which address configuration runs. Acd/autoip/dhcp/dhcp6 is the attached state of the corresponding protocol. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr is the IPv4 address under test. Acd_conflict_callback receives address-conflict notifications. |
| `num_ntp_servers`, `ntp_server_addrs` | The NTP-server address array obtained through DHCP and its element count. |

- [`net\acd_add`](../../docs/core_catalog/bindings/net.lm2#L21943)

  **Call shape [`acd_add`](../../docs/core_catalog/bindings/net.lm2#L21943):**

  ```lm2
  net\lwip\acd_add(input_netif input_acd input_acd_conflict_callback)
  ```

  **C implementation:** [acd.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-118)

  Source: [acd.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-107) · [acd.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=en#line-92) · [LMX adapter: net.lm2:21934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21934)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_907798970a2bc82c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L24927)

  **Call shape [`acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L24927):**

  ```lm2
  net\lwip\acd_network_changed_link_down(input_netif)
  ```

  **C implementation:** [acd.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-227)

  Source: [acd.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-220) · [acd.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=en#line-99) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_395fb0360b2dee01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_remove`](../../docs/core_catalog/bindings/net.lm2#L21929)

  **Call shape [`acd_remove`](../../docs/core_catalog/bindings/net.lm2#L21929):**

  ```lm2
  net\lwip\acd_remove(input_netif input_acd)
  ```

  **C implementation:** [acd.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-152)

  Source: [acd.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-144) · [acd.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=en#line-94) · [LMX adapter: net.lm2:21923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2299749bf298ca43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_start`](../../docs/core_catalog/bindings/net.lm2#L21957)

  **Call shape [`acd_start`](../../docs/core_catalog/bindings/net.lm2#L21957):**

  ```lm2
  net\lwip\acd_start(input_netif input_acd input_ipaddr)
  ```

  **C implementation:** [acd.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-182)

  Source: [acd.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-173) · [acd.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=en#line-95) · [LMX adapter: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21948)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d3f90e1c08523466).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_stop`](../../docs/core_catalog/bindings/net.lm2#L24655)

  **Call shape [`acd_stop`](../../docs/core_catalog/bindings/net.lm2#L24655):**

  ```lm2
  net\lwip\acd_stop(input_acd)
  ```

  **C implementation:** [acd.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-210)

  Source: [acd.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-203) · [acd.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=en#line-96) · [LMX adapter: net.lm2:24650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24650)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2eb24ef827204025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L24195)

  Has to be called in loop every ACD_TMR_INTERVAL milliseconds

  **Call shape [`acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L24195):**

  ```lm2
  net\lwip\acd_tmr()
  ```

  **C implementation:** [acd.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-240)

  Source: [acd.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-236) · [acd.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=en#line-98) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e1a2e1ecd5a902fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L21631)

  for lwIP internal use by ip4.c

  **Call shape [`autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L21631):**

  ```lm2
  net\lwip\autoip_accept_packet(input_netif input_addr)
  ```

  **C implementation:** [autoip.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-372)

  Source: [autoip.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-79) · [LMX adapter: net.lm2:21623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21623) · [autoip.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-80) · [LMX adapter: net.lm2:21623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21623)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f1e41b6874cf469f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L24933)

  Handle a possible change in the network configuration: link down

  **Call shape [`autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L24933):**

  ```lm2
  net\lwip\autoip_network_changed_link_down(input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If there is an AutoIP address configured and AutoIP is in cooperation
  with DHCP, then stop the autoip module. When the link goes up, we do not want
  the autoip module to start again. DHCP will initiate autoip when needed.

  </details>

  **C implementation:** [autoip.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-323)

  Source: [autoip.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-315) · [autoip.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-76) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f66c684f6afeff86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L24939)

  Handle a possible change in the network configuration: link up

  **Call shape [`autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L24939):**

  ```lm2
  net\lwip\autoip_network_changed_link_up(input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If there is an AutoIP address configured and AutoIP is not in cooperation
  with DHCP, start probing for previous address.

  </details>

  **C implementation:** [autoip.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-302)

  Source: [autoip.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-295) · [autoip.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-75) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ab92322c56f6b8b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L24944)

  **Call shape [`autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L24944):**

  ```lm2
  net\lwip\autoip_remove_struct(input_netif)
  ```

  **C implementation:** [autoip.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-119)

  Source: [autoip.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-112) · [autoip.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-72) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9f86d64a069be10a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21968)

  **Call shape [`autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21968):**

  ```lm2
  net\lwip\autoip_set_struct(input_netif input_autoip)
  ```

  **C implementation:** [autoip.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-98)

  Source: [autoip.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-89) · [autoip.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-71) · [LMX adapter: net.lm2:21962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21962)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2a52ae5f6d71607f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_start`](../../docs/core_catalog/bindings/net.lm2#L24859)

  **Call shape [`autoip_start`](../../docs/core_catalog/bindings/net.lm2#L24859):**

  ```lm2
  net\lwip\autoip_start(input_netif)
  ```

  **C implementation:** [autoip.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-244)

  Source: [autoip.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-237) · [autoip.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-73) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_118617fdabd5d75e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L24864)

  **Call shape [`autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L24864):**

  ```lm2
  net\lwip\autoip_stop(input_netif)
  ```

  **C implementation:** [autoip.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-341)

  Source: [autoip.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-334) · [autoip.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-74) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4ef8ea9ffeb8a5cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L24950)

  Remove a struct dhcp6 previously set to the netif using dhcp6_set_struct()

  **Call shape [`dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L24950):**

  ```lm2
  net\lwip\dhcp6_cleanup(input_netif)
  ```

  **C implementation:** [dhcp6.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-206)

  Source: [dhcp6.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-197) · [dhcp6.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-77) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e2da781a28557e8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L24955)

  **Call shape [`dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L24955):**

  ```lm2
  net\lwip\dhcp6_disable(input_netif)
  ```

  **C implementation:** [dhcp6.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-346)

  Source: [dhcp6.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-83) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f613129591c2b502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L24869)

  **Call shape [`dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L24869):**

  ```lm2
  net\lwip\dhcp6_enable_stateful(input_netif)
  ```

  **C implementation:** [dhcp6.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-299)

  Source: [dhcp6.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-287) · [dhcp6.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-81) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0a74f7ca5b43eb03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L24874)

  **Call shape [`dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L24874):**

  ```lm2
  net\lwip\dhcp6_enable_stateless(input_netif)
  ```

  **C implementation:** [dhcp6.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-316)

  Source: [dhcp6.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-82) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a796aa71c1db6222).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L23908)

  This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. See LWIP_DHCP6_MAX_NTP_SERVERS

  **Call shape [`dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L23908):**

  ```lm2
  net\lwip\dhcp6_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
  ```

  Source: [dhcp6.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-90) · [LMX adapter: net.lm2:23900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23900) · [dhcp6.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-93) · [LMX adapter: net.lm2:23900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23900)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c68fb5f378c3c7a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21990)

  **Call shape [`dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21990):**

  ```lm2
  net\lwip\dhcp6_set_struct(input_netif input_dhcp6)
  ```

  **C implementation:** [dhcp6.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-185)

  Source: [dhcp6.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-176) · [dhcp6.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-76) · [LMX adapter: net.lm2:21984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21984)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6a6878cced9053f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24206)

  DHCPv6 timeout handling (this function must be called every 500ms, see `DHCP6_TIMER_MSECS`).

  **Call shape [`dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24206):**

  ```lm2
  net\lwip\dhcp6_tmr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A DHCPv6 server is expected to respond within a short period of time.
  This timer checks whether an outstanding DHCPv6 request is timed out.

  </details>

  **C implementation:** [dhcp6.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-799)

  Source: [dhcp6.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-791) · [dhcp6.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-85) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e3c73f8aa70b0479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L24961)

  Remove a struct dhcp previously set to the netif using dhcp_set_struct()

  **Call shape [`dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L24961):**

  ```lm2
  net\lwip\dhcp_cleanup(input_netif)
  ```

  **C implementation:** [dhcp.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-778)

  Source: [dhcp.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-772) · [dhcp.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-123) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed5e0240268671df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L24212)

  to be called every minute

  **Call shape [`dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L24212):**

  ```lm2
  net\lwip\dhcp_coarse_tmr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The DHCP timer that checks for lease renewal/rebind timeouts.
  Must be called once a minute (see `DHCP_COARSE_TIMER_SECS`).

  </details>

  **C implementation:** [dhcp.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-510)

  Source: [dhcp.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-505) · [dhcp.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-135) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a53b589669814bf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L24218)

  to be called every half second

  **Call shape [`dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L24218):**

  ```lm2
  net\lwip\dhcp_fine_tmr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DHCP transaction timeout handling (this function must be called every 500ms,
  see `DHCP_FINE_TIMER_MSECS`).

  A DHCP server is expected to respond within a short period of time.
  This timer checks whether an outstanding DHCP request is timed out.

  </details>

  **C implementation:** [dhcp.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-548)

  Source: [dhcp.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-540) · [dhcp.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-137) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_eacd092dbb91bfee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L24966)

  **Call shape [`dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L24966):**

  ```lm2
  net\lwip\dhcp_inform(input_netif)
  ```

  **C implementation:** [dhcp.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-895)

  Source: [dhcp.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-884) · [dhcp.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-131) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe9b04d40546e076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L24972)

  Handle a possible change in the network configuration.

  **Call shape [`dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L24972):**

  ```lm2
  net\lwip\dhcp_network_changed_link_up(input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This enters the REBOOTING state to verify that the currently bound
  address is still valid.

  </details>

  **C implementation:** [dhcp.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-939)

  Source: [dhcp.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-933) · [dhcp.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-132) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f2e1406464ca804f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L24879)

  **Call shape [`dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L24879):**

  ```lm2
  net\lwip\dhcp_release(input_netif)
  ```

  **C implementation:** [dhcp.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1401)

  Source: [dhcp.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-128) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3e14345f8bf765d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L24977)

  **Call shape [`dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L24977):**

  ```lm2
  net\lwip\dhcp_release_and_stop(input_netif)
  ```

  **C implementation:** [dhcp.c:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1326)

  Source: [dhcp.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1319) · [dhcp.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-130) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cd411715f7345edd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L24884)

  **Call shape [`dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L24884):**

  ```lm2
  net\lwip\dhcp_renew(input_netif)
  ```

  **C implementation:** [dhcp.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1158)

  Source: [dhcp.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1151) · [dhcp.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-127) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2fb3ee10a85a5f64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L23895)

  This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. See LWIP_DHCP_MAX_NTP_SERVERS

  **Call shape [`dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L23895):**

  ```lm2
  net\lwip\dhcp_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
  ```

  Source: [dhcp.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-141) · [LMX adapter: net.lm2:23887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23887) · [dhcp.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-144) · [LMX adapter: net.lm2:23887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23887)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_07d1c8f1ff2654e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21979)

  **Call shape [`dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21979):**

  ```lm2
  net\lwip\dhcp_set_struct(input_netif input_dhcp)
  ```

  **C implementation:** [dhcp.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-757)

  Source: [dhcp.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-748) · [dhcp.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-122) · [LMX adapter: net.lm2:21973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21973)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_60c2f2e62bf4f5a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L24890)

  **Result:** lwIP error code
  - ERR_OK - No error
  - ERR_MEM - Out of memory

  **Call shape [`dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L24890):**

  ```lm2
  net\lwip\dhcp_start(input_netif)
  ```

  <a id="worked-capi_6894b861e4d9b024"></a>
  **LMX example · `dhcp_start`**

  Call `dhcp_start` once and compare the status with the one expected for this case.

  ```lm2
  net\lwip\err_t: observed := net\lwip\dhcp_start(netif)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [dhcp.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-807)

  Source: [dhcp.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-793) · [dhcp.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-126) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6894b861e4d9b024).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L24982)

  **Call shape [`dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L24982):**

  ```lm2
  net\lwip\dhcp_stop(input_netif)
  ```

  **C implementation:** [dhcp.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1413)

  Source: [dhcp.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-129) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923) · [dhcp.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1413)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bcf8de7c1f1bd33e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### ARP and neighbor discovery

These protocols maintain information about neighboring nodes and link-layer addresses.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | The interface and neighbor address select an ARP/ND entry. Ethaddr supplies the Ethernet address when adding a static entry. |
| `i`, `eth_ret` | Get_entry takes index i and returns IP-address, interface and Ethernet-address pointers through ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr is a received ARP header; p is an incoming packet. Q is the outgoing packet sent after neighbor-address resolution. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | IPv6 RA flags select DHCPv6 configuration. Addr_idx/new_state reports an address-slot change to MLD. Type selects the ARP-entry kind for netifapi. |

- [`net\acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L22002)

  Handles every incoming ARP Packet, called by etharp_input().

  **Call shape [`acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L22002):**

  ```lm2
  net\lwip\acd_arp_reply(input_netif input_hdr)
  ```

  **C implementation:** [acd.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-376)

  Source: [acd.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-369) · [acd.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=en#line-97) · [LMX adapter: net.lm2:21995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21995)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_42f66d3a4f6f2ddd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L22155)

  This function is called from nd6 module when an RA message is received It triggers DHCPv6 requests (if enabled).

  **Call shape [`dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L22155):**

  ```lm2
  net\lwip\dhcp6_nd6_ra_trigger(input_netif input_managed_addr_config input_other_config)
  ```

  **C implementation:** [dhcp6.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-586)

  Source: [dhcp6.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-582) · [dhcp6.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=en#line-87) · [LMX adapter: net.lm2:22145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22145)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_46104737c1e4af67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L21674)

  Send an ARP request packet announcing an ipaddr. Used to send announce messages for address conflict detection.

  **Result:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Call shape [`etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L21674):**

  ```lm2
  net\lwip\etharp_acd_announce(input_netif input_ipaddr)
  ```

  **C implementation:** [etharp.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1243)

  Source: [etharp.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1232) · [etharp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-93) · [LMX adapter: net.lm2:21664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21664)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_312aaa78ceaf49e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L21683)

  Send an ARP request packet probing for an ipaddr. Used to send probe messages for address conflict detection.

  **Result:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Call shape [`etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L21683):**

  ```lm2
  net\lwip\etharp_acd_probe(input_netif input_ipaddr)
  ```

  **C implementation:** [etharp.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1225)

  Source: [etharp.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1214) · [etharp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-92) · [LMX adapter: net.lm2:21664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21664)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c351bfc9cf71538d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L20666)

  Add a new static entry to the ARP table. If an entry exists for the specified IP address, this entry is overwritten. If packets are queued for the specified IP address, they are sent out.

  **Result:** See return values of etharp_add_static_entry

  **Call shape [`etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L20666):**

  ```lm2
  net\lwip\etharp_add_static_entry(input_ipaddr input_ethaddr)
  ```

  **C implementation:** [etharp.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-504)

  Source: [etharp.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-495) · [etharp.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-97) · [LMX adapter: net.lm2:20656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20656)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8f2d4eb2ab8a59ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L24990)

  For Ethernet network interfaces, we might want to send "gratuitous ARP"; this is an ARP packet sent by a node in order to spontaneously cause other nodes to update an entry in their ARP cache. From RFC 3220 "IP Mobility Support for IPv4" section 4.6.

  **Call shape [`etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L24990):**

  ```lm2
  net\lwip\etharp_cleanup_netif(input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Remove all ARP table entries of the specified netif.

  </details>

  **C implementation:** [etharp.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-560)

  Source: [etharp.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-554) · [etharp.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-84) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0ef08da96bd50972).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L23734)

  Possibility to iterate over stable ARP table entries

  **Result:** 1 on valid index, 0 otherwise

  **Call shape [`etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L23734):**

  ```lm2
  net\lwip\etharp_get_entry(input_i input_ipaddr input_netif input_eth_ret)
  ```

  **C implementation:** [etharp.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-613)

  Source: [etharp.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-603) · [etharp.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-80) · [LMX adapter: net.lm2:23721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23721)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_40aea94f9effbf16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_input`](../../docs/core_catalog/bindings/net.lm2#L22635)

  Responds to ARP requests to us. Upon ARP replies to us, add entry to cache send out queued IP packets. Updates cache with snooped address pairs.

  **Call shape [`etharp_input`](../../docs/core_catalog/bindings/net.lm2#L22635):**

  ```lm2
  net\lwip\etharp_input(input_p input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Should be called for incoming ARP packets. The pbuf in the argument
  is freed by this function.

  see: pbuf_free()

  </details>

  **C implementation:** [etharp.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-642)

  Source: [etharp.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-629) · [etharp.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-101) · [LMX adapter: net.lm2:22627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22627)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4e88d873d0be72e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_output`](../../docs/core_catalog/bindings/net.lm2#L22032)

  Resolve and fill-in Ethernet address header for outgoing IP packet.

  **Result:** - ERR_RTE No route to destination (no gateway to external networks),
  or the return type of either etharp_query() or ethernet_output().

  **Call shape [`etharp_output`](../../docs/core_catalog/bindings/net.lm2#L22032):**

  ```lm2
  net\lwip\etharp_output(input_netif input_q input_ipaddr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For IP multicast and broadcast, corresponding Ethernet addresses
  are selected and the packet is transmitted on the link.

  For unicast addresses, the packet is submitted to etharp_query(). In
  case the IP address is outside the local network, the IP address of
  the gateway is used.

  </details>

  **C implementation:** [etharp.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-792)

  Source: [etharp.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-773) · [etharp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-81) · [LMX adapter: net.lm2:22020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22020)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9899343a133ddb9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_query`](../../docs/core_catalog/bindings/net.lm2#L21815)

  Send an ARP request for the given IP address and/or queue a packet.

  **Result:** - ERR_BUF Could not make room for Ethernet header.
  - ERR_MEM Hardware address unknown, and no more ARP entries available
  to query for address or queue the packet.
  - ERR_MEM Could not queue packet due to memory shortage.
  - ERR_RTE No route to destination (no gateway to external networks).
  - ERR_ARG Non-unicast address given, those will not appear in ARP cache.

  **Call shape [`etharp_query`](../../docs/core_catalog/bindings/net.lm2#L21815):**

  ```lm2
  net\lwip\etharp_query(input_netif input_ipaddr input_q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the IP address was not yet in the cache, a pending ARP cache entry
  is added and an ARP request is sent for the given address. The packet
  is queued on this entry.

  If the IP address was already pending in the cache, a new ARP request
  is sent for the given address. The packet is queued on this entry.

  If the IP address was already stable in the cache, and a packet is
  given, it is directly sent and no ARP request is sent out.

  If the IP address was already stable in the cache, and no packet is
  given, an ARP request is sent out.

  note: q must only be ONE packet, not a packet queue!

  </details>

  **C implementation:** [etharp.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-934)

  Source: [etharp.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-900) · [etharp.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-82) · [LMX adapter: net.lm2:21800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21800)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cc883c437a424632).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L24509)

  Remove a static entry from the ARP table previously added with a call to etharp_add_static_entry.

  **Result:** ERR_OK: entry removed
  ERR_MEM: entry wasn't found
  ERR_ARG: entry wasn't a static entry but a dynamic one

  **Call shape [`etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L24509):**

  ```lm2
  net\lwip\etharp_remove_static_entry(input_ipaddr)
  ```

  **C implementation:** [etharp.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-530)

  Source: [etharp.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-521) · [etharp.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-98) · [LMX adapter: net.lm2:24502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24502)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e50fe97fdd682966).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_request`](../../docs/core_catalog/bindings/net.lm2#L21692)

  Send an ARP request packet asking for ipaddr.

  **Result:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Call shape [`etharp_request`](../../docs/core_catalog/bindings/net.lm2#L21692):**

  ```lm2
  net\lwip\etharp_request(input_netif input_ipaddr)
  ```

  **C implementation:** [etharp.c:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1207)

  Source: [etharp.c:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1197) · [etharp.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-83) · [LMX adapter: net.lm2:21664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21664)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_70f8b298ed8e449f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L24237)

  Clears expired entries in the ARP table.

  **Call shape [`etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L24237):**

  ```lm2
  net\lwip\etharp_tmr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function should be called every ARP_TMR_INTERVAL milliseconds (1 second),
  in order to expire entries in the ARP table.

  </details>

  **C implementation:** [etharp.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-198)

  Source: [etharp.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-191) · [etharp.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-77) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4f239176f94d27ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L21912)

  ARP (for atTable and ipNetToMediaTable)

  **Call shape [`mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L21912):**

  ```lm2
  net\lwip\mib2_add_arp_entry(input_ni input_ip)
  ```

  Source: [snmp.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-150) · [LMX adapter: net.lm2:21905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21905) · [snmp.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-151) · [LMX adapter: net.lm2:21905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21905)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_aa863d246e086e7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L21918)

  **Call shape [`mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L21918):**

  ```lm2
  net\lwip\mib2_remove_arp_entry(input_ni input_ip)
  ```

  Source: [snmp.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-152) · [LMX adapter: net.lm2:21905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21905)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c3224574f1cf001d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L22116)

  The state of a local IPv6 address entry is about to change. If needed, join or leave the solicited-node multicast group for the address.

  **Call shape [`nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L22116):**

  ```lm2
  net\lwip\nd6_adjust_mld_membership(input_netif input_addr_idx input_new_state)
  ```

  **C implementation:** [nd6.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2455)

  Source: [nd6.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2446) · [nd6.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-80) · [LMX adapter: net.lm2:22106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22106)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0077a721975b5bef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L25008)

  Remove all prefix, neighbor_cache and router entries of the specified netif.

  **Call shape [`nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L25008):**

  ```lm2
  net\lwip\nd6_cleanup_netif(input_netif)
  ```

  **C implementation:** [nd6.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2418)

  Source: [nd6.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2412) · [nd6.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-78) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_de31049dae22e6e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L24307)

  Clear the destination cache.

  **Call shape [`nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L24307):**

  ```lm2
  net\lwip\nd6_clear_destination_cache()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This operation may be necessary for consistency in the light of changing
  local addresses and/or use of the gateway hook.

  </details>

  **C implementation:** [nd6.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-1654)

  Source: [nd6.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-1647) · [nd6.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-71) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b4a0d16f3bf0ad06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L24545)

  Find a router-announced route to the given destination. This route may be based on an on-link prefix or a default router.

  **Result:** the netif to use for the destination, or NULL if none found

  **Call shape [`nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L24545):**

  ```lm2
  net\lwip\nd6_find_route(input_ip6addr)
  ```

  <a id="worked-capi_b1a9f029ea1ca89b"></a>
  **LMX example · `nd6_find_route`**

  Save the address returned by `nd6_find_route` and check it before accessing the data.

  ```lm2
  @net\lwip\struct_netif: address := net\lwip\nd6_find_route(ip6addr)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  If a suitable route is found, the returned netif is guaranteed to be in a
  suitable state (up, link up) to be used for packet transmission.

  </details>

  **C implementation:** [nd6.c:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-1783)

  Source: [nd6.c:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-1772) · [nd6.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-72) · [LMX adapter: net.lm2:24537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24537)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b1a9f029ea1ca89b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L20710)

  Get the Path MTU for a destination.

  **Result:** the Path MTU, if known, or the netif default MTU

  **Call shape [`nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L20710):**

  ```lm2
  net\lwip\nd6_get_destination_mtu(input_ip6addr input_netif)
  ```

  **C implementation:** [nd6.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2340)

  Source: [nd6.c:2332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2332) · [nd6.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-74) · [LMX adapter: net.lm2:20701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20701)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dfdea0c0b621b850).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_input`](../../docs/core_catalog/bindings/net.lm2#L22616)

  Process an incoming neighbor discovery message

  **Call shape [`nd6_input`](../../docs/core_catalog/bindings/net.lm2#L22616):**

  ```lm2
  net\lwip\nd6_input(input_p input_inp)
  ```

  **C implementation:** [nd6.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-342)

  Source: [nd6.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-335) · [nd6.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-70) · [LMX adapter: net.lm2:22588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22588)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c243659f5a6a242d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L24556)

  Provide the Neighbor discovery process with a hint that a destination is reachable. Called by tcp_receive when ACKs are received or sent (as per RFC). This is useful to avoid sending NS messages every 30 seconds.

  **Call shape [`nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L24556):**

  ```lm2
  net\lwip\nd6_reachability_hint(input_ip6addr)
  ```

  **C implementation:** [nd6.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2372)

  Source: [nd6.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2362) · [nd6.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-76) · [LMX adapter: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24549)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c9410607e4a10e11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L25014)

  Netif was added, set up, or reconnected (link up)

  **Call shape [`nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L25014):**

  ```lm2
  net\lwip\nd6_restart_netif(input_netif)
  ```

  **C implementation:** [nd6.c:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2482)

  Source: [nd6.c:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2480) · [nd6.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-82) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_42ce915fb24ba7f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24313)

  Periodic timer for Neighbor discovery functions:

  **Call shape [`nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24313):**

  ```lm2
  net\lwip\nd6_tmr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - Update neighbor reachability states
  - Update destination cache entries age
  - Update invalidation timers of default routers and on-link prefixes
  - Update lifetimes of our addresses
  - Perform duplicate address detection (DAD) for our addresses
  - Send router solicitations

  </details>

  **C implementation:** [nd6.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-988)

  Source: [nd6.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-977) · [nd6.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-69) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db79dd845028272f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L20680)

  **Call shape [`netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L20680):**

  ```lm2
  net\lwip\netifapi_arp_add(input_ipaddr input_ethaddr input_type)
  ```

  Source: [netifapi.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-65) · [LMX adapter: net.lm2:20671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20671) · [netifapi.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-66) · [LMX adapter: net.lm2:20671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20671)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_df342eb4b91db5a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L20635)

  **Call shape [`netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L20635):**

  ```lm2
  net\lwip\netifapi_arp_remove(input_ipaddr input_type)
  ```

  Source: [netifapi.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-67) · [LMX adapter: net.lm2:20628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20628) · [netifapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-68) · [LMX adapter: net.lm2:20628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20628)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c1812061a00274e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### Interface state and routes

An interface stores addresses and attachment state; routes select an outgoing path for a packet.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp selects an interface; default_multicast_netif sets the multicast default. Pcb is a TCP/UDP/raw endpoint to bind, or a UDP endpoint for MIB accounting. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw supplies IPv4 configuration; src/dest/ip6addr are used for route selection. Dflt marks a default route in MIB accounting. |
| `p`, `q`, `state`, `init`, `input` | P/q are packets for input processing or output. State is driver data; init and input are interface-initialization and packet-processing callbacks. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks handle interface changes; reason/args describe a specific event. Netifapi_common invokes voidfunc or errtfunc in the network context. |
| `idx`, `index`, `name` | Idx/index selects an interface. Index_to_name writes name; name_to_index reads name and returns the index directly or through index in netifapi. |

- [`net\ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L22048)

  Resolve and fill-in Ethernet address header for outgoing IPv6 packet.

  **Result:** - ERR_OK or the return value of `nd6_get_next_hop_addr_or_queue`.

  **Call shape [`ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L22048):**

  ```lm2
  net\lwip\ethip6_output(input_netif input_q input_ip6addr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For IPv6 multicast, corresponding Ethernet addresses
  are selected and the packet is transmitted on the link.

  For unicast addresses, ask the ND6 module what to do. It will either let us
  send the the packet right away, or queue the packet for later itself, unless
  an error occurs.

  anycast addresses

  </details>

  **C implementation:** [ethip6.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fethip6.c&lang=en#line-79)

  Source: [ethip6.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fethip6.c&lang=en#line-59) · [ethip6.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fethip6.h&lang=en#line-60) · [LMX adapter: net.lm2:22037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22037)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_29bf98ae91968c32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_route`](../../docs/core_catalog/bindings/net.lm2#L24480)

  Finds the appropriate network interface for a given IP address. It searches the list of network interfaces linearly. A match is found if the masked IP address of the network interface equals the masked IP address given to the function.

  **Result:** the netif on which to send to reach dest

  **Call shape [`ip4_route`](../../docs/core_catalog/bindings/net.lm2#L24480):**

  ```lm2
  net\lwip\ip4_route(input_dest)
  ```

  <a id="worked-capi_16d7d9553fafaa51"></a>
  **LMX example · `ip4_route`**

  Save the address returned by `ip4_route` and check it before accessing the data.

  ```lm2
  @net\lwip\struct_netif: address := net\lwip\ip4_route(dest)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [ip4.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-152)

  Source: [ip4.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-142) · [ip4.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-65) · [LMX adapter: net.lm2:24471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24471)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_16d7d9553fafaa51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L24521)

  Source based IPv4 routing must be fully implemented in LWIP_HOOK_IP4_ROUTE_SRC(). This function only provides the parameters.

  **Call shape [`ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L24521):**

  ```lm2
  net\lwip\ip4_route_src(input_src input_dest)
  ```

  **C implementation:** [ip4.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-129)

  Source: [ip4.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-124) · [ip4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-67) · [LMX adapter: net.lm2:24513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24513)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1a66d6533ad6d85b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L24850)

  **Call shape [`ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L24850):**

  ```lm2
  net\lwip\ip4_set_default_multicast_netif(input_default_multicast_netif)
  ```

  **C implementation:** [ip4.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-117)

  Source: [ip4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-92) · [LMX adapter: net.lm2:24846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24846)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_69cefb56b8280869).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_route`](../../docs/core_catalog/bindings/net.lm2#L24571)

  Finds the appropriate network interface for a given IPv6 address. It tries to select a netif following a sequence of heuristics: 1) if there is only 1 netif, return it 2) if the destination is a zoned address, match its zone to a netif 3) if the either the source or destination address is a scoped address, match the source address's zone (if set) or address (if not) to a netif 4) tries to match the destination subnet to a configured address 5) tries to find a router-announced route 6) tries to match the (unscoped) source address to the netif 7) returns the default netif, if configured

  **Result:** the netif on which to send to reach dest

  **Call shape [`ip6_route`](../../docs/core_catalog/bindings/net.lm2#L24571):**

  ```lm2
  net\lwip\ip6_route(input_src input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that each of the two given addresses may or may not be properly zoned.

  </details>

  **C implementation:** [ip6.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-86)

  Source: [ip6.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-67) · [ip6.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-60) · [LMX adapter: net.lm2:24560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24560)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ad155e1d9b9d3264).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L25061)

  IP

  **Call shape [`mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L25061):**

  ```lm2
  net\lwip\mib2_add_ip4(input_ni)
  ```

  Source: [snmp.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-158) · [LMX adapter: net.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25056) · [snmp.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-160) · [LMX adapter: net.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25056)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5203b0521c95e3d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L23929)

  **Call shape [`mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L23929):**

  ```lm2
  net\lwip\mib2_add_route_ip4(input_dflt input_ni)
  ```

  Source: [snmp.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-162) · [LMX adapter: net.lm2:23923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e6d254a3a5081903).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L25067)

  network interface

  **Call shape [`mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L25067):**

  ```lm2
  net\lwip\mib2_netif_added(input_ni)
  ```

  Source: [snmp.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-145) · [LMX adapter: net.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25056) · [snmp.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-146) · [LMX adapter: net.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25056)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_90ed24bc31f6ab2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L25072)

  **Call shape [`mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L25072):**

  ```lm2
  net\lwip\mib2_netif_removed(input_ni)
  ```

  Source: [snmp.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-147) · [LMX adapter: net.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25056)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fc288ed8a8dcc284).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L25077)

  **Call shape [`mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L25077):**

  ```lm2
  net\lwip\mib2_remove_ip4(input_ni)
  ```

  Source: [snmp.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-161) · [LMX adapter: net.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25056)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5933a92fa3dff48f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L23935)

  **Call shape [`mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L23935):**

  ```lm2
  net\lwip\mib2_remove_route_ip4(input_dflt input_ni)
  ```

  Source: [snmp.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-163) · [LMX adapter: net.lm2:23923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d64d18566764310).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L25284)

  UDP

  **Call shape [`mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L25284):**

  ```lm2
  net\lwip\mib2_udp_bind(input_pcb)
  ```

  Source: [snmp.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-166) · [LMX adapter: net.lm2:25279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25279) · [snmp.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-168) · [LMX adapter: net.lm2:25279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25279)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f3cb358d030f7da6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L25289)

  **Call shape [`mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L25289):**

  ```lm2
  net\lwip\mib2_udp_unbind(input_pcb)
  ```

  Source: [snmp.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=en#line-169) · [LMX adapter: net.lm2:25279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25279)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_28ae781bea111340).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netif_add`](../../docs/core_catalog/bindings/net.lm2#L21732)

  **Call shape [`netif_add`](../../docs/core_catalog/bindings/net.lm2#L21732):**

  ```lm2
  net\lwip\netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
  ```

  **C implementation:** [netif.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-287)

  Source: [netif.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-434) · [LMX adapter: net.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21717)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_35529b994836cf07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:434 (lwip: netif_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-434) · [LMX adapter: net.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21717)

- [`net\netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20923)

  **Call shape [`netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20923):**

  ```lm2
  net\lwip\netif_add_ext_callback(input_callback input_fn)
  ```

  **C implementation:** [netif.c:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1797)

  Source: [netif.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1790) · [netif.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-679) · [LMX adapter: net.lm2:20917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20917)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a204c6682593bc24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:679 (lwip: netif_add_ext_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-679) · [LMX adapter: net.lm2:20917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20917)

- [`net\netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L24181)

  **Call shape [`netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L24181):**

  ```lm2
  net\lwip\netif_alloc_client_data_id()
  ```

  **C implementation:** [netif.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1343)

  Source: [netif.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-231) · [LMX adapter: net.lm2:24176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24176)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_03593eb47009e65d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:231 (lwip: netif_alloc_client_data_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-231) · [LMX adapter: net.lm2:24176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24176)

- [`net\netif_find`](../../docs/core_catalog/bindings/net.lm2#L19442)

  Returns a network interface given its name. The name is of the form "et0", where the first two letters are the "name" field in the netif structure, and the digit is in the num field in the same structure.

  **Call shape [`netif_find`](../../docs/core_catalog/bindings/net.lm2#L19442):**

  ```lm2
  net\lwip\netif_find(input_name)
  ```

  **C implementation:** [netif.c:1757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1757)

  Source: [netif.c:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1749) · [netif.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-444) · [LMX adapter: net.lm2:19434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19434)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f4b723c11549279b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:448 (lwip: netif_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-448) · [LMX adapter: net.lm2:19434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19434)

- [`net\netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L26171)

  **Call shape [`netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L26171):**

  ```lm2
  net\lwip\netif_get_by_index(input_idx)
  ```

  **C implementation:** [netif.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1732)

  Source: [netif.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1725) · [netif.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-575) · [LMX adapter: net.lm2:26166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26166)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a0295b7154379415).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:575 (lwip: netif_get_by_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-575) · [LMX adapter: net.lm2:26166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26166)

- [`net\netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L24125)

  **Call shape [`netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L24125):**

  ```lm2
  net\lwip\netif_get_loopif()
  ```

  **C implementation:** [netif.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-147)

  Source: [netif.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-690) · [LMX adapter: net.lm2:24120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24120)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_feefafc097b56ff4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:690 (lwip: netif_get_loopif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-690) · [LMX adapter: net.lm2:24120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24120)

- [`net\netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L23871)

  **Call shape [`netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L23871):**

  ```lm2
  net\lwip\netif_index_to_name(input_idx input_name)
  ```

  **C implementation:** [netif.c:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1712)

  Source: [netif.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1703) · [netif.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-574) · [LMX adapter: net.lm2:23864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23864)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4c979b25e57cf4bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:574 (lwip: netif_index_to_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-574) · [LMX adapter: net.lm2:23864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23864)

- [`net\netif_init`](../../docs/core_catalog/bindings/net.lm2#L24328)

  **Call shape [`netif_init`](../../docs/core_catalog/bindings/net.lm2#L24328):**

  ```lm2
  net\lwip\netif_init()
  ```

  **C implementation:** [netif.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-188)

  Source: [netif.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-429) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d18722e49727f89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:429 (lwip: netif_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-429) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

- [`net\netif_input`](../../docs/core_catalog/bindings/net.lm2#L22578)

  **Call shape [`netif_input`](../../docs/core_catalog/bindings/net.lm2#L22578):**

  ```lm2
  net\lwip\netif_input(input_p input_inp)
  ```

  **C implementation:** [netif.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-228)

  Source: [netif.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-529) · [LMX adapter: net.lm2:22543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22543)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_abd89e473fe62380).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:529 (lwip: netif_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-529) · [LMX adapter: net.lm2:22543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22543)

- [`net\netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L21538)

  Invoke extended netif status event

  **Call shape [`netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L21538):**

  ```lm2
  net\lwip\netif_invoke_ext_callback(input_netif input_reason input_args)
  ```

  **C implementation:** [netif.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1847)

  Source: [netif.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1840) · [netif.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-681) · [LMX adapter: net.lm2:21529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21529)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c8642f30d3661118).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:681 (lwip: netif_invoke_ext_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-681) · [LMX adapter: net.lm2:21529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21529)

- [`net\netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L22015)

  **Result:** ERR_OK if the packet has been sent
  ERR_MEM if the pbuf used to copy the packet couldn't be allocated

  **Call shape [`netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L22015):**

  ```lm2
  net\lwip\netif_loop_output(input_netif input_p)
  ```

  **C implementation:** [netif.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1123)

  Source: [netif.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1107) · [netif.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-522) · [LMX adapter: net.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22007)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ffc15dab90e065ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:522 (lwip: netif_loop_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-522) · [LMX adapter: net.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22007)

- [`net\netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L19451)

  **Call shape [`netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L19451):**

  ```lm2
  net\lwip\netif_name_to_index(input_name)
  ```

  **C implementation:** [netif.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1693)

  Source: [netif.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1685) · [netif.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-573) · [LMX adapter: net.lm2:19446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19446)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1d0923af3de69e40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:573 (lwip: netif_name_to_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-573) · [LMX adapter: net.lm2:19446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19446)

- [`net\netif_poll`](../../docs/core_catalog/bindings/net.lm2#L25022)

  Call netif_poll() in the main loop of your application. This is to prevent reentering non-reentrant functions like tcp_input(). Packets passed to netif_loop_output() are put on a list that is passed to netif->input() by netif_poll().

  **Call shape [`netif_poll`](../../docs/core_catalog/bindings/net.lm2#L25022):**

  ```lm2
  net\lwip\netif_poll(input_netif)
  ```

  **C implementation:** [netif.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1254)

  Source: [netif.c:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1247) · [netif.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-523) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f575f96bfec1aa93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:523 (lwip: netif_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-523) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

- [`net\netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L24334)

  Calls netif_poll() for every netif on the netif_list.

  **Call shape [`netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L24334):**

  ```lm2
  net\lwip\netif_poll_all()
  ```

  **C implementation:** [netif.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1324)

  Source: [netif.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1320) · [netif.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-525) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_522e0a31b7c9120b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:525 (lwip: netif_poll_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-525) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

- [`net\netif_remove`](../../docs/core_catalog/bindings/net.lm2#L25027)

  **Call shape [`netif_remove`](../../docs/core_catalog/bindings/net.lm2#L25027):**

  ```lm2
  net\lwip\netif_remove(input_netif)
  ```

  **C implementation:** [netif.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-766)

  Source: [netif.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-759) · [netif.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-442) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_04871a337bcf44d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:442 (lwip: netif_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-442) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

- [`net\netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L24645)

  **Call shape [`netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L24645):**

  ```lm2
  net\lwip\netif_remove_ext_callback(input_callback)
  ```

  **C implementation:** [netif.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1814)

  Source: [netif.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1808) · [netif.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-680) · [LMX adapter: net.lm2:24641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24641)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e8d72d0d47d1d530).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:680 (lwip: netif_remove_ext_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-680) · [LMX adapter: net.lm2:24641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24641)

- [`net\netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L25032)

  **Call shape [`netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L25032):**

  ```lm2
  net\lwip\netif_set_default(input_netif)
  ```

  **C implementation:** [netif.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-851)

  Source: [netif.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-843) · [netif.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-450) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b269b28cb5e4ff12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:450 (lwip: netif_set_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-450) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

- [`net\netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L25037)

  **Call shape [`netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L25037):**

  ```lm2
  net\lwip\netif_set_down(input_netif)
  ```

  **C implementation:** [netif.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-951)

  Source: [netif.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-475) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_16635fd59f351bde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:475 (lwip: netif_set_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-475) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

- [`net\netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L21660)

  **Call shape [`netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L21660):**

  ```lm2
  net\lwip\netif_set_gw(input_netif input_gw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: call netif_set_addr() if you also want to change ip address and netmask

  </details>

  **C implementation:** [netif.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-644)

  Source: [netif.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-634) · [netif.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-455) · [LMX adapter: net.lm2:21654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21654)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0cebaa745abd6dc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:455 (lwip: netif_set_gw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-455) · [LMX adapter: net.lm2:21654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21654)

- [`net\netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L21551)

  Ask if a link is up

  **Call shape [`netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L21551):**

  ```lm2
  net\lwip\netif_set_link_callback(input_netif input_link_callback)
  ```

  **C implementation:** [netif.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1096)

  Source: [netif.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-490) · [LMX adapter: net.lm2:21543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21543) · [netif.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-494) · [LMX adapter: net.lm2:21543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21543)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe218f40c8657c6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:494 (lwip: netif_set_link_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-494) · [LMX adapter: net.lm2:21543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21543)

- [`net\netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L25042)

  **Call shape [`netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L25042):**

  ```lm2
  net\lwip\netif_set_link_down(input_netif)
  ```

  **C implementation:** [netif.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1058)

  Source: [netif.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-489) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4a43a6c6f8c6acc2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:489 (lwip: netif_set_link_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-489) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

- [`net\netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L25047)

  **Call shape [`netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L25047):**

  ```lm2
  net\lwip\netif_set_link_up(input_netif)
  ```

  **C implementation:** [netif.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1020)

  Source: [netif.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-488) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_00d2eb4c22c1f45a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:488 (lwip: netif_set_link_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-488) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

- [`net\netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L21712)

  **Call shape [`netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L21712):**

  ```lm2
  net\lwip\netif_set_netmask(input_netif input_netmask)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: call netif_set_addr() if you also want to change ip address and
  default gateway

  </details>

  **C implementation:** [netif.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-583)

  Source: [netif.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-572) · [netif.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-454) · [LMX adapter: net.lm2:21706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21706)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_44ce142747b79a91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:454 (lwip: netif_set_netmask)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-454) · [LMX adapter: net.lm2:21706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21706)

- [`net\netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L21562)

  **Call shape [`netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L21562):**

  ```lm2
  net\lwip\netif_set_remove_callback(input_netif input_remove_callback)
  ```

  **C implementation:** [netif.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1005)

  Source: [netif.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-485) · [LMX adapter: net.lm2:21555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21555)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7673b90c0527cf01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:485 (lwip: netif_set_remove_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-485) · [LMX adapter: net.lm2:21555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21555)

- [`net\netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L21573)

  **Call shape [`netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L21573):**

  ```lm2
  net\lwip\netif_set_status_callback(input_netif input_status_callback)
  ```

  **C implementation:** [netif.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-989)

  Source: [netif.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-476) · [LMX adapter: net.lm2:21566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21566) · [netif.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-482) · [LMX adapter: net.lm2:21566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21566)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_83f5b2991594798d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:482 (lwip: netif_set_status_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-482) · [LMX adapter: net.lm2:21566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21566)

- [`net\netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L25052)

  **Call shape [`netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L25052):**

  ```lm2
  net\lwip\netif_set_up(input_netif)
  ```

  **C implementation:** [netif.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-873)

  Source: [netif.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-474) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_21727c4f53e30489).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:474 (lwip: netif_set_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-474) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

- [`net\netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L21751)

  **Call shape [`netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L21751):**

  ```lm2
  net\lwip\netifapi_netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
  ```

  Source: [netifapi.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-71) · [LMX adapter: net.lm2:21736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21736)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_edd96b6887cb2dd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L21589)

  **Call shape [`netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L21589):**

  ```lm2
  net\lwip\netifapi_netif_common(input_netif input_voidfunc input_errtfunc)
  ```

  Source: [netifapi.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-82) · [LMX adapter: net.lm2:21578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21578)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_613a2e0e994f9dfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L23882)

  **Call shape [`netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L23882):**

  ```lm2
  net\lwip\netifapi_netif_index_to_name(input_index input_name)
  ```

  Source: [netifapi.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-87) · [LMX adapter: net.lm2:23875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23875) · [netifapi.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-88) · [LMX adapter: net.lm2:23875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23875)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cd9b1fd312e9f766).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L20056)

  **Call shape [`netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L20056):**

  ```lm2
  net\lwip\netifapi_netif_name_to_index(input_name input_index)
  ```

  Source: [netifapi.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-85) · [LMX adapter: net.lm2:20049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20049) · [netifapi.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-86) · [LMX adapter: net.lm2:20049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20049)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d0a145bd2ffb61d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L23041)

  **Call shape [`raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L23041):**

  ```lm2
  net\lwip\raw_bind_netif(input_pcb input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: raw_disconnect()

  </details>

  **C implementation:** [raw.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-253)

  Source: [raw.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-240) · [raw.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-108) · [LMX adapter: net.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23035)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_829cc4a62fcccfc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L23235)

  **Call shape [`tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L23235):**

  ```lm2
  net\lwip\tcp_bind_netif(input_pcb input_netif)
  ```

  **C implementation:** [tcp.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-764)

  Source: [tcp.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-753) · [tcp.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-460) · [LMX adapter: net.lm2:23229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23229)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9542d41d1d963855).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L23407)

  **Call shape [`udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L23407):**

  ```lm2
  net\lwip\udp_bind_netif(input_pcb input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_disconnect()

  </details>

  **C implementation:** [udp.c:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1049)

  Source: [udp.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1036) · [udp.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-124) · [LMX adapter: net.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23401)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_18413ef7ead8d318).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### Multicast groups

Joining or leaving a group changes the multicast messages received by an interface.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | A multicast membership interface is specified by its object or local IPv4/IPv6 address. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr identifies a multicast group. Input takes packet p and interface inp; dest is the IGMP packet destination. |
| `igmp`, `name` | Stats_display_igmp prints igmp counters under label name. |

- [`net\igmp_init`](../../docs/core_catalog/bindings/net.lm2#L24243)

  Prototypes

  **Call shape [`igmp_init`](../../docs/core_catalog/bindings/net.lm2#L24243):**

  ```lm2
  net\lwip\igmp_init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize the IGMP module

  </details>

  **C implementation:** [igmp.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-114)

  Source: [igmp.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-110) · [igmp.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-89) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_28edd3dfacc9e0c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_input`](../../docs/core_catalog/bindings/net.lm2#L22663)

  Called from ip_input() if a new IGMP packet is received.

  **Call shape [`igmp_input`](../../docs/core_catalog/bindings/net.lm2#L22663):**

  ```lm2
  net\lwip\igmp_input(input_p input_inp input_dest)
  ```

  **C implementation:** [igmp.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-323)

  Source: [igmp.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-315) · [igmp.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-95) · [LMX adapter: net.lm2:22654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22654)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b2ae3fa1da364186).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24491)

  **Result:** ERR_OK if group was joined on the netif(s), an err_t otherwise

  **Call shape [`igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24491):**

  ```lm2
  net\lwip\igmp_joingroup(input_ifaddr input_groupaddr)
  ```

  **C implementation:** [igmp.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-449)

  Source: [igmp.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-440) · [igmp.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-96) · [LMX adapter: net.lm2:24484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24484)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_68f997ba96dc24b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21643)

  **Result:** ERR_OK if group was joined on the netif, an err_t otherwise

  **Call shape [`igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21643):**

  ```lm2
  net\lwip\igmp_joingroup_netif(input_netif input_groupaddr)
  ```

  **C implementation:** [igmp.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-485)

  Source: [igmp.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-476) · [igmp.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-97) · [LMX adapter: net.lm2:21635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21635)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_063946f401726412).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24498)

  **Result:** ERR_OK if group was left on the netif(s), an err_t otherwise

  **Call shape [`igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24498):**

  ```lm2
  net\lwip\igmp_leavegroup(input_ifaddr input_groupaddr)
  ```

  **C implementation:** [igmp.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-546)

  Source: [igmp.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-537) · [igmp.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-98) · [LMX adapter: net.lm2:24484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24484)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c5b0b76a00cc19a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21650)

  **Result:** ERR_OK if group was left on the netif, an err_t otherwise

  **Call shape [`igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21650):**

  ```lm2
  net\lwip\igmp_leavegroup_netif(input_netif input_groupaddr)
  ```

  **C implementation:** [igmp.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-581)

  Source: [igmp.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-572) · [igmp.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-99) · [LMX adapter: net.lm2:21635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21635)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8ad03bc7770b955a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L21619)

  Search for a group in the netif's igmp group list

  **Result:** a struct igmp_group* if the group has been found,
  NULL if the group wasn't found.

  **Call shape [`igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L21619):**

  ```lm2
  net\lwip\igmp_lookfor_group(input_ifp input_addr)
  ```

  <a id="worked-capi_54f1c6edf2a1cf79"></a>
  **LMX example · `igmp_lookfor_group`**

  Save the address returned by `igmp_lookfor_group` and check it before accessing the data.

  ```lm2
  @net\lwip\struct_igmp_group: address := net\lwip\igmp_lookfor_group(ifp addr)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [igmp.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-218)

  Source: [igmp.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-209) · [igmp.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-94) · [LMX adapter: net.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21610)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_54f1c6edf2a1cf79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L24996)

  Report IGMP memberships for this interface

  **Call shape [`igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L24996):**

  ```lm2
  net\lwip\igmp_report_groups(input_netif)
  ```

  **C implementation:** [igmp.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-192)

  Source: [igmp.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-186) · [igmp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-93) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_089bfc5f1e0f49b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_start`](../../docs/core_catalog/bindings/net.lm2#L24896)

  Start IGMP processing on interface

  **Call shape [`igmp_start`](../../docs/core_catalog/bindings/net.lm2#L24896):**

  ```lm2
  net\lwip\igmp_start(input_netif)
  ```

  **C implementation:** [igmp.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-128)

  Source: [igmp.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-122) · [igmp.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-91) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bc87f0e253f3b8aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L24902)

  Stop IGMP processing on interface

  **Call shape [`igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L24902):**

  ```lm2
  net\lwip\igmp_stop(input_netif)
  ```

  **C implementation:** [igmp.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-160)

  Source: [igmp.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-154) · [igmp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-92) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f602e99b05a8741b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L24250)

  The igmp timer function (both for NO_SYS=1 and =0) Should be called every IGMP_TMR_INTERVAL milliseconds (100 ms is default).

  **Call shape [`igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L24250):**

  ```lm2
  net\lwip\igmp_tmr()
  ```

  **C implementation:** [igmp.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-641)

  Source: [igmp.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-636) · [igmp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=en#line-100) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d92ef356058a4a25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_input`](../../docs/core_catalog/bindings/net.lm2#L22609)

  Process an input MLD message. Called by icmp6_input.

  **Call shape [`mld6_input`](../../docs/core_catalog/bindings/net.lm2#L22609):**

  ```lm2
  net\lwip\mld6_input(input_p input_inp)
  ```

  **C implementation:** [mld6.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-227)

  Source: [mld6.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-220) · [mld6.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-79) · [LMX adapter: net.lm2:22588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22588)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_33f510e43b8bd59b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24583)

  **Result:** ERR_OK if group was joined on the netif(s), an err_t otherwise

  **Call shape [`mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24583):**

  ```lm2
  net\lwip\mld6_joingroup(input_srcaddr input_groupaddr)
  ```

  **C implementation:** [mld6.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-315)

  Source: [mld6.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-299) · [mld6.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-80) · [LMX adapter: net.lm2:24575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24575)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_25a4cb7da8e8634f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21853)

  **Result:** ERR_OK if group was joined on the netif, an err_t otherwise

  **Call shape [`mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21853):**

  ```lm2
  net\lwip\mld6_joingroup_netif(input_netif input_groupaddr)
  ```

  **C implementation:** [mld6.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-347)

  Source: [mld6.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-337) · [mld6.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-81) · [LMX adapter: net.lm2:21845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21845)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3f07cbc5eea1ae07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24591)

  **Result:** ERR_OK if group was left on the netif(s), an err_t otherwise

  **Call shape [`mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24591):**

  ```lm2
  net\lwip\mld6_leavegroup(input_srcaddr input_groupaddr)
  ```

  **C implementation:** [mld6.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-404)

  Source: [mld6.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-391) · [mld6.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-82) · [LMX adapter: net.lm2:24575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24575)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2e7a79f70ca23a16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21860)

  **Result:** ERR_OK if group was left on the netif, an err_t otherwise

  **Call shape [`mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21860):**

  ```lm2
  net\lwip\mld6_leavegroup_netif(input_netif input_groupaddr)
  ```

  **C implementation:** [mld6.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-437)

  Source: [mld6.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-427) · [mld6.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-83) · [LMX adapter: net.lm2:21845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21845)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d8fc0866c21dde92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L21829)

  Search for a group that is joined on a netif

  **Result:** a struct mld_group* if the group has been found,
  NULL if the group wasn't found.

  **Call shape [`mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L21829):**

  ```lm2
  net\lwip\mld6_lookfor_group(input_ifp input_addr)
  ```

  **C implementation:** [mld6.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-144)

  Source: [mld6.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-135) · [mld6.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-78) · [LMX adapter: net.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21820)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cae7d0d9a52cc2b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L25002)

  Report MLD memberships for this interface

  **Call shape [`mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L25002):**

  ```lm2
  net\lwip\mld6_report_groups(input_netif)
  ```

  **C implementation:** [mld6.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-125)

  Source: [mld6.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-119) · [mld6.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-76) · [LMX adapter: net.lm2:24923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24923)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ba9da664485343fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L24908)

  Stop MLD processing on interface

  **Call shape [`mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L24908):**

  ```lm2
  net\lwip\mld6_stop(input_netif)
  ```

  **C implementation:** [mld6.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-96)

  Source: [mld6.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-90) · [mld6.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-75) · [LMX adapter: net.lm2:24854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f7fe6660942bc19f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24301)

  Periodic timer for mld processing. Must be called every MLD6_TMR_INTERVAL milliseconds (100).

  **Call shape [`mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24301):**

  ```lm2
  net\lwip\mld6_tmr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a delaying member expires, a membership report is sent.

  </details>

  **C implementation:** [mld6.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-496)

  Source: [mld6.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-489) · [mld6.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=en#line-77) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_960fc2472e5436cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L23096)

  **Call shape [`stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L23096):**

  ```lm2
  net\lwip\stats_display_igmp(input_igmp input_name)
  ```

  **C implementation:** [stats.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=en#line-83)

  Source: [stats.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=en#line-477) · [LMX adapter: net.lm2:23090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23090)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_60e5e7a3b4cfb1e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
