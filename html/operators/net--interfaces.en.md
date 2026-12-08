# Network interfaces and routing

Network interfaces and routing — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

An interface represents a device’s network attachment. Configure its address and state before routing and address-configuration protocols. ARP and Neighbor Discovery associate network addresses with neighboring nodes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18800) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-interfaces"></a>
## Network interfaces and routing

### Automatic address configuration

Configuration and conflict detection coordinate an interface address with its network.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif is the interface on which address configuration runs. Acd/autoip/dhcp/dhcp6 is the attached state of the corresponding protocol. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr is the IPv4 address under test. Acd_conflict_callback receives address-conflict notifications. |
| `num_ntp_servers`, `ntp_server_addrs` | The NTP-server address array obtained through DHCP and its element count. |

- [`net\acd_add`](../../docs/core_catalog/bindings/net.lm2#L21516)

  **Call shape [`acd_add`](../../docs/core_catalog/bindings/net.lm2#L21516):**

  ```lm2
  net\lwip\acd_add(input_netif input_acd input_acd_conflict_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [acd.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-118)

  Source: [acd.c:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L107) · [acd.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_907798970a2bc82c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L24501)

  **Call shape [`acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L24501):**

  ```lm2
  net\lwip\acd_network_changed_link_down(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [acd.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-227)

  Source: [acd.c:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L220) · [acd.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_395fb0360b2dee01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_remove`](../../docs/core_catalog/bindings/net.lm2#L21502)

  **Call shape [`acd_remove`](../../docs/core_catalog/bindings/net.lm2#L21502):**

  ```lm2
  net\lwip\acd_remove(input_netif input_acd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [acd.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-152)

  Source: [acd.c:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L144) · [acd.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2299749bf298ca43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_start`](../../docs/core_catalog/bindings/net.lm2#L21530)

  **Call shape [`acd_start`](../../docs/core_catalog/bindings/net.lm2#L21530):**

  ```lm2
  net\lwip\acd_start(input_netif input_acd input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [acd.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-182)

  Source: [acd.c:173](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L173) · [acd.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d3f90e1c08523466).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_stop`](../../docs/core_catalog/bindings/net.lm2#L24231)

  **Call shape [`acd_stop`](../../docs/core_catalog/bindings/net.lm2#L24231):**

  ```lm2
  net\lwip\acd_stop(input_acd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [acd.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-210)

  Source: [acd.c:203](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L203) · [acd.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2eb24ef827204025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L23772)

  Has to be called in loop every ACD_TMR_INTERVAL milliseconds

  **Call shape [`acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L23772):**

  ```lm2
  net\lwip\acd_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [acd.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-240)

  Source: [acd.c:236](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L236) · [acd.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e1a2e1ecd5a902fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L21195)

  for lwIP internal use by ip4.c

  **Call shape [`autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L21195):**

  ```lm2
  net\lwip\autoip_accept_packet(input_netif input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autoip.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-372)

  Source: [autoip.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L79) · [autoip.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f1e41b6874cf469f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L24507)

  Handle a possible change in the network configuration: link down

  **Call shape [`autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L24507):**

  ```lm2
  net\lwip\autoip_network_changed_link_down(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autoip.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-323)

  Source: [autoip.c:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L315) · [autoip.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f66c684f6afeff86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L24513)

  Handle a possible change in the network configuration: link up

  **Call shape [`autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L24513):**

  ```lm2
  net\lwip\autoip_network_changed_link_up(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autoip.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-302)

  Source: [autoip.c:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L295) · [autoip.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ab92322c56f6b8b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L24518)

  **Call shape [`autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L24518):**

  ```lm2
  net\lwip\autoip_remove_struct(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autoip.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-119)

  Source: [autoip.c:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L112) · [autoip.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9f86d64a069be10a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21541)

  **Call shape [`autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21541):**

  ```lm2
  net\lwip\autoip_set_struct(input_netif input_autoip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autoip.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-98)

  Source: [autoip.c:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L89) · [autoip.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2a52ae5f6d71607f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_start`](../../docs/core_catalog/bindings/net.lm2#L24433)

  **Call shape [`autoip_start`](../../docs/core_catalog/bindings/net.lm2#L24433):**

  ```lm2
  net\lwip\autoip_start(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autoip.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-244)

  Source: [autoip.c:237](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L237) · [autoip.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_118617fdabd5d75e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L24438)

  **Call shape [`autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L24438):**

  ```lm2
  net\lwip\autoip_stop(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autoip.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-341)

  Source: [autoip.c:334](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L334) · [autoip.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4ef8ea9ffeb8a5cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L24524)

  Remove a struct dhcp6 previously set to the netif using dhcp6_set_struct()

  **Call shape [`dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L24524):**

  ```lm2
  net\lwip\dhcp6_cleanup(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp6.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-206)

  Source: [dhcp6.c:197](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L197) · [dhcp6.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e2da781a28557e8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L24529)

  **Call shape [`dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L24529):**

  ```lm2
  net\lwip\dhcp6_disable(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp6.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-346)

  Source: [dhcp6.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f613129591c2b502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L24443)

  **Call shape [`dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L24443):**

  ```lm2
  net\lwip\dhcp6_enable_stateful(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp6.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-299)

  Source: [dhcp6.c:287](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L287) · [dhcp6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0a74f7ca5b43eb03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L24448)

  **Call shape [`dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L24448):**

  ```lm2
  net\lwip\dhcp6_enable_stateless(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp6.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-316)

  Source: [dhcp6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a796aa71c1db6222).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L23517)

  This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. See LWIP_DHCP6_MAX_NTP_SERVERS

  **Call shape [`dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L23517):**

  ```lm2
  net\lwip\dhcp6_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dhcp6.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L90) · [dhcp6.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c68fb5f378c3c7a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21563)

  **Call shape [`dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21563):**

  ```lm2
  net\lwip\dhcp6_set_struct(input_netif input_dhcp6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp6.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-185)

  Source: [dhcp6.c:176](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L176) · [dhcp6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6a6878cced9053f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23783)

  DHCPv6 timeout handling (this function must be called every 500ms, see `DHCP6_TIMER_MSECS`).

  **Call shape [`dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23783):**

  ```lm2
  net\lwip\dhcp6_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [dhcp6.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-799)

  Source: [dhcp6.c:791](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L791) · [dhcp6.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e3c73f8aa70b0479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L24535)

  Remove a struct dhcp previously set to the netif using dhcp_set_struct()

  **Call shape [`dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L24535):**

  ```lm2
  net\lwip\dhcp_cleanup(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-778)

  Source: [dhcp.c:772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L772) · [dhcp.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed5e0240268671df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L23789)

  to be called every minute

  **Call shape [`dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L23789):**

  ```lm2
  net\lwip\dhcp_coarse_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [dhcp.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-510)

  Source: [dhcp.c:505](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L505) · [dhcp.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a53b589669814bf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L23795)

  to be called every half second

  **Call shape [`dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L23795):**

  ```lm2
  net\lwip\dhcp_fine_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [dhcp.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-548)

  Source: [dhcp.c:540](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L540) · [dhcp.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_eacd092dbb91bfee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L24540)

  **Call shape [`dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L24540):**

  ```lm2
  net\lwip\dhcp_inform(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-895)

  Source: [dhcp.c:884](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L884) · [dhcp.h:131](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe9b04d40546e076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L24546)

  Handle a possible change in the network configuration.

  **Call shape [`dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L24546):**

  ```lm2
  net\lwip\dhcp_network_changed_link_up(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-939)

  Source: [dhcp.c:933](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L933) · [dhcp.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f2e1406464ca804f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L24453)

  **Call shape [`dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L24453):**

  ```lm2
  net\lwip\dhcp_release(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1401)

  Source: [dhcp.h:128](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3e14345f8bf765d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L24551)

  **Call shape [`dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L24551):**

  ```lm2
  net\lwip\dhcp_release_and_stop(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1326)

  Source: [dhcp.c:1319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1319) · [dhcp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cd411715f7345edd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L24458)

  **Call shape [`dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L24458):**

  ```lm2
  net\lwip\dhcp_renew(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1158)

  Source: [dhcp.c:1151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1151) · [dhcp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2fb3ee10a85a5f64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L23504)

  This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. See LWIP_DHCP_MAX_NTP_SERVERS

  **Call shape [`dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L23504):**

  ```lm2
  net\lwip\dhcp_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dhcp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L141) · [dhcp.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_07d1c8f1ff2654e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21552)

  **Call shape [`dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21552):**

  ```lm2
  net\lwip\dhcp_set_struct(input_netif input_dhcp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-757)

  Source: [dhcp.c:748](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L748) · [dhcp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_60c2f2e62bf4f5a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L24464)

  **Result:** lwIP error code
  - ERR_OK - No error
  - ERR_MEM - Out of memory

  **Call shape [`dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L24464):**

  ```lm2
  net\lwip\dhcp_start(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-807)

  Source: [dhcp.c:793](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L793) · [dhcp.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6894b861e4d9b024).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L24556)

  **Call shape [`dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L24556):**

  ```lm2
  net\lwip\dhcp_stop(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1413)

  Source: [dhcp.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L129) · [dhcp.c:1413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lwip/src/core/ipv4/dhcp.c#L1413)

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

- [`net\acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L21575)

  Handles every incoming ARP Packet, called by etharp_input().

  **Call shape [`acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L21575):**

  ```lm2
  net\lwip\acd_arp_reply(input_netif input_hdr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [acd.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-376)

  Source: [acd.c:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L369) · [acd.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_42f66d3a4f6f2ddd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L21730)

  This function is called from nd6 module when an RA message is received It triggers DHCPv6 requests (if enabled).

  **Call shape [`dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L21730):**

  ```lm2
  net\lwip\dhcp6_nd6_ra_trigger(input_netif input_managed_addr_config input_other_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp6.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=en#line-586)

  Source: [dhcp6.c:582](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L582) · [dhcp6.h:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_46104737c1e4af67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L21238)

  Send an ARP request packet announcing an ipaddr. Used to send announce messages for address conflict detection.

  **Result:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Call shape [`etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L21238):**

  ```lm2
  net\lwip\etharp_acd_announce(input_netif input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1243)

  Source: [etharp.c:1232](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1232) · [etharp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_312aaa78ceaf49e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L21247)

  Send an ARP request packet probing for an ipaddr. Used to send probe messages for address conflict detection.

  **Result:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Call shape [`etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L21247):**

  ```lm2
  net\lwip\etharp_acd_probe(input_netif input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1225)

  Source: [etharp.c:1214](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1214) · [etharp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c351bfc9cf71538d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L20243)

  Add a new static entry to the ARP table. If an entry exists for the specified IP address, this entry is overwritten. If packets are queued for the specified IP address, they are sent out.

  **Result:** See return values of etharp_add_static_entry

  **Call shape [`etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L20243):**

  ```lm2
  net\lwip\etharp_add_static_entry(input_ipaddr input_ethaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-504)

  Source: [etharp.c:495](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L495) · [etharp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8f2d4eb2ab8a59ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L24564)

  For Ethernet network interfaces, we might want to send "gratuitous ARP"; this is an ARP packet sent by a node in order to spontaneously cause other nodes to update an entry in their ARP cache. From RFC 3220 "IP Mobility Support for IPv4" section 4.6.

  **Call shape [`etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L24564):**

  ```lm2
  net\lwip\etharp_cleanup_netif(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-560)

  Source: [etharp.c:554](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L554) · [etharp.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0ef08da96bd50972).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L23343)

  Possibility to iterate over stable ARP table entries

  **Result:** 1 on valid index, 0 otherwise

  **Call shape [`etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L23343):**

  ```lm2
  net\lwip\etharp_get_entry(input_i input_ipaddr input_netif input_eth_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-613)

  Source: [etharp.c:603](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L603) · [etharp.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_40aea94f9effbf16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_input`](../../docs/core_catalog/bindings/net.lm2#L22234)

  Responds to ARP requests to us. Upon ARP replies to us, add entry to cache send out queued IP packets. Updates cache with snooped address pairs.

  **Call shape [`etharp_input`](../../docs/core_catalog/bindings/net.lm2#L22234):**

  ```lm2
  net\lwip\etharp_input(input_p input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-642)

  Source: [etharp.c:629](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L629) · [etharp.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4e88d873d0be72e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_output`](../../docs/core_catalog/bindings/net.lm2#L21605)

  Resolve and fill-in Ethernet address header for outgoing IP packet.

  **Result:** - ERR_RTE No route to destination (no gateway to external networks),
  or the return type of either etharp_query() or ethernet_output().

  **Call shape [`etharp_output`](../../docs/core_catalog/bindings/net.lm2#L21605):**

  ```lm2
  net\lwip\etharp_output(input_netif input_q input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-792)

  Source: [etharp.c:773](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L773) · [etharp.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9899343a133ddb9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_query`](../../docs/core_catalog/bindings/net.lm2#L21387)

  Send an ARP request for the given IP address and/or queue a packet.

  **Result:** - ERR_BUF Could not make room for Ethernet header.
  - ERR_MEM Hardware address unknown, and no more ARP entries available
  to query for address or queue the packet.
  - ERR_MEM Could not queue packet due to memory shortage.
  - ERR_RTE No route to destination (no gateway to external networks).
  - ERR_ARG Non-unicast address given, those will not appear in ARP cache.

  **Call shape [`etharp_query`](../../docs/core_catalog/bindings/net.lm2#L21387):**

  ```lm2
  net\lwip\etharp_query(input_netif input_ipaddr input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-934)

  Source: [etharp.c:900](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L900) · [etharp.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cc883c437a424632).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L24081)

  Remove a static entry from the ARP table previously added with a call to etharp_add_static_entry.

  **Result:** ERR_OK: entry removed
  ERR_MEM: entry wasn't found
  ERR_ARG: entry wasn't a static entry but a dynamic one

  **Call shape [`etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L24081):**

  ```lm2
  net\lwip\etharp_remove_static_entry(input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-530)

  Source: [etharp.c:521](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L521) · [etharp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e50fe97fdd682966).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_request`](../../docs/core_catalog/bindings/net.lm2#L21256)

  Send an ARP request packet asking for ipaddr.

  **Result:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Call shape [`etharp_request`](../../docs/core_catalog/bindings/net.lm2#L21256):**

  ```lm2
  net\lwip\etharp_request(input_netif input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-1207)

  Source: [etharp.c:1197](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1197) · [etharp.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_70f8b298ed8e449f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L23814)

  Clears expired entries in the ARP table.

  **Call shape [`etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L23814):**

  ```lm2
  net\lwip\etharp_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [etharp.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-198)

  Source: [etharp.c:191](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L191) · [etharp.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4f239176f94d27ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L21485)

  ARP (for atTable and ipNetToMediaTable)

  **Call shape [`mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L21485):**

  ```lm2
  net\lwip\mib2_add_arp_entry(input_ni input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L150) · [snmp.h:151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_aa863d246e086e7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L21491)

  **Call shape [`mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L21491):**

  ```lm2
  net\lwip\mib2_remove_arp_entry(input_ni input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:152](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c3224574f1cf001d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L21692)

  The state of a local IPv6 address entry is about to change. If needed, join or leave the solicited-node multicast group for the address.

  **Call shape [`nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L21692):**

  ```lm2
  net\lwip\nd6_adjust_mld_membership(input_netif input_addr_idx input_new_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nd6.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2455)

  Source: [nd6.c:2446](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2446) · [nd6.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0077a721975b5bef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L24582)

  Remove all prefix, neighbor_cache and router entries of the specified netif.

  **Call shape [`nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L24582):**

  ```lm2
  net\lwip\nd6_cleanup_netif(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nd6.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2418)

  Source: [nd6.c:2412](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2412) · [nd6.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_de31049dae22e6e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L23884)

  Clear the destination cache.

  **Call shape [`nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L23884):**

  ```lm2
  net\lwip\nd6_clear_destination_cache()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nd6.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-1654)

  Source: [nd6.c:1647](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L1647) · [nd6.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b4a0d16f3bf0ad06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L24118)

  Find a router-announced route to the given destination. This route may be based on an on-link prefix or a default router.

  **Result:** the netif to use for the destination, or NULL if none found

  **Call shape [`nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L24118):**

  ```lm2
  net\lwip\nd6_find_route(input_ip6addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nd6.c:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-1783)

  Source: [nd6.c:1772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L1772) · [nd6.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b1a9f029ea1ca89b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L20287)

  Get the Path MTU for a destination.

  **Result:** the Path MTU, if known, or the netif default MTU

  **Call shape [`nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L20287):**

  ```lm2
  net\lwip\nd6_get_destination_mtu(input_ip6addr input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nd6.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2340)

  Source: [nd6.c:2332](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2332) · [nd6.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dfdea0c0b621b850).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_input`](../../docs/core_catalog/bindings/net.lm2#L22215)

  Process an incoming neighbor discovery message

  **Call shape [`nd6_input`](../../docs/core_catalog/bindings/net.lm2#L22215):**

  ```lm2
  net\lwip\nd6_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nd6.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-342)

  Source: [nd6.c:335](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L335) · [nd6.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c243659f5a6a242d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L24129)

  Provide the Neighbor discovery process with a hint that a destination is reachable. Called by tcp_receive when ACKs are received or sent (as per RFC). This is useful to avoid sending NS messages every 30 seconds.

  **Call shape [`nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L24129):**

  ```lm2
  net\lwip\nd6_reachability_hint(input_ip6addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nd6.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2372)

  Source: [nd6.c:2362](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2362) · [nd6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c9410607e4a10e11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L24588)

  Netif was added, set up, or reconnected (link up)

  **Call shape [`nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L24588):**

  ```lm2
  net\lwip\nd6_restart_netif(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nd6.c:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2482)

  Source: [nd6.c:2480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2480) · [nd6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_42ce915fb24ba7f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23890)

  Periodic timer for Neighbor discovery functions:

  **Call shape [`nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23890):**

  ```lm2
  net\lwip\nd6_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nd6.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-988)

  Source: [nd6.c:977](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L977) · [nd6.h:69](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db79dd845028272f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L20257)

  **Call shape [`netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L20257):**

  ```lm2
  net\lwip\netifapi_arp_add(input_ipaddr input_ethaddr input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netifapi.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L65) · [netifapi.h:66](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_df342eb4b91db5a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L20212)

  **Call shape [`netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L20212):**

  ```lm2
  net\lwip\netifapi_arp_remove(input_ipaddr input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netifapi.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L67) · [netifapi.h:68](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L68)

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

- [`net\ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L21621)

  Resolve and fill-in Ethernet address header for outgoing IPv6 packet.

  **Result:** - ERR_OK or the return value of `nd6_get_next_hop_addr_or_queue`.

  **Call shape [`ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L21621):**

  ```lm2
  net\lwip\ethip6_output(input_netif input_q input_ip6addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ethip6.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fethip6.c&lang=en#line-79)

  Source: [ethip6.c:59](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ethip6.c#L59) · [ethip6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ethip6.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_29bf98ae91968c32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_route`](../../docs/core_catalog/bindings/net.lm2#L24051)

  Finds the appropriate network interface for a given IP address. It searches the list of network interfaces linearly. A match is found if the masked IP address of the network interface equals the masked IP address given to the function.

  **Result:** the netif on which to send to reach dest

  **Call shape [`ip4_route`](../../docs/core_catalog/bindings/net.lm2#L24051):**

  ```lm2
  net\lwip\ip4_route(input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-152)

  Source: [ip4.c:142](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L142) · [ip4.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_16d7d9553fafaa51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L24094)

  Source based IPv4 routing must be fully implemented in LWIP_HOOK_IP4_ROUTE_SRC(). This function only provides the parameters.

  **Call shape [`ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L24094):**

  ```lm2
  net\lwip\ip4_route_src(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-129)

  Source: [ip4.c:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L124) · [ip4.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1a66d6533ad6d85b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L24424)

  **Call shape [`ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L24424):**

  ```lm2
  net\lwip\ip4_set_default_multicast_netif(input_default_multicast_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-117)

  Source: [ip4.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_69cefb56b8280869).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_route`](../../docs/core_catalog/bindings/net.lm2#L24145)

  Finds the appropriate network interface for a given IPv6 address. It tries to select a netif following a sequence of heuristics: 1) if there is only 1 netif, return it 2) if the destination is a zoned address, match its zone to a netif 3) if the either the source or destination address is a scoped address, match the source address's zone (if set) or address (if not) to a netif 4) tries to match the destination subnet to a configured address 5) tries to find a router-announced route 6) tries to match the (unscoped) source address to the netif 7) returns the default netif, if configured

  **Result:** the netif on which to send to reach dest

  **Call shape [`ip6_route`](../../docs/core_catalog/bindings/net.lm2#L24145):**

  ```lm2
  net\lwip\ip6_route(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-86)

  Source: [ip6.c:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L67) · [ip6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ad155e1d9b9d3264).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L24635)

  IP

  **Call shape [`mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L24635):**

  ```lm2
  net\lwip\mib2_add_ip4(input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:158](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L158) · [snmp.h:160](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5203b0521c95e3d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L23538)

  **Call shape [`mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L23538):**

  ```lm2
  net\lwip\mib2_add_route_ip4(input_dflt input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:162](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e6d254a3a5081903).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L24641)

  network interface

  **Call shape [`mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L24641):**

  ```lm2
  net\lwip\mib2_netif_added(input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L145) · [snmp.h:146](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_90ed24bc31f6ab2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L24646)

  **Call shape [`mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L24646):**

  ```lm2
  net\lwip\mib2_netif_removed(input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fc288ed8a8dcc284).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L24651)

  **Call shape [`mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L24651):**

  ```lm2
  net\lwip\mib2_remove_ip4(input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:161](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5933a92fa3dff48f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L23544)

  **Call shape [`mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L23544):**

  ```lm2
  net\lwip\mib2_remove_route_ip4(input_dflt input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d64d18566764310).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L24856)

  UDP

  **Call shape [`mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L24856):**

  ```lm2
  net\lwip\mib2_udp_bind(input_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:166](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L166) · [snmp.h:168](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f3cb358d030f7da6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L24861)

  **Call shape [`mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L24861):**

  ```lm2
  net\lwip\mib2_udp_unbind(input_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [snmp.h:169](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_28ae781bea111340).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netif_add`](../../docs/core_catalog/bindings/net.lm2#L21298)

  **Call shape [`netif_add`](../../docs/core_catalog/bindings/net.lm2#L21298):**

  ```lm2
  net\lwip\netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-287)

  Source: [netif.h:434](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_35529b994836cf07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_add](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L434)

- [`net\netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20499)

  **Call shape [`netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20499):**

  ```lm2
  net\lwip\netif_add_ext_callback(input_callback input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1797)

  Source: [netif.c:1790](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1790) · [netif.h:679](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L679)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a204c6682593bc24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_add_ext_callback](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L679)

- [`net\netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L23758)

  **Call shape [`netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L23758):**

  ```lm2
  net\lwip\netif_alloc_client_data_id()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [netif.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1343)

  Source: [netif.h:231](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_03593eb47009e65d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_alloc_client_data_id](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L231)

- [`net\netif_find`](../../docs/core_catalog/bindings/net.lm2#L18920)

  Returns a network interface given its name. The name is of the form "et0", where the first two letters are the "name" field in the netif structure, and the digit is in the num field in the same structure.

  **Call shape [`netif_find`](../../docs/core_catalog/bindings/net.lm2#L18920):**

  ```lm2
  net\lwip\netif_find(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1757)

  Source: [netif.c:1749](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1749) · [netif.h:444](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f4b723c11549279b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_find](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L448)

- [`net\netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L25611)

  **Call shape [`netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L25611):**

  ```lm2
  net\lwip\netif_get_by_index(input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1732)

  Source: [netif.c:1725](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1725) · [netif.h:575](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a0295b7154379415).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_get_by_index](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L575)

- [`net\netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L23702)

  **Call shape [`netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L23702):**

  ```lm2
  net\lwip\netif_get_loopif()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [netif.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-147)

  Source: [netif.h:690](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L690)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_feefafc097b56ff4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_get_loopif](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L690)

- [`net\netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L23480)

  **Call shape [`netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L23480):**

  ```lm2
  net\lwip\netif_index_to_name(input_idx input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1712)

  Source: [netif.c:1703](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1703) · [netif.h:574](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4c979b25e57cf4bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_index_to_name](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L574)

- [`net\netif_init`](../../docs/core_catalog/bindings/net.lm2#L23905)

  **Call shape [`netif_init`](../../docs/core_catalog/bindings/net.lm2#L23905):**

  ```lm2
  net\lwip\netif_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [netif.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-188)

  Source: [netif.h:429](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d18722e49727f89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_init](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L429)

- [`net\netif_input`](../../docs/core_catalog/bindings/net.lm2#L22177)

  **Call shape [`netif_input`](../../docs/core_catalog/bindings/net.lm2#L22177):**

  ```lm2
  net\lwip\netif_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-228)

  Source: [netif.h:529](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_abd89e473fe62380).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_input](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L529)

- [`net\netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L21107)

  Invoke extended netif status event

  **Call shape [`netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L21107):**

  ```lm2
  net\lwip\netif_invoke_ext_callback(input_netif input_reason input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1847)

  Source: [netif.c:1840](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1840) · [netif.h:681](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L681)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c8642f30d3661118).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_invoke_ext_callback](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L681)

- [`net\netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L21588)

  **Result:** ERR_OK if the packet has been sent
  ERR_MEM if the pbuf used to copy the packet couldn't be allocated

  **Call shape [`netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L21588):**

  ```lm2
  net\lwip\netif_loop_output(input_netif input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1123)

  Source: [netif.c:1107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1107) · [netif.h:522](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ffc15dab90e065ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_loop_output](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L522)

- [`net\netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L18929)

  **Call shape [`netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L18929):**

  ```lm2
  net\lwip\netif_name_to_index(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1693)

  Source: [netif.c:1685](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1685) · [netif.h:573](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1d0923af3de69e40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_name_to_index](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L573)

- [`net\netif_poll`](../../docs/core_catalog/bindings/net.lm2#L24596)

  Call netif_poll() in the main loop of your application. This is to prevent reentering non-reentrant functions like tcp_input(). Packets passed to netif_loop_output() are put on a list that is passed to netif->input() by netif_poll().

  **Call shape [`netif_poll`](../../docs/core_catalog/bindings/net.lm2#L24596):**

  ```lm2
  net\lwip\netif_poll(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1254)

  Source: [netif.c:1247](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1247) · [netif.h:523](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f575f96bfec1aa93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_poll](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L523)

- [`net\netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L23911)

  Calls netif_poll() for every netif on the netif_list.

  **Call shape [`netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L23911):**

  ```lm2
  net\lwip\netif_poll_all()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [netif.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1324)

  Source: [netif.c:1320](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1320) · [netif.h:525](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_522e0a31b7c9120b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_poll_all](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L525)

- [`net\netif_remove`](../../docs/core_catalog/bindings/net.lm2#L24601)

  **Call shape [`netif_remove`](../../docs/core_catalog/bindings/net.lm2#L24601):**

  ```lm2
  net\lwip\netif_remove(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-766)

  Source: [netif.c:759](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L759) · [netif.h:442](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_04871a337bcf44d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_remove](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L442)

- [`net\netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L24221)

  **Call shape [`netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L24221):**

  ```lm2
  net\lwip\netif_remove_ext_callback(input_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1814)

  Source: [netif.c:1808](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1808) · [netif.h:680](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e8d72d0d47d1d530).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_remove_ext_callback](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L680)

- [`net\netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L24606)

  **Call shape [`netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L24606):**

  ```lm2
  net\lwip\netif_set_default(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-851)

  Source: [netif.c:843](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L843) · [netif.h:450](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b269b28cb5e4ff12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_default](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L450)

- [`net\netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L24611)

  **Call shape [`netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L24611):**

  ```lm2
  net\lwip\netif_set_down(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-951)

  Source: [netif.h:475](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_16635fd59f351bde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_down](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L475)

- [`net\netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L21224)

  **Call shape [`netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L21224):**

  ```lm2
  net\lwip\netif_set_gw(input_netif input_gw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-644)

  Source: [netif.c:634](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L634) · [netif.h:455](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0cebaa745abd6dc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_gw](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L455)

- [`net\netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L21119)

  Ask if a link is up

  **Call shape [`netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L21119):**

  ```lm2
  net\lwip\netif_set_link_callback(input_netif input_link_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1096)

  Source: [netif.h:490](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L490) · [netif.h:494](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L494)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe218f40c8657c6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_link_callback](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L494)

- [`net\netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L24616)

  **Call shape [`netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L24616):**

  ```lm2
  net\lwip\netif_set_link_down(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1058)

  Source: [netif.h:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4a43a6c6f8c6acc2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_link_down](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L489)

- [`net\netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L24621)

  **Call shape [`netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L24621):**

  ```lm2
  net\lwip\netif_set_link_up(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1020)

  Source: [netif.h:488](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_00d2eb4c22c1f45a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_link_up](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L488)

- [`net\netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L21276)

  **Call shape [`netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L21276):**

  ```lm2
  net\lwip\netif_set_netmask(input_netif input_netmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-583)

  Source: [netif.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L572) · [netif.h:454](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_44ce142747b79a91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_netmask](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L454)

- [`net\netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L21129)

  **Call shape [`netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L21129):**

  ```lm2
  net\lwip\netif_set_remove_callback(input_netif input_remove_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1005)

  Source: [netif.h:485](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7673b90c0527cf01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_remove_callback](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L485)

- [`net\netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L21139)

  **Call shape [`netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L21139):**

  ```lm2
  net\lwip\netif_set_status_callback(input_netif input_status_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-989)

  Source: [netif.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L476) · [netif.h:482](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_83f5b2991594798d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_status_callback](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L482)

- [`net\netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L24626)

  **Call shape [`netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L24626):**

  ```lm2
  net\lwip\netif_set_up(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-873)

  Source: [netif.h:474](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_21727c4f53e30489).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_up](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L474)

- [`net\netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L21319)

  **Call shape [`netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L21319):**

  ```lm2
  net\lwip\netifapi_netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netifapi.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_edd96b6887cb2dd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L21153)

  **Call shape [`netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L21153):**

  ```lm2
  net\lwip\netifapi_netif_common(input_netif input_voidfunc input_errtfunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netifapi.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_613a2e0e994f9dfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L23491)

  **Call shape [`netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L23491):**

  ```lm2
  net\lwip\netifapi_netif_index_to_name(input_index input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netifapi.h:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L87) · [netifapi.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cd9b1fd312e9f766).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L19637)

  **Call shape [`netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L19637):**

  ```lm2
  net\lwip\netifapi_netif_name_to_index(input_name input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netifapi.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L85) · [netifapi.h:86](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d0a145bd2ffb61d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22649)

  **Call shape [`raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22649):**

  ```lm2
  net\lwip\raw_bind_netif(input_pcb input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [raw.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-253)

  Source: [raw.c:240](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L240) · [raw.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_829cc4a62fcccfc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22844)

  **Call shape [`tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22844):**

  ```lm2
  net\lwip\tcp_bind_netif(input_pcb input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tcp.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-764)

  Source: [tcp.c:753](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L753) · [tcp.h:460](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9542d41d1d963855).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L23016)

  **Call shape [`udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L23016):**

  ```lm2
  net\lwip\udp_bind_netif(input_pcb input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1049)

  Source: [udp.c:1036](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1036) · [udp.h:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_18413ef7ead8d318).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### Multicast groups

Joining or leaving a group changes the multicast messages received by an interface.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | A multicast membership interface is specified by its object or local IPv4/IPv6 address. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr identifies a multicast group. Input takes packet p and interface inp; dest is the IGMP packet destination. |
| `igmp`, `name` | Stats_display_igmp prints igmp counters under label name. |

- [`net\igmp_init`](../../docs/core_catalog/bindings/net.lm2#L23820)

  Prototypes

  **Call shape [`igmp_init`](../../docs/core_catalog/bindings/net.lm2#L23820):**

  ```lm2
  net\lwip\igmp_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [igmp.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-114)

  Source: [igmp.c:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L110) · [igmp.h:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_28edd3dfacc9e0c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_input`](../../docs/core_catalog/bindings/net.lm2#L22262)

  Called from ip_input() if a new IGMP packet is received.

  **Call shape [`igmp_input`](../../docs/core_catalog/bindings/net.lm2#L22262):**

  ```lm2
  net\lwip\igmp_input(input_p input_inp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-323)

  Source: [igmp.c:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L315) · [igmp.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b2ae3fa1da364186).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24063)

  **Result:** ERR_OK if group was joined on the netif(s), an err_t otherwise

  **Call shape [`igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24063):**

  ```lm2
  net\lwip\igmp_joingroup(input_ifaddr input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-449)

  Source: [igmp.c:440](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L440) · [igmp.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_68f997ba96dc24b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21207)

  **Result:** ERR_OK if group was joined on the netif, an err_t otherwise

  **Call shape [`igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21207):**

  ```lm2
  net\lwip\igmp_joingroup_netif(input_netif input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-485)

  Source: [igmp.c:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L476) · [igmp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_063946f401726412).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24070)

  **Result:** ERR_OK if group was left on the netif(s), an err_t otherwise

  **Call shape [`igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24070):**

  ```lm2
  net\lwip\igmp_leavegroup(input_ifaddr input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-546)

  Source: [igmp.c:537](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L537) · [igmp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c5b0b76a00cc19a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21214)

  **Result:** ERR_OK if group was left on the netif, an err_t otherwise

  **Call shape [`igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21214):**

  ```lm2
  net\lwip\igmp_leavegroup_netif(input_netif input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-581)

  Source: [igmp.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L572) · [igmp.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8ad03bc7770b955a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L21183)

  Search for a group in the netif's igmp group list

  **Result:** a struct igmp_group* if the group has been found,
  NULL if the group wasn't found.

  **Call shape [`igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L21183):**

  ```lm2
  net\lwip\igmp_lookfor_group(input_ifp input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-218)

  Source: [igmp.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L209) · [igmp.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_54f1c6edf2a1cf79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L24570)

  Report IGMP memberships for this interface

  **Call shape [`igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L24570):**

  ```lm2
  net\lwip\igmp_report_groups(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-192)

  Source: [igmp.c:186](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L186) · [igmp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_089bfc5f1e0f49b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_start`](../../docs/core_catalog/bindings/net.lm2#L24470)

  Start IGMP processing on interface

  **Call shape [`igmp_start`](../../docs/core_catalog/bindings/net.lm2#L24470):**

  ```lm2
  net\lwip\igmp_start(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-128)

  Source: [igmp.c:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L122) · [igmp.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bc87f0e253f3b8aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L24476)

  Stop IGMP processing on interface

  **Call shape [`igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L24476):**

  ```lm2
  net\lwip\igmp_stop(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [igmp.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-160)

  Source: [igmp.c:154](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L154) · [igmp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f602e99b05a8741b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L23827)

  The igmp timer function (both for NO_SYS=1 and =0) Should be called every IGMP_TMR_INTERVAL milliseconds (100 ms is default).

  **Call shape [`igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L23827):**

  ```lm2
  net\lwip\igmp_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [igmp.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=en#line-641)

  Source: [igmp.c:636](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L636) · [igmp.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d92ef356058a4a25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_input`](../../docs/core_catalog/bindings/net.lm2#L22208)

  Process an input MLD message. Called by icmp6_input.

  **Call shape [`mld6_input`](../../docs/core_catalog/bindings/net.lm2#L22208):**

  ```lm2
  net\lwip\mld6_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mld6.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-227)

  Source: [mld6.c:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L220) · [mld6.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_33f510e43b8bd59b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24158)

  **Result:** ERR_OK if group was joined on the netif(s), an err_t otherwise

  **Call shape [`mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24158):**

  ```lm2
  net\lwip\mld6_joingroup(input_srcaddr input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mld6.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-315)

  Source: [mld6.c:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L299) · [mld6.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_25a4cb7da8e8634f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21425)

  **Result:** ERR_OK if group was joined on the netif, an err_t otherwise

  **Call shape [`mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21425):**

  ```lm2
  net\lwip\mld6_joingroup_netif(input_netif input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mld6.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-347)

  Source: [mld6.c:337](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L337) · [mld6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3f07cbc5eea1ae07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24166)

  **Result:** ERR_OK if group was left on the netif(s), an err_t otherwise

  **Call shape [`mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24166):**

  ```lm2
  net\lwip\mld6_leavegroup(input_srcaddr input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mld6.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-404)

  Source: [mld6.c:391](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L391) · [mld6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2e7a79f70ca23a16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21432)

  **Result:** ERR_OK if group was left on the netif, an err_t otherwise

  **Call shape [`mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L21432):**

  ```lm2
  net\lwip\mld6_leavegroup_netif(input_netif input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mld6.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-437)

  Source: [mld6.c:427](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L427) · [mld6.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d8fc0866c21dde92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L21401)

  Search for a group that is joined on a netif

  **Result:** a struct mld_group* if the group has been found,
  NULL if the group wasn't found.

  **Call shape [`mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L21401):**

  ```lm2
  net\lwip\mld6_lookfor_group(input_ifp input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mld6.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-144)

  Source: [mld6.c:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L135) · [mld6.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cae7d0d9a52cc2b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L24576)

  Report MLD memberships for this interface

  **Call shape [`mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L24576):**

  ```lm2
  net\lwip\mld6_report_groups(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mld6.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-125)

  Source: [mld6.c:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L119) · [mld6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ba9da664485343fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L24482)

  Stop MLD processing on interface

  **Call shape [`mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L24482):**

  ```lm2
  net\lwip\mld6_stop(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mld6.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-96)

  Source: [mld6.c:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L90) · [mld6.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f7fe6660942bc19f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23878)

  Periodic timer for mld processing. Must be called every MLD6_TMR_INTERVAL milliseconds (100).

  **Call shape [`mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23878):**

  ```lm2
  net\lwip\mld6_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mld6.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=en#line-496)

  Source: [mld6.c:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L489) · [mld6.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_960fc2472e5436cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L22704)

  **Call shape [`stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L22704):**

  ```lm2
  net\lwip\stats_display_igmp(input_igmp input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [stats.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=en#line-83)

  Source: [stats.h:477](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_60e5e7a3b4cfb1e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
