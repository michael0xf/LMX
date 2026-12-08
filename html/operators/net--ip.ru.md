# IP, ICMP и пакеты

IP, ICMP и пакеты — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

IP передаёт отдельные пакеты; ICMP сообщает о сетевых ошибках и служебных событиях. Буферы pbuf удерживают содержимое пакета, в том числе цепочкой частей. При передаче между обработчиками сохраняют правила владения буфером.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L3604) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18800) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L8214) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-ip"></a>
## IP, ICMP и пакеты

### Обработка IP-пакетов

Входная обработка, выбор маршрута и выход связывают пакет с подходящим интерфейсом.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `inp`, `netif`, `dest`, `src` | P содержит IP-пакет. Input получает интерфейс inp; output/frag выбирает netif и адрес назначения dest. Src задаёт адрес отправителя. |
| `ttl`, `tos`, `proto`, `hl`, `tc`, `nexth` | Поля IP-заголовка: ttl/hl — предел переходов, tos/tc — класс трафика, proto/nexth — следующий протокол. |
| `ip_options`, `optlen`, `netif_hint`, `value` | Ip_options содержит IPv4 options длиной optlen байтов. Netif_hint передаёт подсказку маршрутизации. Value задаёт значение IPv6 Router Alert. |
| `allocator`, `ip_type`, `type` | Allocator задаёт создание слоёв ALTCP; ip_type/type выбирает IPv4, IPv6 либо оба семейства. |

- [`net\altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L20186)

  **Результат:** новый altcp_pcb или NULL при ошибке

  **Форма вызова [`altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L20186):**

  ```lm2
  net\lwip\altcp_new_ip_type(input_allocator input_ip_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [altcp.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-189)

  Источник: [altcp.c:179](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp.c#L179) · [altcp.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_96829722bed9bbcf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: altcp_new_ip_type](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L94)

- [`net\altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25620)

  **Форма вызова [`altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25620):**

  ```lm2
  net\lwip\altcp_tcp_new_ip_type(input_ip_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [altcp_tcp.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-195)

  Источник: [altcp_tcp.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_49cb346d6be17ac1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24734)

  Распечатайте заголовок IP с помощью LWIP_DEBUGF.

  **Форма вызова [`ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24734):**

  ```lm2
  net\lwip\ip4_debug_print(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1137)

  Источник: [ip4.c:1133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1133) · [ip4.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_db738985f2d4f373).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L22277)

  Фрагментируйте датаграмму IP, если она слишком велика для netif.

  **Результат:** ERR_OK в случае успешной отправки, err_t в противном случае.

  **Форма вызова [`ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L22277):**

  ```lm2
  net\lwip\ip4_frag(input_p input_netif input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4_frag.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-742)

  Источник: [ip4_frag.c:729](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L729) · [ip4_frag.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e46bbe349bd69fea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_input`](../../docs/core_catalog/bindings/net.lm2#L22154)

  Эта function вызывается драйвером устройства сетевого интерфейса при получении packet IP. function выполняет базовые проверки заголовка IP, такие как размер packet, по крайней мере, превышающий размер заголовка и т. д. Если packet предназначался не для нас, packet пересылается (с использованием ip_forward). Контрольная сумма IP всегда проверяется.

  **Результат:** ERR_OK, если packet был обработан (может вернуть ERR_*, если он не был обработан, но в настоящее время всегда возвращает ERR_OK)

  **Форма вызова [`ip4_input`](../../docs/core_catalog/bindings/net.lm2#L22154):**

  ```lm2
  net\lwip\ip4_input(input_p input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-460)

  Источник: [ip4.c:445](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L445) · [ip4.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_be0731e205be0833).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21995)

  Простой интерфейс к ip_output_if. Он находит исходящий сетевой интерфейс и вызывает ip_output_if для выполнения фактической работы.

  **Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

  **Форма вызова [`ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21995):**

  ```lm2
  net\lwip\ip4_output(input_p input_src input_dest input_ttl input_tos input_proto)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1072)

  Источник: [ip4.c:1054](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1054) · [ip4.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c38e663f33522f55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21970)

  Подобен ip_output, но принимает pointer addr_hint, который передается в netif->addr_hint перед вызовом ip_output_if.

  **Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

  **Форма вызова [`ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21970):**

  ```lm2
  net\lwip\ip4_output_hinted(input_p input_src input_dest input_ttl input_tos input_proto input_netif_hint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1109)

  Источник: [ip4.c:1090](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1090) · [ip4.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_317a2ab6699536d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21890)

  Отправляет packet IP на сетевой интерфейс. Эта function создает заголовок IP и вычисляет контрольную сумму заголовка IP. Если исходный адрес IP равен NULL, то в качестве исходного адреса заполняется адрес IP исходящего сетевого интерфейса. Если адресом назначения IP является LWIP_IP_HDRINCL, предполагается, что p уже включает заголовок IP, и p->payload указывает на него вместо данных.

  **Результат:** ERR_OK, если packet был отправлен OK
  ERR_BUF if p недостаточно места для IP/LINK headers возвращает ошибки, возвращаемые netif->output

  **Форма вызова [`ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21890):**

  ```lm2
  net\lwip\ip4_output_if(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-821)

  Источник: [ip4.c:795](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L795) · [ip4.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8551d02f3f812191).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21929)

  То же, что ip_output_if(), но с возможностью включения опций IP:

  **Форма вызова [`ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21929):**

  ```lm2
  net\lwip\ip4_output_if_opt(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-836)

  Источник: [ip4.c:829](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L829) · [ip4.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d266a91bb1b358f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21943)

  То же, что и ip_output_if_opt(), но адрес 'src' не заменяется адресом netif, если это 'any'.

  **Форма вызова [`ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21943):**

  ```lm2
  net\lwip\ip4_output_if_opt_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-874)

  Источник: [ip4.c:869](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L869) · [ip4.h:86](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_000111d1f01c4315).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21902)

  То же, что и ip_output_if(), но адрес 'src' не заменяется адресом netif, если это 'any'.

  **Форма вызова [`ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21902):**

  ```lm2
  net\lwip\ip4_output_if_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-861)

  Источник: [ip4.c:856](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L856) · [ip4.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_390703fed9889b96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L24679)

  Собирает входящие фрагменты IP в datagram IP.

  **Результат:** NULL, если сборка неполная, ? иначе

  **Форма вызова [`ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L24679):**

  ```lm2
  net\lwip\ip4_reass(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip4_frag.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-505)

  Источник: [ip4_frag.c:498](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L498) · [ip4_frag.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_469e5363547d7fd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24740)

  Распечатайте заголовок IPv6, используя LWIP_DEBUGF.

  **Форма вызова [`ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24740):**

  ```lm2
  net\lwip\ip6_debug_print(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1454)

  Источник: [ip6.c:1450](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1450) · [ip6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_aba3b774e28f0bb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L22293)

  Фрагментируйте датаграмму IPv6, если она слишком велика для netif или пути MTU.

  **Результат:** ERR_OK в случае успешной отправки, err_t в противном случае.

  **Форма вызова [`ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L22293):**

  ```lm2
  net\lwip\ip6_frag(input_p input_netif input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6_frag.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-736)

  Источник: [ip6_frag.c:723](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_frag.c#L723) · [ip6_frag.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8cd9e199051e4723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_input`](../../docs/core_catalog/bindings/net.lm2#L22165)

  Эта function вызывается драйвером устройства сетевого интерфейса при получении packet IPv6. function выполняет базовые проверки заголовка IP, такие как размер packet, по крайней мере превышающий размер заголовка и т. д. Если packet предназначался не для нас, packet пересылается (с использованием ip6_forward).

  **Результат:** ERR_OK, если packet был обработан (может вернуть ERR_*, если он не был обработан, но в настоящее время всегда возвращает ERR_OK)

  **Форма вызова [`ip6_input`](../../docs/core_catalog/bindings/net.lm2#L22165):**

  ```lm2
  net\lwip\ip6_input(input_p input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-509)

  Источник: [ip6.c:494](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L494) · [ip6.h:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fd1ca293dde9fbe9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22590)

  Добавьте заголовок параметров шаг за шагом с опцией оповещения маршрутизатора и дополнением.

  **Результат:** ERR_OK, если был добавлен пошаговый заголовок, ERR_* в противном случае.

  **Форма вызова [`ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22590):**

  ```lm2
  net\lwip\ip6_options_add_hbh_ra(input_p input_nexth input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1406)

  Источник: [ip6.c:1395](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1395) · [ip6.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c92bbe67cd0c77ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output`](../../docs/core_catalog/bindings/net.lm2#L22090)

  Простой интерфейс к ip6_output_if. Он находит исходящий сетевой интерфейс и вызывает ip6_output_if для выполнения фактической работы.

  **Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

  **Форма вызова [`ip6_output`](../../docs/core_catalog/bindings/net.lm2#L22090):**

  ```lm2
  net\lwip\ip6_output(input_p input_src input_dest input_hl input_tc input_nexth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1292)

  Источник: [ip6.c:1273](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1273) · [ip6.h:63](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0593b55f40901873).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L22022)

  Подобен ip6_output, но принимает pointer addr_hint, который передается в netif->addr_hint перед вызовом ip6_output_if.

  **Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

  **Форма вызова [`ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L22022):**

  ```lm2
  net\lwip\ip6_output_hinted(input_p input_src input_dest input_hl input_tc input_nexth input_netif_hint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1351)

  Источник: [ip6.c:1331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1331) · [ip6.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d457ca01e73ccf10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L22053)

  Отправляет packet IPv6 на сетевой интерфейс. Эта function создает заголовок IPv6. Если исходный IPv6-адрес — NULL, в качестве источника используется IPv6-адрес "ANY" (обычно во время запуска сети). Если исходный IPv6-адрес IP6_ADDR_ANY, в качестве исходного адреса заполняется наиболее подходящий IPv6-адрес исходящего сетевого интерфейса. Если IPv6-адрес назначения — LWIP_IP_HDRINCL, предполагается, что p уже включает заголовок IPv6, и p->payload указывает на него вместо данных.

  **Результат:** ERR_OK, если packet был отправлен OK
  ERR_BUF if p недостаточно места для заголовков IPv6/LINK, возвращает ошибки, возвращаемые netif->output_ip6

  **Форма вызова [`ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L22053):**

  ```lm2
  net\lwip\ip6_output_if(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1150)

  Источник: [ip6.c:1123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1123) · [ip6.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1c9e7fb201a0de14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L22065)

  То же, что и ip6_output_if(), но адрес 'src' не заменяется адресом netif, если это 'any'.

  **Форма вызова [`ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L22065):**

  ```lm2
  net\lwip\ip6_output_if_src(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1174)

  Источник: [ip6.c:1169](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1169) · [ip6.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_82120e17a4ac46d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L24686)

  Собирает входящие фрагменты IPv6 в datagram IPv6.

  **Результат:** NULL, если сборка не завершена, pbuf указывает на заголовок IPv6, если сборка завершена.

  **Форма вызова [`ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L24686):**

  ```lm2
  net\lwip\ip6_reass(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip6_frag.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-274)

  Источник: [ip6_frag.c:266](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_frag.c#L266) · [ip6_frag.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9cff27c3aeb9afe2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23832)

  **Форма вызова [`ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23832):**

  ```lm2
  net\lwip\ip6_reass_tmr()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [ip6_frag.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-113)

  Источник: [ip6_frag.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3fe6644bf6f03c60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_input`](../../docs/core_catalog/bindings/net.lm2#L22171)

  **Форма вызова [`ip_input`](../../docs/core_catalog/bindings/net.lm2#L22171):**

  ```lm2
  net\lwip\ip_input(input_p input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ip.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-154)

  Источник: [ip.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_45f60131d2b8f63d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23837)

  **Форма вызова [`ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23837):**

  ```lm2
  net\lwip\ip_reass_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ip4_frag.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e72cdd4c95e04778).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23843)

  Соберите базовую function таймера для NO_SYS == 0  и 1 (!).

  **Форма вызова [`ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23843):**

  ```lm2
  net\lwip\ip_reass_tmr()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [ip4_frag.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-128)

  Источник: [ip4_frag.c:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L121) · [ip4_frag.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_08cd8ecac67f1ac8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25652)

  **Форма вызова [`raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25652):**

  ```lm2
  net\lwip\raw_new_ip_type(input_type input_proto)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [raw.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-636)

  Источник: [raw.c:620](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L620) · [raw.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c8802426da16a2ec).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25663)

  **Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

  **Форма вызова [`tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25663):**

  ```lm2
  net\lwip\tcp_new_ip_type(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tcp.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1971)

  Источник: [tcp.c:1958](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1958) · [tcp.h:412](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9536ed613bcc31d2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25674)

  **Результат:** UDP PCB , который был создан. NULL, если не удалось выделить structure данных PCB.

  **Форма вызова [`udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25674):**

  ```lm2
  net\lwip\udp_new_ip_type(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [udp.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1265)

  Источник: [udp.c:1249](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1249) · [udp.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f7d722e3de73a1e6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Буферы пакетов

Буфер может содержать один блок или цепочку частей; операции меняют длину, заголовок и владение этими частями.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `packet`, `buf`, `p_to`, `p_from`, `head`, `tail`, `in`, `rest` | P/packet/buf — обрабатываемый пакет; copy читает p_from и пишет p_to. Head/tail задают соединяемые цепочки; split_64k возвращает остаток через rest. |
| `client`, `server`, `client_index`, `conn`, `new_buf`, `was_sent_reliably` | Client/server и client_index выбирают очередь Cute Net. Pop_packet возвращает packet, size и was_sent_reliably. Netconn recv возвращает принятую цепочку через new_buf. |
| `data`, `payload`, `payload_mem`, `dataptr`, `buffer`, `s2`, `mem`, `substr` | Create/reference читает или связывает входные данные. Take/fill_chksum копирует dataptr в pbuf; copy_partial пишет в dataptr. Get_contiguous использует buffer, если участок не непрерывен. S2/mem/substr — образец поиска/сравнения; put_at записывает байт data. |
| `size`, `dataLength`, `length`, `payload_mem_len`, `len`, `offset`, `copy_len`, `start_offset`, `bufsize`, `n`, `mem_len`, `in_offset`, `out_offset` | Размеры и смещения измеряются в байтах. В pop_packet size — выходная длина. Skip получает смещение in_offset во всей цепочке и возвращает out_offset внутри найденного pbuf. |
| `l`, `layer`, `type`, `flags`, `apiflags`, `mtu` | L/layer резервирует место под заголовки протокола; type/flags выбирает хранение пакета. Apiflags задаёт режим netconn recv; mtu — допустимый размер IP-пакета для ICMPv6 Too Big. |
| `chksum` | Fill_chksum обновляет переданную контрольную сумму одновременно с копированием. |

- [`net\cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3885)

  **Форма вызова [`cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3885):**

  ```lm2
  net\cute_net\cn_client_free_packet(input_client input_packet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_net.h:9030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9030)

  Источник: [cute_net.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_86b66e8032b77b4d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4179)

  **Форма вызова [`cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4179):**

  ```lm2
  net\cute_net\cn_client_get_packet_loss_estimate(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_net.h:9074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9074)

  Источник: [cute_net.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_35b2ed3e009c996c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3903)

  Возвращает packet с сервера, если он доступен. Вы должны освободить этот packet, когда закончите, позвонив по `cn_client_free_packet`.

  **Форма вызова [`cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3903):**

  ```lm2
  net\cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_net.h:9015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9015)

  Источник: [cute_net.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L365) · [cute_net.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_15e1535b21b03be7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4068)

  **Форма вызова [`cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4068):**

  ```lm2
  net\cute_net\cn_server_free_packet(input_server input_client_index input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_net.h:9276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9276)

  Источник: [cute_net.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_a3b96de2a6b48baf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4025)

  **Форма вызова [`cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4025):**

  ```lm2
  net\cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_net.h:9316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9316)

  Источник: [cute_net.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_bd9073eaade9ba85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8746)

  Создает packet, который может быть отправлен партнеру.

  **Результат:** packet в случае успеха, NULL в случае неудачи

  **Форма вызова [`enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8746):**

  ```lm2
  net\enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [packet.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-20)

  Источник: [packet.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L13) · [enet.h:562](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_fb15a872bee1a47c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_packet_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)

- [`net\enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9308)

  Уничтожает packet и освобождает его данные.

  **Форма вызова [`enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9308):**

  ```lm2
  net\enet\enet_packet_destroy(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [packet.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-57)

  Источник: [packet.c:53](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L53) · [enet.h:563](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_bc4f91bd7cb1a65d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_packet_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)

- [`net\enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8888)

  Пытается изменить размер данных в packet до длины, указанной в parameter dataLength.

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8888):**

  ```lm2
  net\enet\enet_packet_resize(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [packet.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-77)

  Источник: [packet.c:70](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L70) · [enet.h:564](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f5b2ccadcaf39144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_packet_resize](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)

- [`net\icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22446)

  Отправьте packet icmpv6 «слишком большой».

  **Форма вызова [`icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22446):**

  ```lm2
  net\lwip\icmp6_packet_too_big(input_p input_mtu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [icmp6.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-236)

  Источник: [icmp6.c:225](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L225) · [icmp6.h:58](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6acc2670d11c5589).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20984)

  **Форма вызова [`netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20984):**

  ```lm2
  net\lwip\netconn_recv_tcp_pbuf(input_conn input_new_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:337](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4f6ff7b02de6fbe5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20998)

  **Форма вызова [`netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20998):**

  ```lm2
  net\lwip\netconn_recv_tcp_pbuf_flags(input_conn input_new_buf input_apiflags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:338](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_45187cd402e08852).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20062)

  Инициализирует модуль pbuf. На данный момент этот вызов пуст, но может стать пустым в будущем.

  **Результат:** выделенный pbuf. Если выделено несколько pbuf, это первый pbuf в цепочке pbuf.

  **Форма вызова [`pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20062):**

  ```lm2
  net\lwip\pbuf_alloc(input_l input_length input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-226)

  Источник: [pbuf.c:193](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L193) · [pbuf.h:272](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d27c9a6134b27af4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_alloc](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L275)

- [`net\pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L20153)

  **Результат:** выделенный pbuf.

  **Форма вызова [`pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L20153):**

  ```lm2
  net\lwip\pbuf_alloc_reference(input_payload input_length input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-329)

  Источник: [pbuf.c:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L304) · [pbuf.h:276](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f608665e3e9667c2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_alloc_reference](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L276)

- [`net\pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L20086)

  **Форма вызова [`pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L20086):**

  ```lm2
  net\lwip\pbuf_alloced_custom(input_l input_length input_type input_p input_payload_mem input_payload_mem_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-365)

  Источник: [pbuf.c:347](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L347) · [pbuf.h:278](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_57e08556a47fae8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_alloced_custom](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L278)

- [`net\pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L24662)

  **Форма вызова [`pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L24662):**

  ```lm2
  net\lwip\pbuf_cat(input_head input_tail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-857)

  Источник: [pbuf.h:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9a0600b62305ce72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_cat](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L295)

- [`net\pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24668)

  **Форма вызова [`pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24668):**

  ```lm2
  net\lwip\pbuf_chain(input_head input_tail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-900)

  Источник: [pbuf.c:882](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L882) · [pbuf.h:296](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c6538354f7bb674f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_chain](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L296)

- [`net\pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L24212)

  Подсчитать количество pbuf в цепочке

  **Результат:** количество pbuf в цепочке

  **Форма вызова [`pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L24212):**

  ```lm2
  net\lwip\pbuf_clen(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-813)

  Источник: [pbuf.c:806](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L806) · [pbuf.h:294](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5e9b6def63c2017b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_clen](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L294)

- [`net\pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L20038)

  **Результат:** новый pbuf или NULL, если выделение не удалось

  **Форма вызова [`pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L20038):**

  ```lm2
  net\lwip\pbuf_clone(input_l input_type input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1346)

  Источник: [pbuf.c:1333](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1333) · [pbuf.h:306](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f5eb6af44d0edd77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_clone](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L306)

- [`net\pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21860)

  **Результат:** новый одиночный pbuf (p->следующий — NULL) или старый pbuf, если выделение не удалось

  **Форма вызова [`pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21860):**

  ```lm2
  net\lwip\pbuf_coalesce(input_p input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1318)

  Источник: [pbuf.c:1304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1304) · [pbuf.h:305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2a5185e81d1af10d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_coalesce](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L305)

- [`net\pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L22104)

  **Результат:** ERR_OK, если pbuf был скопирован. ERR_ARG, если один из pbufs — NULL или p_to недостаточно велик, чтобы вместить p_from
  ERR_VAL , если какой-либо из pbufs является частью queue.

  **Форма вызова [`pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L22104):**

  ```lm2
  net\lwip\pbuf_copy(input_p_to input_p_from)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-962)

  Источник: [pbuf.c:947](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L947) · [pbuf.h:298](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5a8e5eaaa2b90886).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_copy](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L298)

- [`net\pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L20376)

  **Результат:** количество скопированных byte или 0 в случае сбоя

  **Форма вызова [`pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L20376):**

  ```lm2
  net\lwip\pbuf_copy_partial(input_p input_dataptr input_len input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1061)

  Источник: [pbuf.c:1048](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1048) · [pbuf.h:300](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fc3d521819fc1b48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_copy_partial](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L300)

- [`net\pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L22122)

  **Результат:** ERR_OK, если были скопированы byte copy_len. ERR_ARG, если один из pbufs — NULL или p_from короче, чем copy_len, или p_to недостаточно велик, чтобы хранить copy_len по offset. ERR_VAL, если какой-либо из pbufs является частью queue.

  **Форма вызова [`pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L22122):**

  ```lm2
  net\lwip\pbuf_copy_partial_pbuf(input_p_to input_p_from input_copy_len input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-989)

  Источник: [pbuf.c:971](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L971) · [pbuf.h:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_853cd65c1eacffcb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_copy_partial_pbuf](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L299)

- [`net\pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24693)

  Отключает первый pbuf от последующих pbuf в цепочке.

  **Результат:** остаток цепочки pbuf или NULL, если он был освобожден.

  **Форма вызова [`pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24693):**

  ```lm2
  net\lwip\pbuf_dechain(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-917)

  Источник: [pbuf.c:908](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L908) · [pbuf.h:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_38cb854d2ed0a991).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_dechain](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L297)

- [`net\pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L22405)

  Копирует данные в один pbuf (*не* в queue pbuf!) и обновляет контрольную сумму во время копирования.

  **Результат:** ERR_OK в случае успеха, еще одна ошибка, если данные не помещаются в (первый) pbuf (queue pbuf нет!)

  **Форма вызова [`pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L22405):**

  ```lm2
  net\lwip\pbuf_fill_chksum(input_p input_start_offset input_dataptr input_len input_chksum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1374)

  Источник: [pbuf.c:1361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1361) · [pbuf.h:308](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_175eba5d46b20ad3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_fill_chksum](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L308)

- [`net\pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24725)

  примеры:

  **Результат:** количество pbuf, которые были освобождены от головы цепочки.

  **Форма вызова [`pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24725):**

  ```lm2
  net\lwip\pbuf_free(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-729)

  Источник: [pbuf.c:695](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L695) · [pbuf.h:293](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79485116dcb034a4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_free](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L293)

- [`net\pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24703)

  освободить pbufs или memory heap из другого context без блокировки

  **Форма вызова [`pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24703):**

  ```lm2
  net\lwip\pbuf_free_callback(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L95) · [tcpip.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4b79651837d41363).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23918)

  Попытайтесь освободить часть memory из находящихся в очереди сегментов TCP, находящихся в очереди, если у нас закончились pbufs пула. Лучше отдать приоритет новым packet, если они заканчиваются.

  **Форма вызова [`pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23918):**

  ```lm2
  net\lwip\pbuf_free_ooseq()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [pbuf.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-128)

  Источник: [pbuf.c:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L116) · [pbuf.h:259](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_74e0b0da2544998e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_free_ooseq](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L259)

- [`net\pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L20401)

  **Результат:** byte по offset в p OR ZERO IF 'offset' >= p->tot_len

  **Форма вызова [`pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L20401):**

  ```lm2
  net\lwip\pbuf_get_at(input_p input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1411)

  Источник: [pbuf.c:1401](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1401) · [pbuf.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f63d56856f0c5228).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_get_at](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L315)

- [`net\pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L20358)

  **Результат:** - pointer на payload pbuf, если она уже непрерывна (копия не требуется)
  — pointer на 'buffer', если данные не были смежными и их нужно было скопировать
  - NULL при ошибке

  **Форма вызова [`pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L20358):**

  ```lm2
  net\lwip\pbuf_get_contiguous(input_p input_buffer input_bufsize input_len input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1111)

  Источник: [pbuf.c:1093](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1093) · [pbuf.h:301](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7e6686b96054e8a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_get_contiguous](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L301)

- [`net\pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L20418)

  **Результат:** ноль, если равно, и ненулевое в противном случае (0xffff, если p слишком короткое, diffoffset+1 в противном случае)

  **Форма вызова [`pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L20418):**

  ```lm2
  net\lwip\pbuf_memcmp(input_p input_offset input_s2 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1474)

  Источник: [pbuf.c:1462](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1462) · [pbuf.h:318](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1b399559c72437f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_memcmp](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L318)

- [`net\pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L20336)

  **Результат:** 0xFFFF, если substr не найден в p или index, где он был найден

  **Форма вызова [`pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L20336):**

  ```lm2
  net\lwip\pbuf_memfind(input_p input_mem input_mem_len input_start_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1516)

  Источник: [pbuf.c:1503](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1503) · [pbuf.h:319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8966f2ef2ab887fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_memfind](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L319)

- [`net\pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L22433)

  **Форма вызова [`pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L22433):**

  ```lm2
  net\lwip\pbuf_put_at(input_p input_offset input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1451)

  Источник: [pbuf.c:1441](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1441) · [pbuf.h:317](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_25cc017e790a1539).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_put_at](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L317)

- [`net\pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L22371)

  **Форма вызова [`pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L22371):**

  ```lm2
  net\lwip\pbuf_realloc(input_p input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-404)

  Источник: [pbuf.c:387](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L387) · [pbuf.h:282](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_302077756eac27ea).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_realloc](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L282)

- [`net\pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24745)

  **Форма вызова [`pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24745):**

  ```lm2
  net\lwip\pbuf_ref(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-833)

  Источник: [pbuf.c:825](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L825) · [pbuf.h:292](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_478c20fa9a67a479).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_ref](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L292)

- [`net\pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L22420)

  **Результат:** pbuf в queue со offset или NULL, если offset слишком велико

  **Форма вызова [`pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L22420):**

  ```lm2
  net\lwip\pbuf_skip(input_in input_in_offset input_out_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1218)

  Источник: [pbuf.c:1208](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1208) · [pbuf.h:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79a5301de8ad5e33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_skip](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L304)

- [`net\pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L22137)

  Этот method изменяет «цепочку pbuf», так что ее общая длина становится меньше 64 КБ. Оставшаяся часть исходной цепочки pbuf хранится в *rest. Эта function никогда не создает новые pbufs, а разбивает существующую цепочку на две части. tot_len модифицированной queue packet, скорее всего, будет меньше 64 КБ. «queue packet» не поддерживаются этой function.

  **Форма вызова [`pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L22137):**

  ```lm2
  net\lwip\pbuf_split_64k(input_p input_rest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1153)

  Источник: [pbuf.c:1141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1141) · [pbuf.h:312](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6b24b62f7330f10c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_split_64k](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L312)

- [`net\pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L20318)

  Найдите вхождение substr длиной substr_len в pbuf p, начните со offset start_offset. Внимание: в отличие от strstr(), здесь не заканчивается первый \0 в string pbuf/source!

  **Результат:** 0xFFFF, если substr не найден в p или index, где он был найден

  **Форма вызова [`pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L20318):**

  ```lm2
  net\lwip\pbuf_strstr(input_p input_substr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1543)

  Источник: [pbuf.c:1531](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1531) · [pbuf.h:320](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7f93c6095a920279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_strstr](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L320)

- [`net\pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21745)

  **Результат:** ERR_OK в случае успеха, ERR_MEM, если pbuf недостаточно велик.

  **Форма вызова [`pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21745):**

  ```lm2
  net\lwip\pbuf_take(input_buf input_dataptr input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1236)

  Источник: [pbuf.c:1224](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1224) · [pbuf.h:302](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_050ea0600c0429ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_take](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L302)

- [`net\pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21762)

  **Результат:** ERR_OK в случае успеха, ERR_MEM, если pbuf недостаточно велик.

  **Форма вызова [`pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21762):**

  ```lm2
  net\lwip\pbuf_take_at(input_buf input_dataptr input_len input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1280)

  Источник: [pbuf.c:1268](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1268) · [pbuf.h:303](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a1c04e49e5046863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_take_at](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L303)

- [`net\pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L20389)

  **Результат:** byte со offset в p [0..0xFF] OR отрицательный, если 'offset' >= p->tot_len

  **Форма вызова [`pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L20389):**

  ```lm2
  net\lwip\pbuf_try_get_at(input_p input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1429)

  Источник: [pbuf.c:1420](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1420) · [pbuf.h:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a245512420a255a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_try_get_at](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L316)

### Служебные сообщения ICMP

ICMP обрабатывает служебные ответы и сообщения о невозможности доставки IP-пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `inp`, `c`, `t`, `pointer` | P содержит исходный пакет; inp — интерфейс приёма. C/t выбирает причину ICMP-ответа. Pointer указывает ошибочное поле внутри пакета для Parameter Problem. |
| `str1`, `str2`, `len` | Stricmp сравнивает две строки без учёта регистра; strnicmp ограничивает сравнение первыми len символами. |

- [`net\icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21775)

  Отправьте packet icmpv6 «пункт назначения недоступен».

  **Форма вызова [`icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21775):**

  ```lm2
  net\lwip\icmp6_dest_unreach(input_p input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [icmp6.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-220)

  Источник: [icmp6.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L209) · [icmp6.h:57](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e0f7e133891d07de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L22194)

  Обработать входное сообщение ICMPv6. Вызывается ip6_input.

  **Форма вызова [`icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L22194):**

  ```lm2
  net\lwip\icmp6_input(input_p input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [icmp6.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-83)

  Источник: [icmp6.c:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L73) · [icmp6.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1dbae10803df6da4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21790)

  Отправьте packet icmpv6 «проблема с parameter».

  **Форма вызова [`icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21790):**

  ```lm2
  net\lwip\icmp6_param_problem(input_p input_c input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [icmp6.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-292)

  Источник: [icmp6.c:279](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L279) · [icmp6.h:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_96278acbbd4cf6d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21803)

  Отправьте packet icmpv6 «время превышено».

  **Форма вызова [`icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21803):**

  ```lm2
  net\lwip\icmp6_time_exceeded(input_p input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [icmp6.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-252)

  Источник: [icmp6.c:241](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L241) · [icmp6.h:59](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4cae3309a27a2b12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21834)

  Отправьте packet icmp «пункт назначения недоступен», вызываемый из ip_input(), если протокол транспортного уровня неизвестен, и из udp_input(), если локальный порт не привязан.

  **Форма вызова [`icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21834):**

  ```lm2
  net\lwip\icmp_dest_unreach(input_p input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [icmp.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-309)

  Источник: [icmp.c:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L299) · [icmp.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_69f73d57ce8bb236).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_input`](../../docs/core_catalog/bindings/net.lm2#L22201)

  Обрабатывает входные packet ICMP, вызываемые из ip_input().

  **Форма вызова [`icmp_input`](../../docs/core_catalog/bindings/net.lm2#L22201):**

  ```lm2
  net\lwip\icmp_input(input_p input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [icmp.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-80)

  Источник: [icmp.c:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L70) · [icmp.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c30869c7733ea0ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21847)

  Отправьте packet «превышено время», вызываемый из ip_forward(), если TTL равен 0.

  **Форма вызова [`icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21847):**

  ```lm2
  net\lwip\icmp_time_exceeded(input_p input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [icmp.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-324)

  Источник: [icmp.c:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L316) · [icmp.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_266640a1ab188ae2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18941)

  Это может быть #определено для stricmp() или strcasecmp() в зависимости от вашей платформы.

  **Форма вызова [`lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18941):**

  ```lm2
  net\lwip\lwip_stricmp(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [def.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-151)

  Источник: [def.h:140](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L140) · [def.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_94ca03ca4947524c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L19436)

  Это может быть #определено для strnicmp() или strncasecmp() в зависимости от вашей платформы.

  **Форма вызова [`lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L19436):**

  ```lm2
  net\lwip\lwip_strnicmp(input_str1 input_str2 input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [def.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-186)

  Источник: [def.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L136) · [def.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_77649a155705ca9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
