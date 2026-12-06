# Сетевые интерфейсы и маршруты

Сетевые интерфейсы и маршруты — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Интерфейс представляет сетевое подключение устройства. Сначала задают его адрес и состояние, затем включают маршрутизацию и нужные протоколы настройки. ARP и Neighbor Discovery связывают сетевые адреса с соседними узлами.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L15240) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-interfaces"></a>
## Сетевые интерфейсы и маршруты

### Автоматическая настройка адреса

Настройка и обнаружение конфликтов согласуют адрес интерфейса с текущей сетью.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif — интерфейс, для которого запускают адресный протокол. Acd/autoip/dhcp/dhcp6 — прикрепляемое состояние соответствующего протокола. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr — проверяемый IPv4-адрес. Acd_conflict_callback получает уведомления об обнаруженном конфликте адреса. |
| `num_ntp_servers`, `ntp_server_addrs` | Массив адресов NTP-серверов, полученных через DHCP, и число адресов. |

- [`net\acd_add`](../../docs/core_catalog/bindings/net.lm2#L17722)

  **Форма вызова:**

  ```lm2
  net\lwip\acd_add(netif := input_netif; acd := input_acd; acd_conflict_callback := input_acd_conflict_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [acd.c:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L107) · [acd.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_907798970a2bc82c).

- [`net\acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L15797)

  **Форма вызова:**

  ```lm2
  net\lwip\acd_network_changed_link_down(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [acd.c:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L220) · [acd.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_395fb0360b2dee01).

- [`net\acd_remove`](../../docs/core_catalog/bindings/net.lm2#L17883)

  **Форма вызова:**

  ```lm2
  net\lwip\acd_remove(netif := input_netif; acd := input_acd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [acd.c:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L144) · [acd.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2299749bf298ca43).

- [`net\acd_start`](../../docs/core_catalog/bindings/net.lm2#L17708)

  **Форма вызова:**

  ```lm2
  net\lwip\acd_start(netif := input_netif; acd := input_acd; ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [acd.c:173](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L173) · [acd.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d3f90e1c08523466).

- [`net\acd_stop`](../../docs/core_catalog/bindings/net.lm2#L15527)

  **Форма вызова:**

  ```lm2
  net\lwip\acd_stop(acd := input_acd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [acd.c:203](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L203) · [acd.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2eb24ef827204025).

- [`net\acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L20716)

  Has to be called in loop every ACD_TMR_INTERVAL milliseconds

  **Форма вызова:**

  ```lm2
  net\lwip\acd_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [acd.c:236](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L236) · [acd.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e1a2e1ecd5a902fc).

- [`net\autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L17943)

  for lwIP internal use by ip4.c

  **Форма вызова:**

  ```lm2
  net\lwip\autoip_accept_packet(netif := input_netif; addr := input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [autoip.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L79) · [autoip.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f1e41b6874cf469f).

- [`net\autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L15803)

  Handle a possible change in the network configuration: link down

  **Форма вызова:**

  ```lm2
  net\lwip\autoip_network_changed_link_down(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [autoip.c:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L315) · [autoip.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f66c684f6afeff86).

- [`net\autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L15809)

  Handle a possible change in the network configuration: link up

  **Форма вызова:**

  ```lm2
  net\lwip\autoip_network_changed_link_up(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [autoip.c:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L295) · [autoip.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ab92322c56f6b8b1).

- [`net\autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L15814)

  **Форма вызова:**

  ```lm2
  net\lwip\autoip_remove_struct(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [autoip.c:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L112) · [autoip.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9f86d64a069be10a).

- [`net\autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L17894)

  **Форма вызова:**

  ```lm2
  net\lwip\autoip_set_struct(netif := input_netif; autoip := input_autoip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [autoip.c:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L89) · [autoip.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2a52ae5f6d71607f).

- [`net\autoip_start`](../../docs/core_catalog/bindings/net.lm2#L15729)

  **Форма вызова:**

  ```lm2
  net\lwip\autoip_start(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [autoip.c:237](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L237) · [autoip.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_118617fdabd5d75e).

- [`net\autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L15734)

  **Форма вызова:**

  ```lm2
  net\lwip\autoip_stop(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [autoip.c:334](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L334) · [autoip.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4ef8ea9ffeb8a5cb).

- [`net\dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L15820)

  Remove a struct dhcp6 previously set to the netif using dhcp6_set_struct()

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp6_cleanup(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp6.c:197](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L197) · [dhcp6.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e2da781a28557e8b).

- [`net\dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L15825)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp6_disable(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp6.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f613129591c2b502).

- [`net\dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L15739)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp6_enable_stateful(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp6.c:287](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L287) · [dhcp6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0a74f7ca5b43eb03).

- [`net\dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L15744)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp6_enable_stateless(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a796aa71c1db6222).

- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L19997)

  This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. See LWIP_DHCP6_MAX_NTP_SERVERS

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp6_set_ntp_servers(num_ntp_servers := input_num_ntp_servers; ntp_server_addrs := input_ntp_server_addrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp6.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L90) · [dhcp6.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c68fb5f378c3c7a5).

- [`net\dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L18035)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp6_set_struct(netif := input_netif; dhcp6 := input_dhcp6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp6.c:176](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L176) · [dhcp6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6a6878cced9053f1).

- [`net\dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L20727)

  DHCPv6 timeout handling (this function must be called every 500ms, see `DHCP6_TIMER_MSECS`).

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp6_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dhcp6.c:791](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L791) · [dhcp6.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e3c73f8aa70b0479).

- [`net\dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L15831)

  Remove a struct dhcp previously set to the netif using dhcp_set_struct()

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_cleanup(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.c:772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L772) · [dhcp.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed5e0240268671df).

- [`net\dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L20733)

  to be called every minute

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_coarse_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dhcp.c:505](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L505) · [dhcp.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a53b589669814bf8).

- [`net\dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L20739)

  to be called every half second

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_fine_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dhcp.c:540](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L540) · [dhcp.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_eacd092dbb91bfee).

- [`net\dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L15836)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_inform(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.c:884](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L884) · [dhcp.h:131](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe9b04d40546e076).

- [`net\dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L15842)

  Handle a possible change in the network configuration.

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_network_changed_link_up(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.c:933](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L933) · [dhcp.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f2e1406464ca804f).

- [`net\dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L15749)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_release(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.h:128](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3e14345f8bf765d1).

- [`net\dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L15847)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_release_and_stop(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.c:1319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1319) · [dhcp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cd411715f7345edd).

- [`net\dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L15754)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_renew(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.c:1151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1151) · [dhcp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2fb3ee10a85a5f64).

- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L19984)

  This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. See LWIP_DHCP_MAX_NTP_SERVERS

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_set_ntp_servers(num_ntp_servers := input_num_ntp_servers; ntp_server_addrs := input_ntp_server_addrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L141) · [dhcp.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_07d1c8f1ff2654e2).

- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L17858)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_set_struct(netif := input_netif; dhcp := input_dhcp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.c:748](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L748) · [dhcp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_60c2f2e62bf4f5a9).

- [`net\dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L15760)

  **Результат:** lwIP error code
  - ERR_OK - No error
  - ERR_MEM - Out of memory

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_start(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.c:793](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L793) · [dhcp.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6894b861e4d9b024).

- [`net\dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L15852)

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp_stop(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bcf8de7c1f1bd33e).

### ARP и обнаружение соседей

Протоколы поддерживают сведения о соседних узлах и адресах канального уровня.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | Интерфейс и адрес соседа выбирают запись ARP/ND. Ethaddr задаёт Ethernet-адрес при добавлении статической записи. |
| `i`, `eth_ret` | Get_entry получает индекс i и возвращает указатели на адрес IP, интерфейс и Ethernet-адрес через ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr — полученный ARP-заголовок; p — входной пакет. Q — исходящий пакет, передаваемый после определения адреса соседа. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | Флаги IPv6 RA выбирают настройку DHCPv6. Addr_idx/new_state сообщают изменение адресного слота для MLD. Type задаёт вид записи ARP в netifapi. |

- [`net\acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L18047)

  Handles every incoming ARP Packet, called by etharp_input().

  **Форма вызова:**

  ```lm2
  net\lwip\acd_arp_reply(netif := input_netif; hdr := input_hdr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [acd.c:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L369) · [acd.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_42f66d3a4f6f2ddd).

- [`net\dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L18224)

  This function is called from nd6 module when an RA message is received It triggers DHCPv6 requests (if enabled).

  **Форма вызова:**

  ```lm2
  net\lwip\dhcp6_nd6_ra_trigger(netif := input_netif; managed_addr_config := input_managed_addr_config; other_config := input_other_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dhcp6.c:582](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L582) · [dhcp6.h:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_46104737c1e4af67).

- [`net\etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L17986)

  Send an ARP request packet announcing an ipaddr. Used to send announce messages for address conflict detection.

  **Результат:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_acd_announce(netif := input_netif; ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:1232](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1232) · [etharp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_312aaa78ceaf49e7).

- [`net\etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L17995)

  Send an ARP request packet probing for an ipaddr. Used to send probe messages for address conflict detection.

  **Результат:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_acd_probe(netif := input_netif; ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:1214](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1214) · [etharp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c351bfc9cf71538d).

- [`net\etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L16723)

  Add a new static entry to the ARP table. If an entry exists for the specified IP address, this entry is overwritten. If packets are queued for the specified IP address, they are sent out.

  **Результат:** See return values of etharp_add_static_entry

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_add_static_entry(ipaddr := input_ipaddr; ethaddr := input_ethaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:495](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L495) · [etharp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8f2d4eb2ab8a59ca).

- [`net\etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L15860)

  For Ethernet network interfaces, we might want to send "gratuitous ARP"; this is an ARP packet sent by a node in order to spontaneously cause other nodes to update an entry in their ARP cache. From RFC 3220 "IP Mobility Support for IPv4" section 4.6.

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_cleanup_netif(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:554](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L554) · [etharp.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0ef08da96bd50972).

- [`net\etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L20600)

  Possibility to iterate over stable ARP table entries

  **Результат:** 1 on valid index, 0 otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_get_entry(i := input_i; ipaddr := input_ipaddr; netif := input_netif; eth_ret := input_eth_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:603](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L603) · [etharp.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_40aea94f9effbf16).

- [`net\etharp_input`](../../docs/core_catalog/bindings/net.lm2#L18808)

  Responds to ARP requests to us. Upon ARP replies to us, add entry to cache send out queued IP packets. Updates cache with snooped address pairs.

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_input(p := input_p; netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:629](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L629) · [etharp.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4e88d873d0be72e8).

- [`net\etharp_output`](../../docs/core_catalog/bindings/net.lm2#L17681)

  Resolve and fill-in Ethernet address header for outgoing IP packet.

  **Результат:** - ERR_RTE No route to destination (no gateway to external networks),
  or the return type of either etharp_query() or ethernet_output().

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_output(netif := input_netif; q := input_q; ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:773](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L773) · [etharp.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9899343a133ddb9c).

- [`net\etharp_query`](../../docs/core_catalog/bindings/net.lm2#L17742)

  Send an ARP request for the given IP address and/or queue a packet.

  **Результат:** - ERR_BUF Could not make room for Ethernet header.
  - ERR_MEM Hardware address unknown, and no more ARP entries available
  to query for address or queue the packet.
  - ERR_MEM Could not queue packet due to memory shortage.
  - ERR_RTE No route to destination (no gateway to external networks).
  - ERR_ARG Non-unicast address given, those will not appear in ARP cache.

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_query(netif := input_netif; ipaddr := input_ipaddr; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:900](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L900) · [etharp.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cc883c437a424632).

- [`net\etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L15386)

  Remove a static entry from the ARP table previously added with a call to etharp_add_static_entry.

  **Результат:** ERR_OK: entry removed
  ERR_MEM: entry wasn't found
  ERR_ARG: entry wasn't a static entry but a dynamic one

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_remove_static_entry(ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:521](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L521) · [etharp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e50fe97fdd682966).

- [`net\etharp_request`](../../docs/core_catalog/bindings/net.lm2#L18004)

  Send an ARP request packet asking for ipaddr.

  **Результат:** ERR_OK if the request has been sent
  ERR_MEM if the ARP packet couldn't be allocated
  any other err_t on failure

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_request(netif := input_netif; ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [etharp.c:1197](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1197) · [etharp.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_70f8b298ed8e449f).

- [`net\etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L20758)

  Clears expired entries in the ARP table.

  **Форма вызова:**

  ```lm2
  net\lwip\etharp_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [etharp.c:191](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L191) · [etharp.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4f239176f94d27ee).

- [`net\mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L18252)

  ARP (for atTable and ipNetToMediaTable)

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_add_arp_entry(ni := input_ni; ip := input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L150) · [snmp.h:151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_aa863d246e086e7f).

- [`net\mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L18258)

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_remove_arp_entry(ni := input_ni; ip := input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:152](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c3224574f1cf001d).

- [`net\nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L18186)

  The state of a local IPv6 address entry is about to change. If needed, join or leave the solicited-node multicast group for the address.

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_adjust_mld_membership(netif := input_netif; addr_idx := input_addr_idx; new_state := input_new_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nd6.c:2446](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2446) · [nd6.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0077a721975b5bef).

- [`net\nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L15878)

  Remove all prefix, neighbor_cache and router entries of the specified netif.

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_cleanup_netif(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nd6.c:2412](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2412) · [nd6.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_de31049dae22e6e2).

- [`net\nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L20828)

  Clear the destination cache.

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_clear_destination_cache()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [nd6.c:1647](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L1647) · [nd6.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b4a0d16f3bf0ad06).

- [`net\nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L15423)

  Find a router-announced route to the given destination. This route may be based on an on-link prefix or a default router.

  **Результат:** the netif to use for the destination, or NULL if none found

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_find_route(ip6addr := input_ip6addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nd6.c:1772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L1772) · [nd6.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b1a9f029ea1ca89b).

- [`net\nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L16779)

  Get the Path MTU for a destination.

  **Результат:** the Path MTU, if known, or the netif default MTU

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_get_destination_mtu(ip6addr := input_ip6addr; netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nd6.c:2332](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2332) · [nd6.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dfdea0c0b621b850).

- [`net\nd6_input`](../../docs/core_catalog/bindings/net.lm2#L18789)

  Process an incoming neighbor discovery message

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_input(p := input_p; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nd6.c:335](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L335) · [nd6.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c243659f5a6a242d).

- [`net\nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L15434)

  Provide the Neighbor discovery process with a hint that a destination is reachable. Called by tcp_receive when ACKs are received or sent (as per RFC). This is useful to avoid sending NS messages every 30 seconds.

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_reachability_hint(ip6addr := input_ip6addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nd6.c:2362](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2362) · [nd6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c9410607e4a10e11).

- [`net\nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L15884)

  Netif was added, set up, or reconnected (link up)

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_restart_netif(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nd6.c:2480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2480) · [nd6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_42ce915fb24ba7f1).

- [`net\nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L20834)

  Periodic timer for Neighbor discovery functions:

  **Форма вызова:**

  ```lm2
  net\lwip\nd6_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [nd6.c:977](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L977) · [nd6.h:69](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db79dd845028272f).

- [`net\netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L16749)

  **Форма вызова:**

  ```lm2
  net\lwip\netifapi_arp_add(ipaddr := input_ipaddr; ethaddr := input_ethaddr; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netifapi.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L65) · [netifapi.h:66](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_df342eb4b91db5a3).

- [`net\netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L16735)

  **Форма вызова:**

  ```lm2
  net\lwip\netifapi_arp_remove(ipaddr := input_ipaddr; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netifapi.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L67) · [netifapi.h:68](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c1812061a00274e2).

### Состояние интерфейса и маршруты

Интерфейс хранит адреса и состояние подключения; маршруты выбирают выход для пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp выбирает интерфейс; default_multicast_netif задаёт интерфейс multicast по умолчанию. Pcb — привязываемый TCP/UDP/raw endpoint либо UDP endpoint для учёта MIB. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw задают IPv4-конфигурацию; src/dest/ip6addr — адреса для выбора маршрута. Dflt отмечает маршрут по умолчанию в MIB. |
| `p`, `q`, `state`, `init`, `input` | P/q — пакеты для входной обработки или отправки. State — данные драйвера; init и input — callbacks инициализации интерфейса и обработки пакета. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks обрабатывают изменения интерфейса; reason/args описывают конкретное событие. Netifapi_common вызывает voidfunc или errtfunc в сетевом контексте. |
| `idx`, `index`, `name` | Idx/index выбирает интерфейс. Index_to_name записывает имя в name; name_to_index читает name и возвращает индекс результатом либо через index у netifapi. |

- [`net\ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L17758)

  Resolve and fill-in Ethernet address header for outgoing IPv6 packet.

  **Результат:** - ERR_OK or the return value of `nd6_get_next_hop_addr_or_queue`.

  **Форма вызова:**

  ```lm2
  net\lwip\ethip6_output(netif := input_netif; q := input_q; ip6addr := input_ip6addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ethip6.c:59](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ethip6.c#L59) · [ethip6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ethip6.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_29bf98ae91968c32).

- [`net\ip4_route`](../../docs/core_catalog/bindings/net.lm2#L15356)

  Finds the appropriate network interface for a given IP address. It searches the list of network interfaces linearly. A match is found if the masked IP address of the network interface equals the masked IP address given to the function.

  **Результат:** the netif on which to send to reach dest

  **Форма вызова:**

  ```lm2
  net\lwip\ip4_route(dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ip4.c:142](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L142) · [ip4.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_16d7d9553fafaa51).

- [`net\ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L15399)

  Source based IPv4 routing must be fully implemented in LWIP_HOOK_IP4_ROUTE_SRC(). This function only provides the parameters.

  **Форма вызова:**

  ```lm2
  net\lwip\ip4_route_src(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ip4.c:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L124) · [ip4.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1a66d6533ad6d85b).

- [`net\ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L15720)

  **Форма вызова:**

  ```lm2
  net\lwip\ip4_set_default_multicast_netif(default_multicast_netif := input_default_multicast_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ip4.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_69cefb56b8280869).

- [`net\ip6_route`](../../docs/core_catalog/bindings/net.lm2#L15450)

  Finds the appropriate network interface for a given IPv6 address. It tries to select a netif following a sequence of heuristics: 1) if there is only 1 netif, return it 2) if the destination is a zoned address, match its zone to a netif 3) if the either the source or destination address is a scoped address, match the source address's zone (if set) or address (if not) to a netif 4) tries to match the destination subnet to a configured address 5) tries to find a router-announced route 6) tries to match the (unscoped) source address to the netif 7) returns the default netif, if configured

  **Результат:** the netif on which to send to reach dest

  **Форма вызова:**

  ```lm2
  net\lwip\ip6_route(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ip6.c:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L67) · [ip6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ad155e1d9b9d3264).

- [`net\mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L15931)

  IP

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_add_ip4(ni := input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:158](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L158) · [snmp.h:160](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5203b0521c95e3d5).

- [`net\mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L20018)

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_add_route_ip4(dflt := input_dflt; ni := input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:162](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e6d254a3a5081903).

- [`net\mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L15937)

  network interface

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_netif_added(ni := input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L145) · [snmp.h:146](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_90ed24bc31f6ab2f).

- [`net\mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L15942)

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_netif_removed(ni := input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fc288ed8a8dcc284).

- [`net\mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L15947)

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_remove_ip4(ni := input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:161](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5933a92fa3dff48f).

- [`net\mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L20024)

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_remove_route_ip4(dflt := input_dflt; ni := input_ni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d64d18566764310).

- [`net\mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L16152)

  UDP

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_udp_bind(pcb := input_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:166](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L166) · [snmp.h:168](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f3cb358d030f7da6).

- [`net\mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L16157)

  **Форма вызова:**

  ```lm2
  net\lwip\mib2_udp_unbind(pcb := input_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [snmp.h:169](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_28ae781bea111340).

- [`net\netif_add`](../../docs/core_catalog/bindings/net.lm2#L17664)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_add(netif := input_netif; ipaddr := input_ipaddr; netmask := input_netmask; gw := input_gw; state := input_state; init := input_init; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:434](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_35529b994836cf07).

- [`net\netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20472)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_add_ext_callback(callback := input_callback; fn := input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1790](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1790) · [netif.h:679](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a204c6682593bc24).

- [`net\netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L20694)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_alloc_client_data_id()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [netif.h:231](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_03593eb47009e65d).

- [`net\netif_find`](../../docs/core_catalog/bindings/net.lm2#L15310)

  Returns a network interface given its name. The name is of the form "et0", where the first two letters are the "name" field in the netif structure, and the digit is in the num field in the same structure.

  **Форма вызова:**

  ```lm2
  net\lwip\netif_find(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1749](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1749) · [netif.h:444](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f4b723c11549279b).

- [`net\netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L16306)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_get_by_index(idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1725](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1725) · [netif.h:575](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a0295b7154379415).

- [`net\netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L20630)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_get_loopif()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [netif.h:690](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_feefafc097b56ff4).

- [`net\netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L20048)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_index_to_name(idx := input_idx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1703](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1703) · [netif.h:574](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4c979b25e57cf4bb).

- [`net\netif_init`](../../docs/core_catalog/bindings/net.lm2#L20849)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [netif.h:429](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d18722e49727f89).

- [`net\netif_input`](../../docs/core_catalog/bindings/net.lm2#L18751)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_input(p := input_p; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:529](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_abd89e473fe62380).

- [`net\netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L18092)

  Invoke extended netif status event

  **Форма вызова:**

  ```lm2
  net\lwip\netif_invoke_ext_callback(netif := input_netif; reason := input_reason; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1840](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1840) · [netif.h:681](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L681)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c8642f30d3661118).

- [`net\netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L18060)

  **Результат:** ERR_OK if the packet has been sent
  ERR_MEM if the pbuf used to copy the packet couldn't be allocated

  **Форма вызова:**

  ```lm2
  net\lwip\netif_loop_output(netif := input_netif; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1107) · [netif.h:522](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ffc15dab90e065ea).

- [`net\netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L15319)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_name_to_index(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1685](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1685) · [netif.h:573](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1d0923af3de69e40).

- [`net\netif_poll`](../../docs/core_catalog/bindings/net.lm2#L15892)

  Call netif_poll() in the main loop of your application. This is to prevent reentering non-reentrant functions like tcp_input(). Packets passed to netif_loop_output() are put on a list that is passed to netif->input() by netif_poll().

  **Форма вызова:**

  ```lm2
  net\lwip\netif_poll(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1247](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1247) · [netif.h:523](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f575f96bfec1aa93).

- [`net\netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L20855)

  Calls netif_poll() for every netif on the netif_list.

  **Форма вызова:**

  ```lm2
  net\lwip\netif_poll_all()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [netif.c:1320](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1320) · [netif.h:525](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_522e0a31b7c9120b).

- [`net\netif_remove`](../../docs/core_catalog/bindings/net.lm2#L15897)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_remove(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:759](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L759) · [netif.h:442](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_04871a337bcf44d4).

- [`net\netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20949)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_remove_ext_callback(callback := input_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:1808](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1808) · [netif.h:680](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e8d72d0d47d1d530).

- [`net\netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L15902)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_default(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:843](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L843) · [netif.h:450](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b269b28cb5e4ff12).

- [`net\netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L15907)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_down(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:475](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_16635fd59f351bde).

- [`net\netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L17972)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_gw(netif := input_netif; gw := input_gw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:634](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L634) · [netif.h:455](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0cebaa745abd6dc5).

- [`net\netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L18104)

  Ask if a link is up

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_link_callback(netif := input_netif; link_callback := input_link_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:490](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L490) · [netif.h:494](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe218f40c8657c6c).

- [`net\netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L15912)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_link_down(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4a43a6c6f8c6acc2).

- [`net\netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L15917)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_link_up(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:488](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_00d2eb4c22c1f45a).

- [`net\netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L18024)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_netmask(netif := input_netif; netmask := input_netmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L572) · [netif.h:454](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_44ce142747b79a91).

- [`net\netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L18114)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_remove_callback(netif := input_netif; remove_callback := input_remove_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:485](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7673b90c0527cf01).

- [`net\netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L18124)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_status_callback(netif := input_netif; status_callback := input_status_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L476) · [netif.h:482](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_83f5b2991594798d).

- [`net\netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L15922)

  **Форма вызова:**

  ```lm2
  net\lwip\netif_set_up(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netif.h:474](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_21727c4f53e30489).

- [`net\netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L17643)

  **Форма вызова:**

  ```lm2
  net\lwip\netifapi_netif_add(netif := input_netif; ipaddr := input_ipaddr; netmask := input_netmask; gw := input_gw; state := input_state; init := input_init; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netifapi.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_edd96b6887cb2dd3).

- [`net\netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L18138)

  **Форма вызова:**

  ```lm2
  net\lwip\netifapi_netif_common(netif := input_netif; voidfunc := input_voidfunc; errtfunc := input_errtfunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netifapi.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_613a2e0e994f9dfb).

- [`net\netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L20059)

  **Форма вызова:**

  ```lm2
  net\lwip\netifapi_netif_index_to_name(index := input_index; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netifapi.h:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L87) · [netifapi.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cd9b1fd312e9f766).

- [`net\netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L16708)

  **Форма вызова:**

  ```lm2
  net\lwip\netifapi_netif_name_to_index(name := input_name; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netifapi.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L85) · [netifapi.h:86](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d0a145bd2ffb61d9).

- [`net\raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L19196)

  **Форма вызова:**

  ```lm2
  net\lwip\raw_bind_netif(pcb := input_pcb; netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [raw.c:240](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L240) · [raw.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_829cc4a62fcccfc0).

- [`net\tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L19276)

  **Форма вызова:**

  ```lm2
  net\lwip\tcp_bind_netif(pcb := input_pcb; netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tcp.c:753](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L753) · [tcp.h:460](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9542d41d1d963855).

- [`net\udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L19614)

  **Форма вызова:**

  ```lm2
  net\lwip\udp_bind_netif(pcb := input_pcb; netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [udp.c:1036](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1036) · [udp.h:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_18413ef7ead8d318).

### Группы multicast

Вступление в группу и выход из неё меняют набор групповых сообщений, принимаемых интерфейсом.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | Интерфейс участия в multicast задаётся объектом либо локальным IPv4/IPv6-адресом. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr — multicast-группа. Input получает пакет p с интерфейсом inp; dest — адрес назначения IGMP-пакета. |
| `igmp`, `name` | Stats_display_igmp печатает счётчики igmp с заданной подписью name. |

- [`net\igmp_init`](../../docs/core_catalog/bindings/net.lm2#L20764)

  Prototypes

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [igmp.c:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L110) · [igmp.h:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_28edd3dfacc9e0c6).

- [`net\igmp_input`](../../docs/core_catalog/bindings/net.lm2#L18272)

  Called from ip_input() if a new IGMP packet is received.

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_input(p := input_p; inp := input_inp; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L315) · [igmp.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b2ae3fa1da364186).

- [`net\igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L15368)

  **Результат:** ERR_OK if group was joined on the netif(s), an err_t otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_joingroup(ifaddr := input_ifaddr; groupaddr := input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:440](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L440) · [igmp.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_68f997ba96dc24b0).

- [`net\igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L17955)

  **Результат:** ERR_OK if group was joined on the netif, an err_t otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_joingroup_netif(netif := input_netif; groupaddr := input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L476) · [igmp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_063946f401726412).

- [`net\igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L15375)

  **Результат:** ERR_OK if group was left on the netif(s), an err_t otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_leavegroup(ifaddr := input_ifaddr; groupaddr := input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:537](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L537) · [igmp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c5b0b76a00cc19a).

- [`net\igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L17962)

  **Результат:** ERR_OK if group was left on the netif, an err_t otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_leavegroup_netif(netif := input_netif; groupaddr := input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L572) · [igmp.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8ad03bc7770b955a).

- [`net\igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L17931)

  Search for a group in the netif's igmp group list

  **Результат:** a struct igmp_group* if the group has been found,
  NULL if the group wasn't found.

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_lookfor_group(ifp := input_ifp; addr := input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L209) · [igmp.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_54f1c6edf2a1cf79).

- [`net\igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L15866)

  Report IGMP memberships for this interface

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_report_groups(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:186](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L186) · [igmp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_089bfc5f1e0f49b2).

- [`net\igmp_start`](../../docs/core_catalog/bindings/net.lm2#L15766)

  Start IGMP processing on interface

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_start(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L122) · [igmp.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bc87f0e253f3b8aa).

- [`net\igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L15772)

  Stop IGMP processing on interface

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_stop(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [igmp.c:154](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L154) · [igmp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f602e99b05a8741b).

- [`net\igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L20771)

  The igmp timer function (both for NO_SYS=1 and =0) Should be called every IGMP_TMR_INTERVAL milliseconds (100 ms is default).

  **Форма вызова:**

  ```lm2
  net\lwip\igmp_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [igmp.c:636](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L636) · [igmp.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d92ef356058a4a25).

- [`net\mld6_input`](../../docs/core_catalog/bindings/net.lm2#L18782)

  Process an input MLD message. Called by icmp6_input.

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_input(p := input_p; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mld6.c:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L220) · [mld6.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_33f510e43b8bd59b).

- [`net\mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L15463)

  **Результат:** ERR_OK if group was joined on the netif(s), an err_t otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_joingroup(srcaddr := input_srcaddr; groupaddr := input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mld6.c:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L299) · [mld6.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_25a4cb7da8e8634f).

- [`net\mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L17826)

  **Результат:** ERR_OK if group was joined on the netif, an err_t otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_joingroup_netif(netif := input_netif; groupaddr := input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mld6.c:337](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L337) · [mld6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3f07cbc5eea1ae07).

- [`net\mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L15471)

  **Результат:** ERR_OK if group was left on the netif(s), an err_t otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_leavegroup(srcaddr := input_srcaddr; groupaddr := input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mld6.c:391](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L391) · [mld6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2e7a79f70ca23a16).

- [`net\mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L17833)

  **Результат:** ERR_OK if group was left on the netif, an err_t otherwise

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_leavegroup_netif(netif := input_netif; groupaddr := input_groupaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mld6.c:427](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L427) · [mld6.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d8fc0866c21dde92).

- [`net\mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L17802)

  Search for a group that is joined on a netif

  **Результат:** a struct mld_group* if the group has been found,
  NULL if the group wasn't found.

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_lookfor_group(ifp := input_ifp; addr := input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mld6.c:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L135) · [mld6.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cae7d0d9a52cc2b7).

- [`net\mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L15872)

  Report MLD memberships for this interface

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_report_groups(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mld6.c:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L119) · [mld6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ba9da664485343fd).

- [`net\mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L15778)

  Stop MLD processing on interface

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_stop(netif := input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mld6.c:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L90) · [mld6.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f7fe6660942bc19f).

- [`net\mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L20822)

  Periodic timer for mld processing. Must be called every MLD6_TMR_INTERVAL milliseconds (100).

  **Форма вызова:**

  ```lm2
  net\lwip\mld6_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [mld6.c:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L489) · [mld6.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_960fc2472e5436cd).

- [`net\stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L19232)

  **Форма вызова:**

  ```lm2
  net\lwip\stats_display_igmp(igmp := input_igmp; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stats.h:477](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_60e5e7a3b4cfb1e8).

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
