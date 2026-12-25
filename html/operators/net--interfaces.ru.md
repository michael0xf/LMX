# Сетевые интерфейсы и маршруты

Сетевые интерфейсы и маршруты — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `net`.

Интерфейс представляет сетевое подключение устройства. Сначала задают его адрес и состояние, затем включают маршрутизацию и нужные протоколы настройки. ARP и Neighbor Discovery связывают сетевые адреса с соседними узлами.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18605) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-interfaces"></a>
## Сетевые интерфейсы и маршруты

### Автоматическая настройка адреса

Настройка и обнаружение конфликтов согласуют адрес интерфейса с текущей сетью.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif — интерфейс, для которого запускают адресный протокол. Acd/autoip/dhcp/dhcp6 — прикрепляемое состояние соответствующего протокола. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr — проверяемый IPv4-адрес. Acd_conflict_callback получает уведомления об обнаруженном конфликте адреса. |
| `num_ntp_servers`, `ntp_server_addrs` | Массив адресов NTP-серверов, полученных через DHCP, и число адресов. |

- [`net.acd_add`](../../docs/core_catalog/bindings/net.lm2#L20999)

  **Форма вызова [`acd_add`](../../docs/core_catalog/bindings/net.lm2#L20999):**

  ```lm2
  net.lwip\acd_add(input_netif input_acd input_acd_conflict_callback)
  ```

  **Реализация C:** [acd.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-118)

  Источник: [acd.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-107) · [acd.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-92) · [LMX adapter: net.lm2:20990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20990)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_907798970a2bc82c).

  <a id="reading-method-capi_907798970a2bc82c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L23815)

  **Форма вызова [`acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L23815):**

  ```lm2
  net.lwip\acd_network_changed_link_down(input_netif)
  ```

  **Реализация C:** [acd.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-227)

  Источник: [acd.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-220) · [acd.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-99) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_395fb0360b2dee01).

  <a id="reading-method-capi_395fb0360b2dee01"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.acd_remove`](../../docs/core_catalog/bindings/net.lm2#L20985)

  **Форма вызова [`acd_remove`](../../docs/core_catalog/bindings/net.lm2#L20985):**

  ```lm2
  net.lwip\acd_remove(input_netif input_acd)
  ```

  **Реализация C:** [acd.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-152)

  Источник: [acd.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-144) · [acd.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-94) · [LMX adapter: net.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20979)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2299749bf298ca43).

  <a id="reading-method-capi_2299749bf298ca43"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.acd_start`](../../docs/core_catalog/bindings/net.lm2#L21013)

  **Форма вызова [`acd_start`](../../docs/core_catalog/bindings/net.lm2#L21013):**

  ```lm2
  net.lwip\acd_start(input_netif input_acd input_ipaddr)
  ```

  **Реализация C:** [acd.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-182)

  Источник: [acd.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-173) · [acd.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-95) · [LMX adapter: net.lm2:21004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21004)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d3f90e1c08523466).

  <a id="reading-method-capi_d3f90e1c08523466"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.acd_stop`](../../docs/core_catalog/bindings/net.lm2#L23543)

  **Форма вызова [`acd_stop`](../../docs/core_catalog/bindings/net.lm2#L23543):**

  ```lm2
  net.lwip\acd_stop(input_acd)
  ```

  **Реализация C:** [acd.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-210)

  Источник: [acd.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-203) · [acd.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-96) · [LMX adapter: net.lm2:23538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23538)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2eb24ef827204025).

  <a id="reading-method-capi_2eb24ef827204025"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L23119)

  Должен вызываться в цикле каждые ACD_TMR_INTERVAL миллисекунды.

  **Форма вызова [`acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L23119):**

  ```lm2
  net.lwip\acd_tmr()
  ```

  **Реализация C:** [acd.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-240)

  Источник: [acd.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-236) · [acd.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-98) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e1a2e1ecd5a902fc).

  <a id="reading-method-capi_e1a2e1ecd5a902fc"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L20687)

  для внутреннего использования lwIP с помощью ip4.c

  **Форма вызова [`autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L20687):**

  ```lm2
  net.lwip\autoip_accept_packet(input_netif input_addr)
  ```

  **Реализация C:** [autoip.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-372)

  Источник: [autoip.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-79) · [LMX adapter: net.lm2:20679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20679) · [autoip.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-80) · [LMX adapter: net.lm2:20679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20679)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f1e41b6874cf469f).

  <a id="reading-method-capi_f1e41b6874cf469f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L23821)

  Обработать возможное изменение конфигурации сети: соединение отключено.

  **Форма вызова [`autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L23821):**

  ```lm2
  net.lwip\autoip_network_changed_link_down(input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если настроен адрес AutoIP и AutoIP взаимодействует с DHCP, остановите модуль autoip. Когда ссылка поднимается, мы не хотим, чтобы модуль autoip запускался снова. DHCP при необходимости инициирует autoip.

  </details>

  **Реализация C:** [autoip.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-323)

  Источник: [autoip.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-315) · [autoip.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-76) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f66c684f6afeff86).

  <a id="reading-method-capi_f66c684f6afeff86"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L23827)

  Обработать возможное изменение конфигурации сети: подключиться

  **Форма вызова [`autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L23827):**

  ```lm2
  net.lwip\autoip_network_changed_link_up(input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если настроен адрес AutoIP и AutoIP не взаимодействует с DHCP, начните поиск предыдущего адреса.

  </details>

  **Реализация C:** [autoip.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-302)

  Источник: [autoip.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-295) · [autoip.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-75) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ab92322c56f6b8b1).

  <a id="reading-method-capi_ab92322c56f6b8b1"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L23832)

  **Форма вызова [`autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L23832):**

  ```lm2
  net.lwip\autoip_remove_struct(input_netif)
  ```

  **Реализация C:** [autoip.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-119)

  Источник: [autoip.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-112) · [autoip.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-72) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9f86d64a069be10a).

  <a id="reading-method-capi_9f86d64a069be10a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21024)

  **Форма вызова [`autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21024):**

  ```lm2
  net.lwip\autoip_set_struct(input_netif input_autoip)
  ```

  **Реализация C:** [autoip.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-98)

  Источник: [autoip.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-89) · [autoip.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-71) · [LMX adapter: net.lm2:21018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21018)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2a52ae5f6d71607f).

  <a id="reading-method-capi_2a52ae5f6d71607f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.autoip_start`](../../docs/core_catalog/bindings/net.lm2#L23747)

  **Форма вызова [`autoip_start`](../../docs/core_catalog/bindings/net.lm2#L23747):**

  ```lm2
  net.lwip\autoip_start(input_netif)
  ```

  **Реализация C:** [autoip.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-244)

  Источник: [autoip.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-237) · [autoip.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-73) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_118617fdabd5d75e).

  <a id="reading-method-capi_118617fdabd5d75e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L23752)

  **Форма вызова [`autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L23752):**

  ```lm2
  net.lwip\autoip_stop(input_netif)
  ```

  **Реализация C:** [autoip.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-341)

  Источник: [autoip.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-334) · [autoip.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-74) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4ef8ea9ffeb8a5cb).

  <a id="reading-method-capi_4ef8ea9ffeb8a5cb"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23838)

  Удалите структуру dhcp6, ранее установленную в netif, с помощью dhcp6_set_struct().

  **Форма вызова [`dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23838):**

  ```lm2
  net.lwip\dhcp6_cleanup(input_netif)
  ```

  **Реализация C:** [dhcp6.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-206)

  Источник: [dhcp6.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-197) · [dhcp6.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-77) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e2da781a28557e8b).

  <a id="reading-method-capi_e2da781a28557e8b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L23843)

  **Форма вызова [`dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L23843):**

  ```lm2
  net.lwip\dhcp6_disable(input_netif)
  ```

  **Реализация C:** [dhcp6.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-346)

  Источник: [dhcp6.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-83) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f613129591c2b502).

  <a id="reading-method-capi_f613129591c2b502"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L23757)

  **Форма вызова [`dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L23757):**

  ```lm2
  net.lwip\dhcp6_enable_stateful(input_netif)
  ```

  **Реализация C:** [dhcp6.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-299)

  Источник: [dhcp6.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-287) · [dhcp6.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-81) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0a74f7ca5b43eb03).

  <a id="reading-method-capi_0a74f7ca5b43eb03"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L23762)

  **Форма вызова [`dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L23762):**

  ```lm2
  net.lwip\dhcp6_enable_stateless(input_netif)
  ```

  **Реализация C:** [dhcp6.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-316)

  Источник: [dhcp6.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-82) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a796aa71c1db6222).

  <a id="reading-method-capi_a796aa71c1db6222"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L22964)

  Эта function должна существовать, иначе говоря, для добавления предлагаемых серверов NTP в движок NTP (или SNTP). См. LWIP_DHCP6_MAX_NTP_SERVERS.

  **Форма вызова [`dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L22964):**

  ```lm2
  net.lwip\dhcp6_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
  ```

  Источник: [dhcp6.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-90) · [LMX adapter: net.lm2:22956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22956) · [dhcp6.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-93) · [LMX adapter: net.lm2:22956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22956)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c68fb5f378c3c7a5).

  <a id="reading-method-capi_c68fb5f378c3c7a5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21046)

  **Форма вызова [`dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21046):**

  ```lm2
  net.lwip\dhcp6_set_struct(input_netif input_dhcp6)
  ```

  **Реализация C:** [dhcp6.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-185)

  Источник: [dhcp6.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-176) · [dhcp6.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-76) · [LMX adapter: net.lm2:21040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21040)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6a6878cced9053f1).

  <a id="reading-method-capi_6a6878cced9053f1"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23130)

  Обработка timeout DHCPv6 (эта function должна вызываться каждые 500 мс, см. `DHCP6_TIMER_MSECS`).

  **Форма вызова [`dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23130):**

  ```lm2
  net.lwip\dhcp6_tmr()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ожидается, что сервер DHCPv6 ответит в течение короткого периода времени.
  Этот таймер проверяет, истекло ли время ожидания ожидания запроса DHCPv6.

  </details>

  **Реализация C:** [dhcp6.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-799)

  Источник: [dhcp6.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-791) · [dhcp6.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-85) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e3c73f8aa70b0479).

  <a id="reading-method-capi_e3c73f8aa70b0479"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23849)

  Удалите структуру dhcp, ранее установленную в netif, с помощью dhcp_set_struct().

  **Форма вызова [`dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23849):**

  ```lm2
  net.lwip\dhcp_cleanup(input_netif)
  ```

  **Реализация C:** [dhcp.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-778)

  Источник: [dhcp.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-772) · [dhcp.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-123) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed5e0240268671df).

  <a id="reading-method-capi_ed5e0240268671df"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L23136)

  звонить каждую минуту

  **Форма вызова [`dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L23136):**

  ```lm2
  net.lwip\dhcp_coarse_tmr()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Таймер DHCP, который проверяет timeout продления/перепривязки аренды.
  Должен вызываться раз в минуту (см. `DHCP_COARSE_TIMER_SECS`).

  </details>

  **Реализация C:** [dhcp.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-510)

  Источник: [dhcp.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-505) · [dhcp.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-135) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a53b589669814bf8).

  <a id="reading-method-capi_a53b589669814bf8"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L23142)

  звонить каждые полсекунды

  **Форма вызова [`dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L23142):**

  ```lm2
  net.lwip\dhcp_fine_tmr()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обработка timeout транзакции DHCP (эта function должна вызываться каждые 500 мс, см. `DHCP_FINE_TIMER_MSECS`).

  Ожидается, что сервер DHCP ответит в течение короткого периода времени.
  Этот таймер проверяет, истекло ли timeout ожидающего запроса DHCP.

  </details>

  **Реализация C:** [dhcp.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-548)

  Источник: [dhcp.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-540) · [dhcp.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-137) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_eacd092dbb91bfee).

  <a id="reading-method-capi_eacd092dbb91bfee"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L23854)

  **Форма вызова [`dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L23854):**

  ```lm2
  net.lwip\dhcp_inform(input_netif)
  ```

  **Реализация C:** [dhcp.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-895)

  Источник: [dhcp.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-884) · [dhcp.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-131) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fe9b04d40546e076).

  <a id="reading-method-capi_fe9b04d40546e076"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L23860)

  Обработайте возможные изменения в конфигурации сети.

  **Форма вызова [`dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L23860):**

  ```lm2
  net.lwip\dhcp_network_changed_link_up(input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом происходит переход в состояние REBOOTING, чтобы убедиться, что текущий привязанный адрес все еще действителен.

  </details>

  **Реализация C:** [dhcp.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-939)

  Источник: [dhcp.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-933) · [dhcp.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-132) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f2e1406464ca804f).

  <a id="reading-method-capi_f2e1406464ca804f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L23767)

  **Форма вызова [`dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L23767):**

  ```lm2
  net.lwip\dhcp_release(input_netif)
  ```

  **Реализация C:** [dhcp.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1401)

  Источник: [dhcp.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-128) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3e14345f8bf765d1).

  <a id="reading-method-capi_3e14345f8bf765d1"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L23865)

  **Форма вызова [`dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L23865):**

  ```lm2
  net.lwip\dhcp_release_and_stop(input_netif)
  ```

  **Реализация C:** [dhcp.c:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1326)

  Источник: [dhcp.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1319) · [dhcp.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-130) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cd411715f7345edd).

  <a id="reading-method-capi_cd411715f7345edd"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L23772)

  **Форма вызова [`dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L23772):**

  ```lm2
  net.lwip\dhcp_renew(input_netif)
  ```

  **Реализация C:** [dhcp.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1158)

  Источник: [dhcp.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1151) · [dhcp.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-127) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2fb3ee10a85a5f64).

  <a id="reading-method-capi_2fb3ee10a85a5f64"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L22951)

  Эта function должна существовать, иначе говоря, для добавления предлагаемых серверов NTP в движок NTP (или SNTP). См. LWIP_DHCP_MAX_NTP_SERVERS.

  **Форма вызова [`dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L22951):**

  ```lm2
  net.lwip\dhcp_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
  ```

  Источник: [dhcp.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-141) · [LMX adapter: net.lm2:22943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22943) · [dhcp.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-144) · [LMX adapter: net.lm2:22943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22943)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_07d1c8f1ff2654e2).

  <a id="reading-method-capi_07d1c8f1ff2654e2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21035)

  **Форма вызова [`dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L21035):**

  ```lm2
  net.lwip\dhcp_set_struct(input_netif input_dhcp)
  ```

  **Реализация C:** [dhcp.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-757)

  Источник: [dhcp.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-748) · [dhcp.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-122) · [LMX adapter: net.lm2:21029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21029)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_60c2f2e62bf4f5a9).

  <a id="reading-method-capi_60c2f2e62bf4f5a9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L23778)

  **Результат:** error code lwIP
  - ERR_OK - Нет ошибки
  - ERR_MEM - Недостаточно memory

  **Форма вызова [`dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L23778):**

  ```lm2
  net.lwip\dhcp_start(input_netif)
  ```

  <a id="worked-capi_6894b861e4d9b024"></a>
  **Пример на LMX · `dhcp_start`**

  Вызовем `dhcp_start` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :net.lwip\err_t net.lwip\dhcp_start(netif)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [dhcp.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-807)

  Источник: [dhcp.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-793) · [dhcp.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-126) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6894b861e4d9b024).

  <a id="reading-method-capi_6894b861e4d9b024"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L23870)

  **Форма вызова [`dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L23870):**

  ```lm2
  net.lwip\dhcp_stop(input_netif)
  ```

  **Реализация C:** [dhcp.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1413)

  Источник: [dhcp.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-129) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811) · [dhcp.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1413)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bcf8de7c1f1bd33e).

  <a id="reading-method-capi_bcf8de7c1f1bd33e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

### ARP и обнаружение соседей

Протоколы поддерживают сведения о соседних узлах и адресах канального уровня.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | Интерфейс и адрес соседа выбирают запись ARP/ND. Ethaddr задаёт Ethernet-адрес при добавлении статической записи. |
| `i`, `eth_ret` | Get_entry получает индекс i и возвращает указатели на адрес IP, интерфейс и Ethernet-адрес через ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr — полученный ARP-заголовок; p — входной пакет. Q — исходящий пакет, передаваемый после определения адреса соседа. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | Флаги IPv6 RA выбирают настройку DHCPv6. Addr_idx/new_state сообщают изменение адресного слота для MLD. Type задаёт вид записи ARP в netifapi. |

- [`net.acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L21058)

  Обрабатывает каждый входящий packet ARP, вызываемый etharp_input().

  **Форма вызова [`acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L21058):**

  ```lm2
  net.lwip\acd_arp_reply(input_netif input_hdr)
  ```

  **Реализация C:** [acd.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-376)

  Источник: [acd.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-369) · [acd.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-97) · [LMX adapter: net.lm2:21051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21051)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_42f66d3a4f6f2ddd).

  <a id="reading-method-capi_42f66d3a4f6f2ddd"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L21211)

  Эта function вызывается из модуля nd6 при получении сообщения RA. Она запускает запросы DHCPv6 (если включено).

  **Форма вызова [`dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L21211):**

  ```lm2
  net.lwip\dhcp6_nd6_ra_trigger(input_netif input_managed_addr_config input_other_config)
  ```

  **Реализация C:** [dhcp6.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-586)

  Источник: [dhcp6.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-582) · [dhcp6.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-87) · [LMX adapter: net.lm2:21201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21201)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_46104737c1e4af67).

  <a id="reading-method-capi_46104737c1e4af67"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L20730)

  Отправьте packet запроса ARP, объявляющий ipaddr. Используется для отправки сообщений объявлений для обнаружения конфликта адресов.

  **Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

  **Форма вызова [`etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L20730):**

  ```lm2
  net.lwip\etharp_acd_announce(input_netif input_ipaddr)
  ```

  **Реализация C:** [etharp.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1243)

  Источник: [etharp.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1232) · [etharp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-93) · [LMX adapter: net.lm2:20720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20720)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_312aaa78ceaf49e7).

  <a id="reading-method-capi_312aaa78ceaf49e7"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L20739)

  Отправьте packet запроса ARP для проверки ipaddr. Используется для отправки тестовых сообщений для обнаружения конфликта адресов.

  **Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

  **Форма вызова [`etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L20739):**

  ```lm2
  net.lwip\etharp_acd_probe(input_netif input_ipaddr)
  ```

  **Реализация C:** [etharp.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1225)

  Источник: [etharp.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1214) · [etharp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-92) · [LMX adapter: net.lm2:20720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20720)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c351bfc9cf71538d).

  <a id="reading-method-capi_c351bfc9cf71538d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L19722)

  Добавьте новую статическую запись в таблицу ARP. Если запись для указанного адреса IP существует, эта запись перезаписывается. Если packet поставлены в очередь по указанному адресу IP, они отправляются.

  **Результат:** См. return value etharp_add_static_entry.

  **Форма вызова [`etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L19722):**

  ```lm2
  net.lwip\etharp_add_static_entry(input_ipaddr input_ethaddr)
  ```

  **Реализация C:** [etharp.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-504)

  Источник: [etharp.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-495) · [etharp.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-97) · [LMX adapter: net.lm2:19712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19712)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8f2d4eb2ab8a59ca).

  <a id="reading-method-capi_8f2d4eb2ab8a59ca"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L23878)

  Для сетевых интерфейсов Ethernet мы можем захотеть отправить "gratuitous ARP"; это packet ARP, отправленный узлом для того, чтобы заставить другие узлы спонтанно обновить запись в своем cache ARP. Из RFC 3220 "IP Mobility Support for IPv4"  раздела 4.6.

  **Форма вызова [`etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L23878):**

  ```lm2
  net.lwip\etharp_cleanup_netif(input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удалите все записи таблицы ARP указанного netif.

  </details>

  **Реализация C:** [etharp.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-560)

  Источник: [etharp.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-554) · [etharp.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-84) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0ef08da96bd50972).

  <a id="reading-method-capi_0ef08da96bd50972"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L22790)

  Возможность перебора стабильных записей таблицы ARP.

  **Результат:** 1 для действительного index, 0 в противном случае.

  **Форма вызова [`etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L22790):**

  ```lm2
  net.lwip\etharp_get_entry(input_i input_ipaddr input_netif input_eth_ret)
  ```

  **Реализация C:** [etharp.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-613)

  Источник: [etharp.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-603) · [etharp.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-80) · [LMX adapter: net.lm2:22777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22777)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_40aea94f9effbf16).

  <a id="reading-method-capi_40aea94f9effbf16"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_input`](../../docs/core_catalog/bindings/net.lm2#L21691)

  Отвечает на запросы ARP к нам. После того как ARP ответит нам, добавьте запись в cache для отправки packet IP, находящихся в очереди. Обновляет cache с помощью отслеживаемых пар адресов.

  **Форма вызова [`etharp_input`](../../docs/core_catalog/bindings/net.lm2#L21691):**

  ```lm2
  net.lwip\etharp_input(input_p input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен вызываться для входящих packet ARP. Эта function освобождает pbuf в argument.

  см.: pbuf_free()

  </details>

  **Реализация C:** [etharp.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-642)

  Источник: [etharp.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-629) · [etharp.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-101) · [LMX adapter: net.lm2:21683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21683)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4e88d873d0be72e8).

  <a id="reading-method-capi_4e88d873d0be72e8"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_output`](../../docs/core_catalog/bindings/net.lm2#L21088)

  Определите и заполните заголовок адреса Ethernet для исходящего packet IP.

  **Результат:** - ERR_RTE Нет маршрута к месту назначения (нет шлюза к внешним сетям) или type возвращаемого значения etharp_query() или ethernet_output().

  **Форма вызова [`etharp_output`](../../docs/core_catalog/bindings/net.lm2#L21088):**

  ```lm2
  net.lwip\etharp_output(input_netif input_q input_ipaddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для многоадресной и широковещательной рассылки IP выбираются соответствующие address Ethernet, и packet передается по каналу.

  Для одноадресных address packet передается в etharp_query(). В случае, если address IP находится за пределами локальной сети, используется address IP шлюза.

  </details>

  **Реализация C:** [etharp.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-792)

  Источник: [etharp.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-773) · [etharp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-81) · [LMX adapter: net.lm2:21076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21076)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9899343a133ddb9c).

  <a id="reading-method-capi_9899343a133ddb9c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_query`](../../docs/core_catalog/bindings/net.lm2#L20871)

  Отправьте запрос ARP для данного адреса IP и/или поставьте packet в queue.

  **Результат:** - ERR_BUF Не удалось освободить место для заголовка Ethernet.
  - ERR_MEM Аппаратный адрес неизвестен, и больше нет доступных записей ARP для запроса адреса или постановки packet в queue.
  - ERR_MEM Не удалось поставить packet в queue из-за нехватки memory.
  - ERR_RTE Нет маршрута до пункта назначения (нет шлюза во внешние сети).
  - ERR_ARG Указан неодноадресный адрес, он не появится в cache ARP.

  **Форма вызова [`etharp_query`](../../docs/core_catalog/bindings/net.lm2#L20871):**

  ```lm2
  net.lwip\etharp_query(input_netif input_ipaddr input_q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если адрес IP еще не был в cache, добавляется ожидающая запись в cache ARP и для данного адреса отправляется запрос ARP. packet ставится в очередь на этой записи.

  Если адрес IP уже находился в cache, для данного адреса отправляется новый запрос ARP. packet ставится в очередь на этой записи.

  Если адрес IP уже был стабилен в cache и передан packet, он отправляется напрямую, а запрос ARP не отправляется.

  Если адрес IP уже стабилен в cache и packet не передан, отправляется запрос ARP.

  примечание: q должен быть только packet ONE, а не queue packet!

  </details>

  **Реализация C:** [etharp.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-934)

  Источник: [etharp.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-900) · [etharp.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-82) · [LMX adapter: net.lm2:20856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20856)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cc883c437a424632).

  <a id="reading-method-capi_cc883c437a424632"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L23397)

  Удалите статическую запись из таблицы ARP, добавленную ранее с помощью вызова etharp_add_static_entry.

  **Результат:** ERR_OK: запись удалена ERR_MEM: запись не найдена ERR_ARG: запись была не статической, а динамической

  **Форма вызова [`etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L23397):**

  ```lm2
  net.lwip\etharp_remove_static_entry(input_ipaddr)
  ```

  **Реализация C:** [etharp.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-530)

  Источник: [etharp.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-521) · [etharp.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-98) · [LMX adapter: net.lm2:23390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23390)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e50fe97fdd682966).

  <a id="reading-method-capi_e50fe97fdd682966"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_request`](../../docs/core_catalog/bindings/net.lm2#L20748)

  Отправьте packet запроса ARP с запросом ipaddr.

  **Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

  **Форма вызова [`etharp_request`](../../docs/core_catalog/bindings/net.lm2#L20748):**

  ```lm2
  net.lwip\etharp_request(input_netif input_ipaddr)
  ```

  **Реализация C:** [etharp.c:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1207)

  Источник: [etharp.c:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1197) · [etharp.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-83) · [LMX adapter: net.lm2:20720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20720)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_70f8b298ed8e449f).

  <a id="reading-method-capi_70f8b298ed8e449f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L23161)

  Очищает просроченные записи в таблице ARP.

  **Форма вызова [`etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L23161):**

  ```lm2
  net.lwip\etharp_tmr()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызывать каждые миллисекунды ARP_TMR_INTERVAL (секунды 1), чтобы истечь записи в таблице ARP.

  </details>

  **Реализация C:** [etharp.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-198)

  Источник: [etharp.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-191) · [etharp.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-77) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4f239176f94d27ee).

  <a id="reading-method-capi_4f239176f94d27ee"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L20968)

  ARP (для atTable и ipNetToMediaTable)

  **Форма вызова [`mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L20968):**

  ```lm2
  net.lwip\mib2_add_arp_entry(input_ni input_ip)
  ```

  Источник: [snmp.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-150) · [LMX adapter: net.lm2:20961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20961) · [snmp.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-151) · [LMX adapter: net.lm2:20961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20961)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_aa863d246e086e7f).

  <a id="reading-method-capi_aa863d246e086e7f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L20974)

  **Форма вызова [`mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L20974):**

  ```lm2
  net.lwip\mib2_remove_arp_entry(input_ni input_ip)
  ```

  Источник: [snmp.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-152) · [LMX adapter: net.lm2:20961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20961)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c3224574f1cf001d).

  <a id="reading-method-capi_c3224574f1cf001d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L21172)

  Состояние записи локального адреса IPv6 скоро изменится. При необходимости присоединитесь к группе многоадресной рассылки запрошенного узла для данного адреса или покиньте ее.

  **Форма вызова [`nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L21172):**

  ```lm2
  net.lwip\nd6_adjust_mld_membership(input_netif input_addr_idx input_new_state)
  ```

  **Реализация C:** [nd6.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2455)

  Источник: [nd6.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2446) · [nd6.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-80) · [LMX adapter: net.lm2:21162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21162)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0077a721975b5bef).

  <a id="reading-method-capi_0077a721975b5bef"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L23896)

  Удалите все префиксы, neighbor_cache и записи маршрутизатора указанного netif.

  **Форма вызова [`nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L23896):**

  ```lm2
  net.lwip\nd6_cleanup_netif(input_netif)
  ```

  **Реализация C:** [nd6.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2418)

  Источник: [nd6.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2412) · [nd6.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-78) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_de31049dae22e6e2).

  <a id="reading-method-capi_de31049dae22e6e2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L23231)

  Очистите cache назначения.

  **Форма вызова [`nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L23231):**

  ```lm2
  net.lwip\nd6_clear_destination_cache()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта операция может потребоваться для обеспечения согласованности в свете изменения локальных address и/или использования перехватчика шлюза.

  </details>

  **Реализация C:** [nd6.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-1654)

  Источник: [nd6.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-1647) · [nd6.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-71) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b4a0d16f3bf0ad06).

  <a id="reading-method-capi_b4a0d16f3bf0ad06"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L23433)

  Найдите объявленный маршрутизатором маршрут до заданного пункта назначения. Этот маршрут может основываться на префиксе on-link или маршрутизаторе по умолчанию.

  **Результат:** netif, который будет использоваться для назначения, или NULL, если ничего не найдено.

  **Форма вызова [`nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L23433):**

  ```lm2
  net.lwip\nd6_find_route(input_ip6addr)
  ```

  <a id="worked-capi_b1a9f029ea1ca89b"></a>
  **Пример на LMX · `nd6_find_route`**

  Сохраним адрес, возвращённый `nd6_find_route`, и проверим его перед обращением к данным.

  ```lm2
  address :@net.lwip\struct_netif net.lwip\nd6_find_route(ip6addr)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если подходящий маршрут найден, возвращаемый netif гарантированно будет в подходящем состоянии (работает, установлено соединение) для использования для передачи packet.

  </details>

  **Реализация C:** [nd6.c:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-1783)

  Источник: [nd6.c:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-1772) · [nd6.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-72) · [LMX adapter: net.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23425)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b1a9f029ea1ca89b).

  <a id="reading-method-capi_b1a9f029ea1ca89b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L19766)

  Получите путь MTU для пункта назначения.

  **Результат:** Путь MTU, если он известен, или MTU по умолчанию для netif.

  **Форма вызова [`nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L19766):**

  ```lm2
  net.lwip\nd6_get_destination_mtu(input_ip6addr input_netif)
  ```

  **Реализация C:** [nd6.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2340)

  Источник: [nd6.c:2332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2332) · [nd6.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-74) · [LMX adapter: net.lm2:19757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19757)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dfdea0c0b621b850).

  <a id="reading-method-capi_dfdea0c0b621b850"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_input`](../../docs/core_catalog/bindings/net.lm2#L21672)

  Обработать входящее сообщение об обнаружении соседа

  **Форма вызова [`nd6_input`](../../docs/core_catalog/bindings/net.lm2#L21672):**

  ```lm2
  net.lwip\nd6_input(input_p input_inp)
  ```

  **Реализация C:** [nd6.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-342)

  Источник: [nd6.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-335) · [nd6.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-70) · [LMX adapter: net.lm2:21644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21644)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c243659f5a6a242d).

  <a id="reading-method-capi_c243659f5a6a242d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L23444)

  Предоставьте процессу обнаружения соседей подсказку о том, что пункт назначения доступен. Вызывается tcp_receive при получении или отправке ACK (согласно RFC). Это полезно, чтобы избежать отправки сообщений NS каждые 30 секунд.

  **Форма вызова [`nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L23444):**

  ```lm2
  net.lwip\nd6_reachability_hint(input_ip6addr)
  ```

  **Реализация C:** [nd6.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2372)

  Источник: [nd6.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2362) · [nd6.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-76) · [LMX adapter: net.lm2:23437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23437)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c9410607e4a10e11).

  <a id="reading-method-capi_c9410607e4a10e11"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L23902)

  Netif был добавлен, настроен или повторно подключен (подключение)

  **Форма вызова [`nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L23902):**

  ```lm2
  net.lwip\nd6_restart_netif(input_netif)
  ```

  **Реализация C:** [nd6.c:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2482)

  Источник: [nd6.c:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2480) · [nd6.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-82) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_42ce915fb24ba7f1).

  <a id="reading-method-capi_42ce915fb24ba7f1"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23237)

  Периодический таймер для function обнаружения соседей:

  **Форма вызова [`nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23237):**

  ```lm2
  net.lwip\nd6_tmr()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - Обновление состояний доступности соседей.
  - Обновление возраста записей cache назначения.
  - Обновление таймеров аннулирования маршрутизаторов по умолчанию и префиксов каналов.
  - Обновление lifetime наших address
  - Выполните обнаружение дубликатов address (DAD) для наших address.
  - Отправка запросов маршрутизатора

  </details>

  **Реализация C:** [nd6.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-988)

  Источник: [nd6.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-977) · [nd6.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-69) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_db79dd845028272f).

  <a id="reading-method-capi_db79dd845028272f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L19736)

  **Форма вызова [`netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L19736):**

  ```lm2
  net.lwip\netifapi_arp_add(input_ipaddr input_ethaddr input_type)
  ```

  Источник: [netifapi.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-65) · [LMX adapter: net.lm2:19727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19727) · [netifapi.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-66) · [LMX adapter: net.lm2:19727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19727)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_df342eb4b91db5a3).

  <a id="reading-method-capi_df342eb4b91db5a3"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L19691)

  **Форма вызова [`netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L19691):**

  ```lm2
  net.lwip\netifapi_arp_remove(input_ipaddr input_type)
  ```

  Источник: [netifapi.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-67) · [LMX adapter: net.lm2:19684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19684) · [netifapi.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-68) · [LMX adapter: net.lm2:19684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19684)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c1812061a00274e2).

  <a id="reading-method-capi_c1812061a00274e2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

### Состояние интерфейса и маршруты

Интерфейс хранит адреса и состояние подключения; маршруты выбирают выход для пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp выбирает интерфейс; default_multicast_netif задаёт интерфейс multicast по умолчанию. Pcb — привязываемый TCP/UDP/raw endpoint либо UDP endpoint для учёта MIB. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw задают IPv4-конфигурацию; src/dest/ip6addr — адреса для выбора маршрута. Dflt отмечает маршрут по умолчанию в MIB. |
| `p`, `q`, `state`, `init`, `input` | P/q — пакеты для входной обработки или отправки. State — данные драйвера; init и input — callbacks инициализации интерфейса и обработки пакета. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks обрабатывают изменения интерфейса; reason/args описывают конкретное событие. Netifapi_common вызывает voidfunc или errtfunc в сетевом контексте. |
| `idx`, `index`, `name` | Idx/index выбирает интерфейс. Index_to_name записывает имя в name; name_to_index читает name и возвращает индекс результатом либо через index у netifapi. |

- [`net.ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L21104)

  Определите и заполните заголовок адреса Ethernet для исходящего packet IPv6.

  **Результат:** - ERR_OK или return value `nd6_get_next_hop_addr_or_queue`.

  **Форма вызова [`ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L21104):**

  ```lm2
  net.lwip\ethip6_output(input_netif input_q input_ip6addr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для многоадресной рассылки IPv6 выбираются соответствующие address Ethernet, и packet передается по каналу.

  Для одноадресных address спросите модуль ND6, что делать. Это либо позволит нам отправить packet сразу, либо поставить его в queue на потом, если не произойдет ошибка.

  произвольные address

  </details>

  **Реализация C:** [ethip6.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fethip6.c&lang=ru#line-79)

  Источник: [ethip6.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fethip6.c&lang=ru#line-59) · [ethip6.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fethip6.h&lang=ru#line-60) · [LMX adapter: net.lm2:21093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21093)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_29bf98ae91968c32).

  <a id="reading-method-capi_29bf98ae91968c32"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip4_route`](../../docs/core_catalog/bindings/net.lm2#L23368)

  Находит соответствующий сетевой интерфейс для данного адреса IP. Он ищет список сетевых интерфейсов линейно. Соответствие обнаруживается, если замаскированный адрес IP сетевого интерфейса равен замаскированному адресу IP, указанному function.

  **Результат:** нетиф, по которому отправить, чтобы достичь места назначения

  **Форма вызова [`ip4_route`](../../docs/core_catalog/bindings/net.lm2#L23368):**

  ```lm2
  net.lwip\ip4_route(input_dest)
  ```

  <a id="worked-capi_16d7d9553fafaa51"></a>
  **Пример на LMX · `ip4_route`**

  Сохраним адрес, возвращённый `ip4_route`, и проверим его перед обращением к данным.

  ```lm2
  address :@net.lwip\struct_netif net.lwip\ip4_route(dest)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [ip4.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-152)

  Источник: [ip4.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-142) · [ip4.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-65) · [LMX adapter: net.lm2:23359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23359)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_16d7d9553fafaa51).

  <a id="reading-method-capi_16d7d9553fafaa51"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L23409)

  Маршрутизация IPv4 на основе источника должна быть полностью реализована в LWIP_HOOK_IP4_ROUTE_SRC(). Эта function предоставляет только parameter.

  **Форма вызова [`ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L23409):**

  ```lm2
  net.lwip\ip4_route_src(input_src input_dest)
  ```

  **Реализация C:** [ip4.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-129)

  Источник: [ip4.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-124) · [ip4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-67) · [LMX adapter: net.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23401)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1a66d6533ad6d85b).

  <a id="reading-method-capi_1a66d6533ad6d85b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L23738)

  **Форма вызова [`ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L23738):**

  ```lm2
  net.lwip\ip4_set_default_multicast_netif(input_default_multicast_netif)
  ```

  **Реализация C:** [ip4.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-117)

  Источник: [ip4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-92) · [LMX adapter: net.lm2:23734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23734)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_69cefb56b8280869).

  <a id="reading-method-capi_69cefb56b8280869"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip6_route`](../../docs/core_catalog/bindings/net.lm2#L23459)

  Находит соответствующий сетевой интерфейс для данного адреса IPv6.

  **Результат:** нетиф, по которому отправить, чтобы достичь места назначения

  **Форма вызова [`ip6_route`](../../docs/core_catalog/bindings/net.lm2#L23459):**

  ```lm2
  net.lwip\ip6_route(input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Находит соответствующий сетевой интерфейс для данного адреса IPv6. Он пытается выбрать netif, следуя последовательности эвристик: 1) если есть только netif 1, вернуть его 2) если пункт назначения является зональным адресом, сопоставить его зону с netif 3), если адрес источника или назначения является адресом с ограниченной областью, сопоставить зону адреса источника (если установлен) или адрес (если нет) в netif 4) пытается сопоставить подсеть назначения с настроенным адресом 5) пытается найти маршрут, объявленный маршрутизатором 6) пытается сопоставить (незаданный) адрес источника с netif 7) возвращает netif по умолчанию, если настроено

  Обратите внимание, что каждый из двух указанных address может быть правильно зонирован, а может и не быть.

  </details>

  **Реализация C:** [ip6.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-86)

  Источник: [ip6.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-67) · [ip6.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-60) · [LMX adapter: net.lm2:23448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23448)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ad155e1d9b9d3264).

  <a id="reading-method-capi_ad155e1d9b9d3264"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L23949)

  IP

  **Форма вызова [`mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L23949):**

  ```lm2
  net.lwip\mib2_add_ip4(input_ni)
  ```

  Источник: [snmp.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-158) · [LMX adapter: net.lm2:23944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23944) · [snmp.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-160) · [LMX adapter: net.lm2:23944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23944)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5203b0521c95e3d5).

  <a id="reading-method-capi_5203b0521c95e3d5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L22985)

  **Форма вызова [`mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L22985):**

  ```lm2
  net.lwip\mib2_add_route_ip4(input_dflt input_ni)
  ```

  Источник: [snmp.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-162) · [LMX adapter: net.lm2:22979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22979)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e6d254a3a5081903).

  <a id="reading-method-capi_e6d254a3a5081903"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L23955)

  сетевой интерфейс

  **Форма вызова [`mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L23955):**

  ```lm2
  net.lwip\mib2_netif_added(input_ni)
  ```

  Источник: [snmp.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-145) · [LMX adapter: net.lm2:23944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23944) · [snmp.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-146) · [LMX adapter: net.lm2:23944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23944)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_90ed24bc31f6ab2f).

  <a id="reading-method-capi_90ed24bc31f6ab2f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L23960)

  **Форма вызова [`mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L23960):**

  ```lm2
  net.lwip\mib2_netif_removed(input_ni)
  ```

  Источник: [snmp.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-147) · [LMX adapter: net.lm2:23944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23944)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fc288ed8a8dcc284).

  <a id="reading-method-capi_fc288ed8a8dcc284"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L23965)

  **Форма вызова [`mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L23965):**

  ```lm2
  net.lwip\mib2_remove_ip4(input_ni)
  ```

  Источник: [snmp.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-161) · [LMX adapter: net.lm2:23944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23944)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5933a92fa3dff48f).

  <a id="reading-method-capi_5933a92fa3dff48f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L22991)

  **Форма вызова [`mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L22991):**

  ```lm2
  net.lwip\mib2_remove_route_ip4(input_dflt input_ni)
  ```

  Источник: [snmp.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-163) · [LMX adapter: net.lm2:22979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22979)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d64d18566764310).

  <a id="reading-method-capi_5d64d18566764310"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L24172)

  UDP

  **Форма вызова [`mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L24172):**

  ```lm2
  net.lwip\mib2_udp_bind(input_pcb)
  ```

  Источник: [snmp.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-166) · [LMX adapter: net.lm2:24167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24167) · [snmp.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-168) · [LMX adapter: net.lm2:24167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24167)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f3cb358d030f7da6).

  <a id="reading-method-capi_f3cb358d030f7da6"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L24177)

  **Форма вызова [`mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L24177):**

  ```lm2
  net.lwip\mib2_udp_unbind(input_pcb)
  ```

  Источник: [snmp.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-169) · [LMX adapter: net.lm2:24167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24167)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_28ae781bea111340).

  <a id="reading-method-capi_28ae781bea111340"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_add`](../../docs/core_catalog/bindings/net.lm2#L20788)

  **Форма вызова [`netif_add`](../../docs/core_catalog/bindings/net.lm2#L20788):**

  ```lm2
  net.lwip\netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
  ```

  **Реализация C:** [netif.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-287)

  Источник: [netif.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-434) · [LMX adapter: net.lm2:20773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20773)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_35529b994836cf07).

  <a id="reading-method-capi_35529b994836cf07"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L19979)

  **Форма вызова [`netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L19979):**

  ```lm2
  net.lwip\netif_add_ext_callback(input_callback input_fn)
  ```

  **Реализация C:** [netif.c:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1797)

  Источник: [netif.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1790) · [netif.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-679) · [LMX adapter: net.lm2:19973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19973)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a204c6682593bc24).

  <a id="reading-method-capi_a204c6682593bc24"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L23105)

  **Форма вызова [`netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L23105):**

  ```lm2
  net.lwip\netif_alloc_client_data_id()
  ```

  **Реализация C:** [netif.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1343)

  Источник: [netif.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-231) · [LMX adapter: net.lm2:23100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23100)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_03593eb47009e65d).

  <a id="reading-method-capi_03593eb47009e65d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_find`](../../docs/core_catalog/bindings/net.lm2#L18726)

  Возвращает сетевой интерфейс по его имени. Имя имеет вид "et0", где первые две буквы — это field "name" в structure netif, а цифра — в field num в той же structure.

  **Форма вызова [`netif_find`](../../docs/core_catalog/bindings/net.lm2#L18726):**

  ```lm2
  net.lwip\netif_find(input_name)
  ```

  **Реализация C:** [netif.c:1757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1757)

  Источник: [netif.c:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1749) · [netif.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-444) · [LMX adapter: net.lm2:18718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18718)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f4b723c11549279b).

  <a id="reading-method-capi_f4b723c11549279b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L24387)

  **Форма вызова [`netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L24387):**

  ```lm2
  net.lwip\netif_get_by_index(input_idx)
  ```

  **Реализация C:** [netif.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1732)

  Источник: [netif.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1725) · [netif.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-575) · [LMX adapter: net.lm2:24382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24382)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a0295b7154379415).

  <a id="reading-method-capi_a0295b7154379415"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L23049)

  **Форма вызова [`netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L23049):**

  ```lm2
  net.lwip\netif_get_loopif()
  ```

  **Реализация C:** [netif.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-147)

  Источник: [netif.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-690) · [LMX adapter: net.lm2:23044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23044)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_feefafc097b56ff4).

  <a id="reading-method-capi_feefafc097b56ff4"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L22927)

  **Форма вызова [`netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L22927):**

  ```lm2
  net.lwip\netif_index_to_name(input_idx input_name)
  ```

  **Реализация C:** [netif.c:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1712)

  Источник: [netif.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1703) · [netif.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-574) · [LMX adapter: net.lm2:22920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22920)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4c979b25e57cf4bb).

  <a id="reading-method-capi_4c979b25e57cf4bb"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_init`](../../docs/core_catalog/bindings/net.lm2#L23252)

  **Форма вызова [`netif_init`](../../docs/core_catalog/bindings/net.lm2#L23252):**

  ```lm2
  net.lwip\netif_init()
  ```

  **Реализация C:** [netif.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-188)

  Источник: [netif.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-429) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d18722e49727f89).

  <a id="reading-method-capi_5d18722e49727f89"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_input`](../../docs/core_catalog/bindings/net.lm2#L21634)

  **Форма вызова [`netif_input`](../../docs/core_catalog/bindings/net.lm2#L21634):**

  ```lm2
  net.lwip\netif_input(input_p input_inp)
  ```

  **Реализация C:** [netif.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-228)

  Источник: [netif.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-529) · [LMX adapter: net.lm2:21599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_abd89e473fe62380).

  <a id="reading-method-capi_abd89e473fe62380"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20594)

  Вызвать расширенное событие состояния netif

  **Форма вызова [`netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20594):**

  ```lm2
  net.lwip\netif_invoke_ext_callback(input_netif input_reason input_args)
  ```

  **Реализация C:** [netif.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1847)

  Источник: [netif.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1840) · [netif.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-681) · [LMX adapter: net.lm2:20585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20585)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c8642f30d3661118).

  <a id="reading-method-capi_c8642f30d3661118"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L21071)

  **Результат:** ERR_OK, если packet отправлен. ERR_MEM, если не удалось выделить pbuf, используемый для копирования packet.

  **Форма вызова [`netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L21071):**

  ```lm2
  net.lwip\netif_loop_output(input_netif input_p)
  ```

  **Реализация C:** [netif.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1123)

  Источник: [netif.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1107) · [netif.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-522) · [LMX adapter: net.lm2:21063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21063)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ffc15dab90e065ea).

  <a id="reading-method-capi_ffc15dab90e065ea"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L18735)

  **Форма вызова [`netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L18735):**

  ```lm2
  net.lwip\netif_name_to_index(input_name)
  ```

  **Реализация C:** [netif.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1693)

  Источник: [netif.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1685) · [netif.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-573) · [LMX adapter: net.lm2:18730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18730)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1d0923af3de69e40).

  <a id="reading-method-capi_1d0923af3de69e40"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_poll`](../../docs/core_catalog/bindings/net.lm2#L23910)

  Вызовите netif_poll() в основном цикле вашего приложения. Это сделано для предотвращения повторного входа в нереентерабельные function, такие как tcp_input(). packet, переданные в netif_loop_output(), помещаются в список, который передается в netif->input() с помощью netif_poll().

  **Форма вызова [`netif_poll`](../../docs/core_catalog/bindings/net.lm2#L23910):**

  ```lm2
  net.lwip\netif_poll(input_netif)
  ```

  **Реализация C:** [netif.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1254)

  Источник: [netif.c:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1247) · [netif.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-523) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f575f96bfec1aa93).

  <a id="reading-method-capi_f575f96bfec1aa93"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L23258)

  Вызывает netif_poll() для каждого нетифа в netif_list.

  **Форма вызова [`netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L23258):**

  ```lm2
  net.lwip\netif_poll_all()
  ```

  **Реализация C:** [netif.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1324)

  Источник: [netif.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1320) · [netif.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-525) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_522e0a31b7c9120b).

  <a id="reading-method-capi_522e0a31b7c9120b"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.netif_remove`](../../docs/core_catalog/bindings/net.lm2#L23915)

  **Форма вызова [`netif_remove`](../../docs/core_catalog/bindings/net.lm2#L23915):**

  ```lm2
  net.lwip\netif_remove(input_netif)
  ```

  **Реализация C:** [netif.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-766)

  Источник: [netif.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-759) · [netif.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-442) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_04871a337bcf44d4).

  <a id="reading-method-capi_04871a337bcf44d4"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L23533)

  **Форма вызова [`netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L23533):**

  ```lm2
  net.lwip\netif_remove_ext_callback(input_callback)
  ```

  **Реализация C:** [netif.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1814)

  Источник: [netif.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1808) · [netif.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-680) · [LMX adapter: net.lm2:23529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23529)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e8d72d0d47d1d530).

  <a id="reading-method-capi_e8d72d0d47d1d530"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L23920)

  **Форма вызова [`netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L23920):**

  ```lm2
  net.lwip\netif_set_default(input_netif)
  ```

  **Реализация C:** [netif.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-851)

  Источник: [netif.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-843) · [netif.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-450) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b269b28cb5e4ff12).

  <a id="reading-method-capi_b269b28cb5e4ff12"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L23925)

  **Форма вызова [`netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L23925):**

  ```lm2
  net.lwip\netif_set_down(input_netif)
  ```

  **Реализация C:** [netif.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-951)

  Источник: [netif.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-475) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_16635fd59f351bde).

  <a id="reading-method-capi_16635fd59f351bde"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L20716)

  **Форма вызова [`netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L20716):**

  ```lm2
  net.lwip\netif_set_gw(input_netif input_gw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вызовите netif_set_addr(), если вы также хотите изменить IP-адрес и маску сети.

  </details>

  **Реализация C:** [netif.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-644)

  Источник: [netif.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-634) · [netif.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-455) · [LMX adapter: net.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20710)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0cebaa745abd6dc5).

  <a id="reading-method-capi_0cebaa745abd6dc5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L20607)

  Спросить, активна ли ссылка

  **Форма вызова [`netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L20607):**

  ```lm2
  net.lwip\netif_set_link_callback(input_netif input_link_callback)
  ```

  **Реализация C:** [netif.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1096)

  Источник: [netif.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-490) · [LMX adapter: net.lm2:20599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20599) · [netif.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-494) · [LMX adapter: net.lm2:20599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fe218f40c8657c6c).

  <a id="reading-method-capi_fe218f40c8657c6c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L23930)

  **Форма вызова [`netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L23930):**

  ```lm2
  net.lwip\netif_set_link_down(input_netif)
  ```

  **Реализация C:** [netif.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1058)

  Источник: [netif.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-489) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4a43a6c6f8c6acc2).

  <a id="reading-method-capi_4a43a6c6f8c6acc2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L23935)

  **Форма вызова [`netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L23935):**

  ```lm2
  net.lwip\netif_set_link_up(input_netif)
  ```

  **Реализация C:** [netif.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1020)

  Источник: [netif.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-488) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_00d2eb4c22c1f45a).

  <a id="reading-method-capi_00d2eb4c22c1f45a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L20768)

  **Форма вызова [`netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L20768):**

  ```lm2
  net.lwip\netif_set_netmask(input_netif input_netmask)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вызовите netif_set_addr(), если вы также хотите изменить IP-адрес и шлюз по умолчанию.

  </details>

  **Реализация C:** [netif.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-583)

  Источник: [netif.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-572) · [netif.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-454) · [LMX adapter: net.lm2:20762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20762)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_44ce142747b79a91).

  <a id="reading-method-capi_44ce142747b79a91"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L20618)

  **Форма вызова [`netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L20618):**

  ```lm2
  net.lwip\netif_set_remove_callback(input_netif input_remove_callback)
  ```

  **Реализация C:** [netif.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1005)

  Источник: [netif.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-485) · [LMX adapter: net.lm2:20611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20611)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7673b90c0527cf01).

  <a id="reading-method-capi_7673b90c0527cf01"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L20629)

  **Форма вызова [`netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L20629):**

  ```lm2
  net.lwip\netif_set_status_callback(input_netif input_status_callback)
  ```

  **Реализация C:** [netif.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-989)

  Источник: [netif.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-476) · [LMX adapter: net.lm2:20622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20622) · [netif.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-482) · [LMX adapter: net.lm2:20622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20622)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_83f5b2991594798d).

  <a id="reading-method-capi_83f5b2991594798d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L23940)

  **Форма вызова [`netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L23940):**

  ```lm2
  net.lwip\netif_set_up(input_netif)
  ```

  **Реализация C:** [netif.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-873)

  Источник: [netif.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-474) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_21727c4f53e30489).

  <a id="reading-method-capi_21727c4f53e30489"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L20807)

  **Форма вызова [`netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L20807):**

  ```lm2
  net.lwip\netifapi_netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
  ```

  Источник: [netifapi.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-71) · [LMX adapter: net.lm2:20792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20792)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_edd96b6887cb2dd3).

  <a id="reading-method-capi_edd96b6887cb2dd3"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L20645)

  **Форма вызова [`netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L20645):**

  ```lm2
  net.lwip\netifapi_netif_common(input_netif input_voidfunc input_errtfunc)
  ```

  Источник: [netifapi.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-82) · [LMX adapter: net.lm2:20634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20634)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_613a2e0e994f9dfb).

  <a id="reading-method-capi_613a2e0e994f9dfb"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L22938)

  **Форма вызова [`netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L22938):**

  ```lm2
  net.lwip\netifapi_netif_index_to_name(input_index input_name)
  ```

  Источник: [netifapi.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-87) · [LMX adapter: net.lm2:22931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22931) · [netifapi.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-88) · [LMX adapter: net.lm2:22931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22931)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cd9b1fd312e9f766).

  <a id="reading-method-capi_cd9b1fd312e9f766"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L19112)

  **Форма вызова [`netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L19112):**

  ```lm2
  net.lwip\netifapi_netif_name_to_index(input_name input_index)
  ```

  Источник: [netifapi.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-85) · [LMX adapter: net.lm2:19105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19105) · [netifapi.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-86) · [LMX adapter: net.lm2:19105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19105)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d0a145bd2ffb61d9).

  <a id="reading-method-capi_d0a145bd2ffb61d9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22097)

  **Форма вызова [`raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22097):**

  ```lm2
  net.lwip\raw_bind_netif(input_pcb input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_disconnect()

  </details>

  **Реализация C:** [raw.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-253)

  Источник: [raw.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-240) · [raw.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-108) · [LMX adapter: net.lm2:22091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22091)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_829cc4a62fcccfc0).

  <a id="reading-method-capi_829cc4a62fcccfc0"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22291)

  **Форма вызова [`tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22291):**

  ```lm2
  net.lwip\tcp_bind_netif(input_pcb input_netif)
  ```

  **Реализация C:** [tcp.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-764)

  Источник: [tcp.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-753) · [tcp.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-460) · [LMX adapter: net.lm2:22285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22285)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9542d41d1d963855).

  <a id="reading-method-capi_9542d41d1d963855"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22463)

  **Форма вызова [`udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L22463):**

  ```lm2
  net.lwip\udp_bind_netif(input_pcb input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: udp_disconnect()

  </details>

  **Реализация C:** [udp.c:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1049)

  Источник: [udp.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1036) · [udp.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-124) · [LMX adapter: net.lm2:22457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22457)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_18413ef7ead8d318).

  <a id="reading-method-capi_18413ef7ead8d318"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

### Группы multicast

Вступление в группу и выход из неё меняют набор групповых сообщений, принимаемых интерфейсом.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | Интерфейс участия в multicast задаётся объектом либо локальным IPv4/IPv6-адресом. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr — multicast-группа. Input получает пакет p с интерфейсом inp; dest — адрес назначения IGMP-пакета. |
| `igmp`, `name` | Stats_display_igmp печатает счётчики igmp с заданной подписью name. |

- [`net.igmp_init`](../../docs/core_catalog/bindings/net.lm2#L23167)

  Прототипы

  **Форма вызова [`igmp_init`](../../docs/core_catalog/bindings/net.lm2#L23167):**

  ```lm2
  net.lwip\igmp_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализируйте модуль IGMP.

  </details>

  **Реализация C:** [igmp.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-114)

  Источник: [igmp.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-110) · [igmp.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-89) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_28edd3dfacc9e0c6).

  <a id="reading-method-capi_28edd3dfacc9e0c6"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_input`](../../docs/core_catalog/bindings/net.lm2#L21719)

  Вызывается из ip_input(), если получен новый packet IGMP.

  **Форма вызова [`igmp_input`](../../docs/core_catalog/bindings/net.lm2#L21719):**

  ```lm2
  net.lwip\igmp_input(input_p input_inp input_dest)
  ```

  **Реализация C:** [igmp.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-323)

  Источник: [igmp.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-315) · [igmp.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-95) · [LMX adapter: net.lm2:21710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21710)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b2ae3fa1da364186).

  <a id="reading-method-capi_b2ae3fa1da364186"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L23379)

  **Результат:** ERR_OK, если группа была присоединена к сети, err_t в противном случае.

  **Форма вызова [`igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L23379):**

  ```lm2
  net.lwip\igmp_joingroup(input_ifaddr input_groupaddr)
  ```

  **Реализация C:** [igmp.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-449)

  Источник: [igmp.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-440) · [igmp.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-96) · [LMX adapter: net.lm2:23372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23372)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_68f997ba96dc24b0).

  <a id="reading-method-capi_68f997ba96dc24b0"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L20699)

  **Результат:** ERR_OK, если группа была присоединена по сети, err_t в противном случае.

  **Форма вызова [`igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L20699):**

  ```lm2
  net.lwip\igmp_joingroup_netif(input_netif input_groupaddr)
  ```

  **Реализация C:** [igmp.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-485)

  Источник: [igmp.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-476) · [igmp.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-97) · [LMX adapter: net.lm2:20691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20691)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_063946f401726412).

  <a id="reading-method-capi_063946f401726412"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L23386)

  **Результат:** ERR_OK, если группа осталась в сети, err_t в противном случае.

  **Форма вызова [`igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L23386):**

  ```lm2
  net.lwip\igmp_leavegroup(input_ifaddr input_groupaddr)
  ```

  **Реализация C:** [igmp.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-546)

  Источник: [igmp.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-537) · [igmp.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-98) · [LMX adapter: net.lm2:23372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23372)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1c5b0b76a00cc19a).

  <a id="reading-method-capi_1c5b0b76a00cc19a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L20706)

  **Результат:** ERR_OK, если группа осталась в нетифе, err_t в противном случае.

  **Форма вызова [`igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L20706):**

  ```lm2
  net.lwip\igmp_leavegroup_netif(input_netif input_groupaddr)
  ```

  **Реализация C:** [igmp.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-581)

  Источник: [igmp.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-572) · [igmp.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-99) · [LMX adapter: net.lm2:20691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20691)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8ad03bc7770b955a).

  <a id="reading-method-capi_8ad03bc7770b955a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L20675)

  Найдите группу в списке групп igmp netif.

  **Результат:** структура igmp_group*, если группа найдена, NULL, если группа не найдена.

  **Форма вызова [`igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L20675):**

  ```lm2
  net.lwip\igmp_lookfor_group(input_ifp input_addr)
  ```

  <a id="worked-capi_54f1c6edf2a1cf79"></a>
  **Пример на LMX · `igmp_lookfor_group`**

  Сохраним адрес, возвращённый `igmp_lookfor_group`, и проверим его перед обращением к данным.

  ```lm2
  address :@net.lwip\struct_igmp_group net.lwip\igmp_lookfor_group(ifp addr)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [igmp.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-218)

  Источник: [igmp.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-209) · [igmp.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-94) · [LMX adapter: net.lm2:20666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20666)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_54f1c6edf2a1cf79).

  <a id="reading-method-capi_54f1c6edf2a1cf79"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L23884)

  Сообщить о членстве в IGMP для этого интерфейса

  **Форма вызова [`igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L23884):**

  ```lm2
  net.lwip\igmp_report_groups(input_netif)
  ```

  **Реализация C:** [igmp.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-192)

  Источник: [igmp.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-186) · [igmp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-93) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_089bfc5f1e0f49b2).

  <a id="reading-method-capi_089bfc5f1e0f49b2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_start`](../../docs/core_catalog/bindings/net.lm2#L23784)

  Запустить обработку IGMP на интерфейсе.

  **Форма вызова [`igmp_start`](../../docs/core_catalog/bindings/net.lm2#L23784):**

  ```lm2
  net.lwip\igmp_start(input_netif)
  ```

  **Реализация C:** [igmp.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-128)

  Источник: [igmp.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-122) · [igmp.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-91) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bc87f0e253f3b8aa).

  <a id="reading-method-capi_bc87f0e253f3b8aa"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L23790)

  Остановить обработку IGMP на интерфейсе.

  **Форма вызова [`igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L23790):**

  ```lm2
  net.lwip\igmp_stop(input_netif)
  ```

  **Реализация C:** [igmp.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-160)

  Источник: [igmp.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-154) · [igmp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-92) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f602e99b05a8741b).

  <a id="reading-method-capi_f602e99b05a8741b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L23174)

  function таймера igmp (как для NO_SYS=1 , так и для =0) должна вызываться каждые миллисекунды IGMP_TMR_INTERVAL (по умолчанию 100 мс).

  **Форма вызова [`igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L23174):**

  ```lm2
  net.lwip\igmp_tmr()
  ```

  **Реализация C:** [igmp.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-641)

  Источник: [igmp.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-636) · [igmp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-100) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d92ef356058a4a25).

  <a id="reading-method-capi_d92ef356058a4a25"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_input`](../../docs/core_catalog/bindings/net.lm2#L21665)

  Обработать входное сообщение MLD. Вызывается icmp6_input.

  **Форма вызова [`mld6_input`](../../docs/core_catalog/bindings/net.lm2#L21665):**

  ```lm2
  net.lwip\mld6_input(input_p input_inp)
  ```

  **Реализация C:** [mld6.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-227)

  Источник: [mld6.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-220) · [mld6.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-79) · [LMX adapter: net.lm2:21644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21644)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_33f510e43b8bd59b).

  <a id="reading-method-capi_33f510e43b8bd59b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L23471)

  **Результат:** ERR_OK, если группа была присоединена к сети, err_t в противном случае.

  **Форма вызова [`mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L23471):**

  ```lm2
  net.lwip\mld6_joingroup(input_srcaddr input_groupaddr)
  ```

  **Реализация C:** [mld6.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-315)

  Источник: [mld6.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-299) · [mld6.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-80) · [LMX adapter: net.lm2:23463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23463)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_25a4cb7da8e8634f).

  <a id="reading-method-capi_25a4cb7da8e8634f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L20909)

  **Результат:** ERR_OK, если группа была присоединена по сети, err_t в противном случае.

  **Форма вызова [`mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L20909):**

  ```lm2
  net.lwip\mld6_joingroup_netif(input_netif input_groupaddr)
  ```

  **Реализация C:** [mld6.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-347)

  Источник: [mld6.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-337) · [mld6.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-81) · [LMX adapter: net.lm2:20901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20901)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3f07cbc5eea1ae07).

  <a id="reading-method-capi_3f07cbc5eea1ae07"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L23479)

  **Результат:** ERR_OK, если группа осталась в сети, err_t в противном случае.

  **Форма вызова [`mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L23479):**

  ```lm2
  net.lwip\mld6_leavegroup(input_srcaddr input_groupaddr)
  ```

  **Реализация C:** [mld6.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-404)

  Источник: [mld6.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-391) · [mld6.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-82) · [LMX adapter: net.lm2:23463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23463)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2e7a79f70ca23a16).

  <a id="reading-method-capi_2e7a79f70ca23a16"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L20916)

  **Результат:** ERR_OK, если группа осталась в нетифе, err_t в противном случае.

  **Форма вызова [`mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L20916):**

  ```lm2
  net.lwip\mld6_leavegroup_netif(input_netif input_groupaddr)
  ```

  **Реализация C:** [mld6.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-437)

  Источник: [mld6.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-427) · [mld6.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-83) · [LMX adapter: net.lm2:20901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20901)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d8fc0866c21dde92).

  <a id="reading-method-capi_d8fc0866c21dde92"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L20885)

  Найдите группу, к которой присоединились в нетифе.

  **Результат:** структура mld_group*, если группа найдена, NULL, если группа не найдена.

  **Форма вызова [`mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L20885):**

  ```lm2
  net.lwip\mld6_lookfor_group(input_ifp input_addr)
  ```

  **Реализация C:** [mld6.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-144)

  Источник: [mld6.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-135) · [mld6.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-78) · [LMX adapter: net.lm2:20876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20876)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cae7d0d9a52cc2b7).

  <a id="reading-method-capi_cae7d0d9a52cc2b7"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L23890)

  Сообщить о членстве в MLD для этого интерфейса

  **Форма вызова [`mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L23890):**

  ```lm2
  net.lwip\mld6_report_groups(input_netif)
  ```

  **Реализация C:** [mld6.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-125)

  Источник: [mld6.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-119) · [mld6.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-76) · [LMX adapter: net.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ba9da664485343fd).

  <a id="reading-method-capi_ba9da664485343fd"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L23796)

  Остановить обработку MLD на интерфейсе.

  **Форма вызова [`mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L23796):**

  ```lm2
  net.lwip\mld6_stop(input_netif)
  ```

  **Реализация C:** [mld6.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-96)

  Источник: [mld6.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-90) · [mld6.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-75) · [LMX adapter: net.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f7fe6660942bc19f).

  <a id="reading-method-capi_f7fe6660942bc19f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23225)

  Периодический таймер для обработки MLD. Должен вызываться каждые MLD6_TMR_INTERVAL миллисекунды (100).

  **Форма вызова [`mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L23225):**

  ```lm2
  net.lwip\mld6_tmr()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда срок действия member, задерживающего членство, истекает, отправляется отчет о членстве.

  </details>

  **Реализация C:** [mld6.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-496)

  Источник: [mld6.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-489) · [mld6.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-77) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_960fc2472e5436cd).

  <a id="reading-method-capi_960fc2472e5436cd"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L22152)

  **Форма вызова [`stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L22152):**

  ```lm2
  net.lwip\stats_display_igmp(input_igmp input_name)
  ```

  **Реализация C:** [stats.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-83)

  Источник: [stats.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-477) · [LMX adapter: net.lm2:22146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22146)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_60e5e7a3b4cfb1e8).

  <a id="reading-method-capi_60e5e7a3b4cfb1e8"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
