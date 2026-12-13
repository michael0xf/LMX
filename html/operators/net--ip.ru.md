# IP, ICMP и пакеты

IP, ICMP и пакеты — библиотеки cute_net, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

IP передаёт отдельные пакеты; ICMP сообщает о сетевых ошибках и служебных событиях. Буферы pbuf удерживают содержимое пакета, в том числе цепочкой частей. При передаче между обработчиками сохраняют правила владения буфером.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L3662) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18701) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_enet.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L8240) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L19969)

  **Результат:** новый altcp_pcb или NULL при ошибке

  **Форма вызова [`altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L19969):**

  ```lm2
  net\lwip\altcp_new_ip_type(input_allocator input_ip_type)
  ```

  **Реализация C:** [altcp.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-189)

  Источник: [altcp.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-179) · [altcp.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:19961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19961)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_96829722bed9bbcf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:94 (lwip: altcp_new_ip_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:19961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19961)

- [`net\altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25463)

  **Форма вызова [`altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25463):**

  ```lm2
  net\lwip\altcp_tcp_new_ip_type(input_ip_type)
  ```

  **Реализация C:** [altcp_tcp.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-195)

  Источник: [altcp_tcp.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=ru#line-56) · [Адаптер LMX: net.lm2:25458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25458)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_49cb346d6be17ac1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24554)

  Распечатайте заголовок IP с помощью LWIP_DEBUGF.

  **Форма вызова [`ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24554):**

  ```lm2
  net\lwip\ip4_debug_print(input_p)
  ```

  **Реализация C:** [ip4.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1137)

  Источник: [ip4.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1133) · [ip4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24549)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_db738985f2d4f373).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L22083)

  Фрагментируйте датаграмму IP, если она слишком велика для netif.

  **Результат:** ERR_OK в случае успешной отправки, err_t в противном случае.

  **Форма вызова [`ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L22083):**

  ```lm2
  net\lwip\ip4_frag(input_p input_netif input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разрежьте datagram на куски размером MTU и отправьте их по порядку, указав PBUF_REFs в p.

  </details>

  **Реализация C:** [ip4_frag.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-742)

  Источник: [ip4_frag.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-729) · [ip4_frag.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:22072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22072)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e46bbe349bd69fea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_input`](../../docs/core_catalog/bindings/net.lm2#L21960)

  Эта function вызывается драйвером устройства сетевого интерфейса при получении packet IP. function выполняет базовые проверки заголовка IP, такие как размер packet, по крайней мере, превышающий размер заголовка и т. д. Если packet предназначался не для нас, packet пересылается (с использованием ip_forward). Контрольная сумма IP всегда проверяется.

  **Результат:** ERR_OK, если packet был обработан (может вернуть ERR_*, если он не был обработан, но в настоящее время всегда возвращает ERR_OK)

  **Форма вызова [`ip4_input`](../../docs/core_catalog/bindings/net.lm2#L21960):**

  ```lm2
  net\lwip\ip4_input(input_p input_inp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Наконец, packet отправляется function ввода протокола верхнего уровня.

  </details>

  **Реализация C:** [ip4.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-460)

  Источник: [ip4.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-445) · [ip4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_be0731e205be0833).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21801)

  Простой интерфейс к ip_output_if. Он находит исходящий сетевой интерфейс и вызывает ip_output_if для выполнения фактической работы.

  **Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

  **Форма вызова [`ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21801):**

  ```lm2
  net\lwip\ip4_output(input_p input_src input_dest input_ttl input_tos input_proto)
  ```

  **Реализация C:** [ip4.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1072)

  Источник: [ip4.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1054) · [ip4.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21781)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c38e663f33522f55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21776)

  Подобен ip_output, но принимает pointer addr_hint, который передается в netif->addr_hint перед вызовом ip_output_if.

  **Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

  **Форма вызова [`ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21776):**

  ```lm2
  net\lwip\ip4_output_hinted(input_p input_src input_dest input_ttl input_tos input_proto input_netif_hint)
  ```

  **Реализация C:** [ip4.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1109)

  Источник: [ip4.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1090) · [ip4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:21754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21754)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_317a2ab6699536d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21696)

  Отправляет packet IP на сетевой интерфейс. Эта function создает заголовок IP и вычисляет контрольную сумму заголовка IP. Если исходный адрес IP равен NULL, то в качестве исходного адреса заполняется адрес IP исходящего сетевого интерфейса. Если адресом назначения IP является LWIP_IP_HDRINCL, предполагается, что p уже включает заголовок IP, и p->payload указывает на него вместо данных.

  **Результат:** ERR_OK, если packet был отправлен OK
  ERR_BUF if p недостаточно места для IP/LINK headers возвращает ошибки, возвращаемые netif->output

  **Форма вызова [`ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21696):**

  ```lm2
  net\lwip\ip4_output_if(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: ip_id: RFC791  «некоторые хосты могут просто использовать уникальные идентификаторы независимо от места назначения»

  </details>

  **Реализация C:** [ip4.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-821)

  Источник: [ip4.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-795) · [ip4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:21671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21671)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8551d02f3f812191).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21735)

  То же, что ip_output_if(), но с возможностью включения опций IP:

  **Форма вызова [`ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21735):**

  ```lm2
  net\lwip\ip4_output_if_opt(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  @ param ip_options pointer на параметры IP, скопированный в заголовок IP @ param optlen длина ip_options

  </details>

  **Реализация C:** [ip4.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-836)

  Источник: [ip4.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-829) · [ip4.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:21713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21713)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d266a91bb1b358f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21749)

  То же, что и ip_output_if_opt(), но адрес 'src' не заменяется адресом netif, если это 'any'.

  **Форма вызова [`ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21749):**

  ```lm2
  net\lwip\ip4_output_if_opt_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  **Реализация C:** [ip4.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-874)

  Источник: [ip4.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-869) · [ip4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-86) · [Адаптер LMX: net.lm2:21713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21713)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_000111d1f01c4315).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21708)

  То же, что и ip_output_if(), но адрес 'src' не заменяется адресом netif, если это 'any'.

  **Форма вызова [`ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21708):**

  ```lm2
  net\lwip\ip4_output_if_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  **Реализация C:** [ip4.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-861)

  Источник: [ip4.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-856) · [ip4.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:21671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21671)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_390703fed9889b96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L24499)

  Собирает входящие фрагменты IP в datagram IP.

  **Результат:** NULL, если сборка неполная, ? иначе

  **Форма вызова [`ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L24499):**

  ```lm2
  net\lwip\ip4_reass(input_p)
  ```

  <a id="worked-capi_469e5363547d7fd6"></a>
  **Пример на LMX · `ip4_reass`**

  Сохраним адрес, возвращённый `ip4_reass`, и проверим его перед обращением к данным.

  ```lm2
  @net\lwip\struct_pbuf: address := net\lwip\ip4_reass(p)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [ip4_frag.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-505)

  Источник: [ip4_frag.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-498) · [ip4_frag.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:24492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24492)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_469e5363547d7fd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24560)

  Распечатайте заголовок IPv6, используя LWIP_DEBUGF.

  **Форма вызова [`ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24560):**

  ```lm2
  net\lwip\ip6_debug_print(input_p)
  ```

  **Реализация C:** [ip6.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1454)

  Источник: [ip6.c:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1450) · [ip6.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24549)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_aba3b774e28f0bb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L22099)

  Фрагментируйте датаграмму IPv6, если она слишком велика для netif или пути MTU.

  **Результат:** ERR_OK в случае успешной отправки, err_t в противном случае.

  **Форма вызова [`ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L22099):**

  ```lm2
  net\lwip\ip6_frag(input_p input_netif input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разрежьте datagram на куски размером MTU и отправьте их по порядку, указав PBUF_REFs в p.

  </details>

  **Реализация C:** [ip6_frag.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-736)

  Источник: [ip6_frag.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-723) · [ip6_frag.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:22088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22088)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8cd9e199051e4723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_input`](../../docs/core_catalog/bindings/net.lm2#L21971)

  Эта function вызывается драйвером устройства сетевого интерфейса при получении packet IPv6. function выполняет базовые проверки заголовка IP, такие как размер packet, по крайней мере превышающий размер заголовка и т. д. Если packet предназначался не для нас, packet пересылается (с использованием ip6_forward).

  **Результат:** ERR_OK, если packet был обработан (может вернуть ERR_*, если он не был обработан, но в настоящее время всегда возвращает ERR_OK)

  **Форма вызова [`ip6_input`](../../docs/core_catalog/bindings/net.lm2#L21971):**

  ```lm2
  net\lwip\ip6_input(input_p input_inp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Наконец, packet отправляется function ввода протокола верхнего уровня.

  </details>

  **Реализация C:** [ip6.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-509)

  Источник: [ip6.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-494) · [ip6.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fd1ca293dde9fbe9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22397)

  Добавьте заголовок параметров шаг за шагом с опцией оповещения маршрутизатора и дополнением.

  **Результат:** ERR_OK, если был добавлен пошаговый заголовок, ERR_* в противном случае.

  **Форма вызова [`ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22397):**

  ```lm2
  net\lwip\ip6_options_add_hbh_ra(input_p input_nexth input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используется MLD при отправке отчета/сообщения о завершении прослушивателя многоадресной рассылки.

  </details>

  **Реализация C:** [ip6.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1406)

  Источник: [ip6.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1395) · [ip6.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:22386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22386)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c92bbe67cd0c77ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output`](../../docs/core_catalog/bindings/net.lm2#L21896)

  Простой интерфейс к ip6_output_if. Он находит исходящий сетевой интерфейс и вызывает ip6_output_if для выполнения фактической работы.

  **Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

  **Форма вызова [`ip6_output`](../../docs/core_catalog/bindings/net.lm2#L21896):**

  ```lm2
  net\lwip\ip6_output(input_p input_src input_dest input_hl input_tc input_nexth)
  ```

  **Реализация C:** [ip6.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1292)

  Источник: [ip6.c:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1273) · [ip6.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-63) · [Адаптер LMX: net.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21876)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0593b55f40901873).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21828)

  Подобен ip6_output, но принимает pointer addr_hint, который передается в netif->addr_hint перед вызовом ip6_output_if.

  **Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

  **Форма вызова [`ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21828):**

  ```lm2
  net\lwip\ip6_output_hinted(input_p input_src input_dest input_hl input_tc input_nexth input_netif_hint)
  ```

  **Реализация C:** [ip6.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1351)

  Источник: [ip6.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1331) · [ip6.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21806)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d457ca01e73ccf10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L21859)

  Отправляет packet IPv6 на сетевой интерфейс. Эта function создает заголовок IPv6. Если исходный IPv6-адрес — NULL, в качестве источника используется IPv6-адрес "ANY" (обычно во время запуска сети). Если исходный IPv6-адрес IP6_ADDR_ANY, в качестве исходного адреса заполняется наиболее подходящий IPv6-адрес исходящего сетевого интерфейса. Если IPv6-адрес назначения — LWIP_IP_HDRINCL, предполагается, что p уже включает заголовок IPv6, и p->payload указывает на него вместо данных.

  **Результат:** ERR_OK, если packet был отправлен OK
  ERR_BUF if p недостаточно места для заголовков IPv6/LINK, возвращает ошибки, возвращаемые netif->output_ip6

  **Форма вызова [`ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L21859):**

  ```lm2
  net\lwip\ip6_output_if(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  **Реализация C:** [ip6.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1150)

  Источник: [ip6.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1123) · [ip6.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21833)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1c9e7fb201a0de14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21871)

  То же, что и ip6_output_if(), но адрес 'src' не заменяется адресом netif, если это 'any'.

  **Форма вызова [`ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21871):**

  ```lm2
  net\lwip\ip6_output_if_src(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  **Реализация C:** [ip6.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1174)

  Источник: [ip6.c:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1169) · [ip6.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-67) · [Адаптер LMX: net.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21833)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_82120e17a4ac46d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L24506)

  Собирает входящие фрагменты IPv6 в datagram IPv6.

  **Результат:** NULL, если сборка не завершена, pbuf указывает на заголовок IPv6, если сборка завершена.

  **Форма вызова [`ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L24506):**

  ```lm2
  net\lwip\ip6_reass(input_p)
  ```

  **Реализация C:** [ip6_frag.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-274)

  Источник: [ip6_frag.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-266) · [ip6_frag.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:24492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24492)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9cff27c3aeb9afe2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23649)

  **Форма вызова [`ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23649):**

  ```lm2
  net\lwip\ip6_reass_tmr()
  ```

  **Реализация C:** [ip6_frag.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-113)

  Источник: [ip6_frag.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3fe6644bf6f03c60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_input`](../../docs/core_catalog/bindings/net.lm2#L21977)

  **Форма вызова [`ip_input`](../../docs/core_catalog/bindings/net.lm2#L21977):**

  ```lm2
  net\lwip\ip_input(input_p input_inp)
  ```

  **Реализация C:** [ip.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-154)

  Источник: [ip.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip.h&lang=ru#line-286) · [Адаптер LMX: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_45f60131d2b8f63d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23654)

  **Форма вызова [`ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23654):**

  ```lm2
  net\lwip\ip_reass_init()
  ```

  Источник: [ip4_frag.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e72cdd4c95e04778).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23660)

  Соберите базовую function таймера для NO_SYS == 0  и 1 (!).

  **Форма вызова [`ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23660):**

  ```lm2
  net\lwip\ip_reass_tmr()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен вызываться каждую 1000 мс (определяется IP_TMR_INTERVAL).

  </details>

  **Реализация C:** [ip4_frag.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-128)

  Источник: [ip4_frag.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-121) · [ip4_frag.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_08cd8ecac67f1ac8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25495)

  **Форма вызова [`raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25495):**

  ```lm2
  net\lwip\raw_new_ip_type(input_type input_proto)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_remove()

  </details>

  **Реализация C:** [raw.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-636)

  Источник: [raw.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-620) · [raw.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:25487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25487)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c8802426da16a2ec).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25506)

  **Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

  **Форма вызова [`tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25506):**

  ```lm2
  net\lwip\tcp_new_ip_type(input_type)
  ```

  **Реализация C:** [tcp.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1971)

  Источник: [tcp.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1958) · [tcp.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-412) · [Адаптер LMX: net.lm2:25499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25499)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9536ed613bcc31d2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25517)

  **Результат:** UDP PCB , который был создан. NULL, если не удалось выделить structure данных PCB.

  **Форма вызова [`udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25517):**

  ```lm2
  net\lwip\udp_new_ip_type(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: udp_remove()

  </details>

  **Реализация C:** [udp.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1265)

  Источник: [udp.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1249) · [udp.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:25510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25510)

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

- [`net\cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3923)

  **Форма вызова [`cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3923):**

  ```lm2
  net\cute_net\cn_client_free_packet(input_client input_packet)
  ```

  **Реализация в заголовке:** [cute_net.h:9030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9030) · [Адаптер LMX: net.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3916)

  Источник: [cute_net.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-370) · [Адаптер LMX: net.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3916)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_86b66e8032b77b4d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4226)

  **Форма вызова [`cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4226):**

  ```lm2
  net\cute_net\cn_client_get_packet_loss_estimate(input_client)
  ```

  **Реализация в заголовке:** [cute_net.h:9074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9074) · [Адаптер LMX: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

  Источник: [cute_net.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-416) · [Адаптер LMX: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_35b2ed3e009c996c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3942)

  Возвращает packet с сервера, если он доступен. Вы должны освободить этот packet, когда закончите, позвонив по `cn_client_free_packet`.

  **Форма вызова [`cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3942):**

  ```lm2
  net\cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
  ```

  **Реализация в заголовке:** [cute_net.h:9015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9015) · [Адаптер LMX: net.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3928)

  Источник: [cute_net.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-365) · [Адаптер LMX: net.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3928) · [cute_net.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-369) · [Адаптер LMX: net.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3928)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_15e1535b21b03be7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4111)

  **Форма вызова [`cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4111):**

  ```lm2
  net\cute_net\cn_server_free_packet(input_server input_client_index input_data)
  ```

  **Реализация в заголовке:** [cute_net.h:9276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9276) · [Адаптер LMX: net.lm2:4103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4103)

  Источник: [cute_net.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:4103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4103)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_a3b96de2a6b48baf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4068)

  **Форма вызова [`cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4068):**

  ```lm2
  net\cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
  ```

  **Реализация в заголовке:** [cute_net.h:9316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9316) · [Адаптер LMX: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

  Источник: [cute_net.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-558) · [Адаптер LMX: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_bd9073eaade9ba85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8744)

  Создает packet, который может быть отправлен партнеру.

  **Результат:** packet в случае успеха, NULL в случае неудачи

  **Форма вызова [`enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8744):**

  ```lm2
  net\enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [packet.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-20)

  Источник: [packet.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-13) · [enet.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-562) · [Адаптер LMX: net.lm2:8732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8732)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_fb15a872bee1a47c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:562 (enet: enet_packet_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-562) · [Адаптер LMX: net.lm2:8732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8732)

  <a id="scenario-more_systems_enet_packet_resize"></a>
  **Дополнить пакет ENet перед отправкой**

  Создадим надёжный пакет из четырёх байтов и расширим его до шести. Пакет владеет копией полезных данных; сетевое соединение здесь не нужно.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_enet.lm2"

  MoreSystemsEnetPacketResize:
      return: int
      run:
          []uchar: first := [1 2 3 4]
          @net\enet\ENetPacket: packet := net\enet\enet_packet_create(@first[0] 4 EnetNative\ENET_PACKET_FLAG_RELIABLE())
          Standard\assert(packet != 0 && packet\dataLength = 4)
          Standard\assert(net\enet\enet_packet_resize(packet 6) = 0)
          Standard\assert(packet\dataLength = 6 && Standard\memcmp(packet\data @first[0] 4) = 0)
          packet\data[4] := 5
          packet\data[5] := 6
          Standard\assert(packet\data[0] = 1 && packet\data[5] = 6)
          Standard\assert(packet\flags & EnetNative\ENET_PACKET_FLAG_RELIABLE())
          net\enet\enet_packet_destroy(packet)
          Standard\puts("ENet packet: 6 bytes, reliable flag preserved")
          return: 0
  ```

  Первые четыре байта сохраняются, последние два заполняются приложением. После проверки длины и содержимого пакет уничтожается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.lm3&lang=ru&ref=main#line-1)

- [`net\enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9320)

  Уничтожает packet и освобождает его данные.

  **Форма вызова [`enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9320):**

  ```lm2
  net\enet\enet_packet_destroy(input_arg1)
  ```

  **Реализация C:** [packet.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-57)

  Источник: [packet.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-53) · [enet.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-563) · [Адаптер LMX: net.lm2:9315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9315)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_bc4f91bd7cb1a65d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:563 (enet: enet_packet_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-563) · [Адаптер LMX: net.lm2:9315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9315)

- [`net\enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8886)

  Пытается изменить размер данных в packet до длины, указанной в parameter dataLength.

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8886):**

  ```lm2
  net\enet\enet_packet_resize(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f5b2ccadcaf39144"></a>
  **Пример на LMX · `enet_packet_resize`**

  Проверим, успешно ли завершился вызов `enet_packet_resize`.

  ```lm2
  int: status := net\enet\enet_packet_resize(inputENetPacket1 inputSizeT2)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [packet.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-77)

  Источник: [packet.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-70) · [enet.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-564) · [Адаптер LMX: net.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8877)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f5b2ccadcaf39144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:564 (enet: enet_packet_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-564) · [Адаптер LMX: net.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8877)

- [`net\icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22253)

  Отправьте packet icmpv6 «слишком большой».

  **Форма вызова [`icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22253):**

  ```lm2
  net\lwip\icmp6_packet_too_big(input_p input_mtu)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

  </details>

  **Реализация C:** [icmp6.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-236)

  Источник: [icmp6.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-225) · [icmp6.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-58) · [Адаптер LMX: net.lm2:22245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22245)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6acc2670d11c5589).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20781)

  **Форма вызова [`netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20781):**

  ```lm2
  net\lwip\netconn_recv_tcp_pbuf(input_conn input_new_buf)
  ```

  Источник: [api.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-337) · [Адаптер LMX: net.lm2:20774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20774)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4f6ff7b02de6fbe5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20796)

  **Форма вызова [`netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20796):**

  ```lm2
  net\lwip\netconn_recv_tcp_pbuf_flags(input_conn input_new_buf input_apiflags)
  ```

  Источник: [api.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-338) · [Адаптер LMX: net.lm2:20786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20786)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_45187cd402e08852).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L19845)

  Инициализирует модуль pbuf. На данный момент этот вызов пуст, но может стать пустым в будущем.

  **Результат:** выделенный pbuf. Если выделено несколько pbuf, это первый pbuf в цепочке pbuf.

  **Форма вызова [`pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L19845):**

  ```lm2
  net\lwip\pbuf_alloc(input_l input_length input_type)
  ```

  **Реализация C:** [pbuf.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-226)

  Источник: [pbuf.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-193) · [pbuf.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-272) · [Адаптер LMX: net.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19826)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d27c9a6134b27af4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:275 (lwip: pbuf_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-275) · [Адаптер LMX: net.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19826)

- [`net\pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L19936)

  **Результат:** выделенный pbuf.

  **Форма вызова [`pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L19936):**

  ```lm2
  net\lwip\pbuf_alloc_reference(input_payload input_length input_type)
  ```

  **Реализация C:** [pbuf.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-329)

  Источник: [pbuf.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-304) · [pbuf.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-276) · [Адаптер LMX: net.lm2:19922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19922)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f608665e3e9667c2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:276 (lwip: pbuf_alloc_reference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-276) · [Адаптер LMX: net.lm2:19922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19922)

- [`net\pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L19869)

  **Форма вызова [`pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L19869):**

  ```lm2
  net\lwip\pbuf_alloced_custom(input_l input_length input_type input_p input_payload_mem input_payload_mem_len)
  ```

  **Реализация C:** [pbuf.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-365)

  Источник: [pbuf.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-347) · [pbuf.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:19850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19850)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_57e08556a47fae8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:278 (lwip: pbuf_alloced_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:19850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19850)

- [`net\pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L24482)

  **Форма вызова [`pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L24482):**

  ```lm2
  net\lwip\pbuf_cat(input_head input_tail)
  ```

  **Реализация C:** [pbuf.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-857)

  Источник: [pbuf.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:24476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24476)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9a0600b62305ce72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:295 (lwip: pbuf_cat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:24476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24476)

- [`net\pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24488)

  **Форма вызова [`pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24488):**

  ```lm2
  net\lwip\pbuf_chain(input_head input_tail)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: pbufs должны принадлежать одному и тому же packet.
  примечание: MAY не может быть вызван в queue packet.

  field ->tot_len всех pbufs головной цепочки скорректированы.
  field ->next последнего pbuf головной цепочки корректируется.
  field ->ref первого pbuf хвостовой цепочки настраивается.

  </details>

  **Реализация C:** [pbuf.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-900)

  Источник: [pbuf.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-882) · [pbuf.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:24476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24476)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c6538354f7bb674f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:296 (lwip: pbuf_chain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:24476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24476)

- [`net\pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L24029)

  Подсчитать количество pbuf в цепочке

  **Результат:** количество pbuf в цепочке

  **Форма вызова [`pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L24029):**

  ```lm2
  net\lwip\pbuf_clen(input_p)
  ```

  **Реализация C:** [pbuf.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-813)

  Источник: [pbuf.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-806) · [pbuf.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-294) · [Адаптер LMX: net.lm2:24022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24022)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5e9b6def63c2017b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:294 (lwip: pbuf_clen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-294) · [Адаптер LMX: net.lm2:24022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24022)

- [`net\pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L19821)

  **Результат:** новый pbuf или NULL, если выделение не удалось

  **Форма вызова [`pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L19821):**

  ```lm2
  net\lwip\pbuf_clone(input_l input_type input_p)
  ```

  **Реализация C:** [pbuf.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1346)

  Источник: [pbuf.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1333) · [pbuf.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:19811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f5eb6af44d0edd77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:306 (lwip: pbuf_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:19811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19811)

- [`net\pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21666)

  **Результат:** новый одиночный pbuf (p->следующий — NULL) или старый pbuf, если выделение не удалось

  **Форма вызова [`pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21666):**

  ```lm2
  net\lwip\pbuf_coalesce(input_p input_layer)
  ```

  **Реализация C:** [pbuf.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1318)

  Источник: [pbuf.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1304) · [pbuf.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:21658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21658)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2a5185e81d1af10d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:305 (lwip: pbuf_coalesce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:21658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21658)

- [`net\pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L21910)

  **Результат:** ERR_OK, если pbuf был скопирован. ERR_ARG, если один из pbufs — NULL или p_to недостаточно велик, чтобы вместить p_from
  ERR_VAL , если какой-либо из pbufs является частью queue.

  **Форма вызова [`pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L21910):**

  ```lm2
  net\lwip\pbuf_copy(input_p_to input_p_from)
  ```

  **Реализация C:** [pbuf.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-962)

  Источник: [pbuf.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-947) · [pbuf.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:21901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21901)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5a8e5eaaa2b90886).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:298 (lwip: pbuf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:21901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21901)

- [`net\pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L20159)

  **Результат:** количество скопированных byte или 0 в случае сбоя

  **Форма вызова [`pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L20159):**

  ```lm2
  net\lwip\pbuf_copy_partial(input_p input_dataptr input_len input_offset)
  ```

  **Реализация C:** [pbuf.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1061)

  Источник: [pbuf.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1048) · [pbuf.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-300) · [Адаптер LMX: net.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20146)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fc3d521819fc1b48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:300 (lwip: pbuf_copy_partial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-300) · [Адаптер LMX: net.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20146)

- [`net\pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L21928)

  **Результат:** ERR_OK, если были скопированы byte copy_len. ERR_ARG, если один из pbufs — NULL или p_from короче, чем copy_len, или p_to недостаточно велик, чтобы хранить copy_len по offset. ERR_VAL, если какой-либо из pbufs является частью queue.

  **Форма вызова [`pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L21928):**

  ```lm2
  net\lwip\pbuf_copy_partial_pbuf(input_p_to input_p_from input_copy_len input_offset)
  ```

  **Реализация C:** [pbuf.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-989)

  Источник: [pbuf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-971) · [pbuf.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-299) · [Адаптер LMX: net.lm2:21915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21915)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_853cd65c1eacffcb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:299 (lwip: pbuf_copy_partial_pbuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-299) · [Адаптер LMX: net.lm2:21915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21915)

- [`net\pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24513)

  Отключает первый pbuf от последующих pbuf в цепочке.

  **Результат:** остаток цепочки pbuf или NULL, если он был освобожден.

  **Форма вызова [`pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24513):**

  ```lm2
  net\lwip\pbuf_dechain(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Делает field p->tot_len равным p->len.

  Примечание. Не может быть вызван в queue packet.

  </details>

  **Реализация C:** [pbuf.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-917)

  Источник: [pbuf.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-908) · [pbuf.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-297) · [Адаптер LMX: net.lm2:24492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24492)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_38cb854d2ed0a991).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:297 (lwip: pbuf_dechain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-297) · [Адаптер LMX: net.lm2:24492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24492)

- [`net\pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L22212)

  Копирует данные в один pbuf (*не* в queue pbuf!) и обновляет контрольную сумму во время копирования.

  **Результат:** ERR_OK в случае успеха, еще одна ошибка, если данные не помещаются в (первый) pbuf (queue pbuf нет!)

  **Форма вызова [`pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L22212):**

  ```lm2
  net\lwip\pbuf_fill_chksum(input_p input_start_offset input_dataptr input_len input_chksum)
  ```

  **Реализация C:** [pbuf.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1374)

  Источник: [pbuf.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1361) · [pbuf.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:22197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22197)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_175eba5d46b20ad3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:308 (lwip: pbuf_fill_chksum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:22197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22197)

- [`net\pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24545)

  примеры:

  **Результат:** количество pbuf, которые были освобождены от головы цепочки.

  **Форма вызова [`pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24545):**

  ```lm2
  net\lwip\pbuf_free(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагая, что существуют цепочки a->b->c со следующими reference count, вызов pbuf_free(a) приводит к:

  1->2->3  становится ...1->3
  3->3->3  становится 2->3->3
  1->1->2  становится ......1
  2->1->1  становится 1->1->1
  1->1->1  становится .......

  примечание: счетчик ссылок pbuf равен количеству pointer, ссылающихся на pbuf (или на pbuf).

  </details>

  **Реализация C:** [pbuf.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-729)

  Источник: [pbuf.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-695) · [pbuf.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-293) · [Адаптер LMX: net.lm2:24538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24538)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79485116dcb034a4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:293 (lwip: pbuf_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-293) · [Адаптер LMX: net.lm2:24538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24538)

- [`net\pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24523)

  освободить pbufs или memory heap из другого context без блокировки

  **Форма вызова [`pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24523):**

  ```lm2
  net\lwip\pbuf_free_callback(input_p)
  ```

  Источник: [tcpip.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:24517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24517) · [tcpip.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:24517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24517)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4b79651837d41363).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23735)

  Попытайтесь освободить часть memory из находящихся в очереди сегментов TCP, находящихся в очереди, если у нас закончились pbufs пула. Лучше отдать приоритет новым packet, если они заканчиваются.

  **Форма вызова [`pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23735):**

  ```lm2
  net\lwip\pbuf_free_ooseq()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должно быть сделано в правильном context thread, поэтому эту function можно использовать только с NO_SYS=0  и через tcpip_callback.

  </details>

  **Реализация C:** [pbuf.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-128)

  Источник: [pbuf.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-116) · [pbuf.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-259) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_74e0b0da2544998e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:259 (lwip: pbuf_free_ooseq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-259) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

- [`net\pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L20184)

  **Результат:** byte по offset в p OR ZERO IF 'offset' >= p->tot_len

  **Форма вызова [`pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L20184):**

  ```lm2
  net\lwip\pbuf_get_at(input_p input_offset)
  ```

  **Реализация C:** [pbuf.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1411)

  Источник: [pbuf.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1401) · [pbuf.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:20176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20176)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f63d56856f0c5228).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:315 (lwip: pbuf_get_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:20176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20176)

- [`net\pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L20141)

  **Результат:** - pointer на payload pbuf, если она уже непрерывна (копия не требуется)
  — pointer на 'buffer', если данные не были смежными и их нужно было скопировать
  - NULL при ошибке

  **Форма вызова [`pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L20141):**

  ```lm2
  net\lwip\pbuf_get_contiguous(input_p input_buffer input_bufsize input_len input_offset)
  ```

  **Реализация C:** [pbuf.c:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1111)

  Источник: [pbuf.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1093) · [pbuf.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:20124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20124)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7e6686b96054e8a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:301 (lwip: pbuf_get_contiguous)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:20124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20124)

- [`net\pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L20201)

  **Результат:** ноль, если равно, и ненулевое в противном случае (0xffff, если p слишком короткое, diffoffset+1 в противном случае)

  **Форма вызова [`pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L20201):**

  ```lm2
  net\lwip\pbuf_memcmp(input_p input_offset input_s2 input_n)
  ```

  **Реализация C:** [pbuf.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1474)

  Источник: [pbuf.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1462) · [pbuf.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:20189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20189)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1b399559c72437f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:318 (lwip: pbuf_memcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:20189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20189)

- [`net\pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L20119)

  **Результат:** 0xFFFF, если substr не найден в p или index, где он был найден

  **Форма вызова [`pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L20119):**

  ```lm2
  net\lwip\pbuf_memfind(input_p input_mem input_mem_len input_start_offset)
  ```

  **Реализация C:** [pbuf.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1516)

  Источник: [pbuf.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1503) · [pbuf.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:20106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20106)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8966f2ef2ab887fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:319 (lwip: pbuf_memfind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:20106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20106)

- [`net\pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L22240)

  **Форма вызова [`pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L22240):**

  ```lm2
  net\lwip\pbuf_put_at(input_p input_offset input_data)
  ```

  **Реализация C:** [pbuf.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1451)

  Источник: [pbuf.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1441) · [pbuf.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-317) · [Адаптер LMX: net.lm2:22232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22232)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_25cc017e790a1539).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:317 (lwip: pbuf_put_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-317) · [Адаптер LMX: net.lm2:22232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22232)

- [`net\pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L22178)

  **Форма вызова [`pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L22178):**

  ```lm2
  net\lwip\pbuf_realloc(input_p input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если pbuf равен ROM/REF, , изменяются только field ->tot_len и ->len.
  Примечание. Не может быть вызван в queue packet.

  Примечание. Несмотря на свое название, pbuf_realloc не может увеличивать размер pbuf (цепочки).

  </details>

  **Реализация C:** [pbuf.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-404)

  Источник: [pbuf.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-387) · [pbuf.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-282) · [Адаптер LMX: net.lm2:22170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22170)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_302077756eac27ea).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:282 (lwip: pbuf_realloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-282) · [Адаптер LMX: net.lm2:22170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22170)

- [`net\pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24565)

  **Форма вызова [`pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24565):**

  ```lm2
  net\lwip\pbuf_ref(input_p)
  ```

  **Реализация C:** [pbuf.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-833)

  Источник: [pbuf.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-825) · [pbuf.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-292) · [Адаптер LMX: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24549)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_478c20fa9a67a479).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:292 (lwip: pbuf_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-292) · [Адаптер LMX: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24549)

- [`net\pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L22227)

  **Результат:** pbuf в queue со offset или NULL, если offset слишком велико

  **Форма вызова [`pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L22227):**

  ```lm2
  net\lwip\pbuf_skip(input_in input_in_offset input_out_offset)
  ```

  **Реализация C:** [pbuf.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1218)

  Источник: [pbuf.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1208) · [pbuf.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-304) · [Адаптер LMX: net.lm2:22217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22217)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79a5301de8ad5e33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:304 (lwip: pbuf_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-304) · [Адаптер LMX: net.lm2:22217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22217)

- [`net\pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L21943)

  Этот method изменяет «цепочку pbuf», так что ее общая длина становится меньше 64 КБ. Оставшаяся часть исходной цепочки pbuf хранится в *rest. Эта function никогда не создает новые pbufs, а разбивает существующую цепочку на две части. tot_len модифицированной queue packet, скорее всего, будет меньше 64 КБ. «queue packet» не поддерживаются этой function.

  **Форма вызова [`pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L21943):**

  ```lm2
  net\lwip\pbuf_split_64k(input_p input_rest)
  ```

  **Реализация C:** [pbuf.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1153)

  Источник: [pbuf.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1141) · [pbuf.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-312) · [Адаптер LMX: net.lm2:21933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21933)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6b24b62f7330f10c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:312 (lwip: pbuf_split_64k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-312) · [Адаптер LMX: net.lm2:21933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21933)

- [`net\pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L20101)

  Найдите вхождение substr длиной substr_len в pbuf p, начните со offset start_offset.

  **Результат:** 0xFFFF, если substr не найден в p или index, где он был найден

  **Форма вызова [`pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L20101):**

  ```lm2
  net\lwip\pbuf_strstr(input_p input_substr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите вхождение substr длиной substr_len в pbuf p, начните со offset start_offset.

  Внимание: в отличие от strstr(), здесь не заканчивается первый \0 в string pbuf/source!

  </details>

  **Реализация C:** [pbuf.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1543)

  Источник: [pbuf.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1531) · [pbuf.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-320) · [Адаптер LMX: net.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20090)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7f93c6095a920279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:320 (lwip: pbuf_strstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-320) · [Адаптер LMX: net.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20090)

- [`net\pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21551)

  **Результат:** ERR_OK в случае успеха, ERR_MEM, если pbuf недостаточно велик.

  **Форма вызова [`pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21551):**

  ```lm2
  net\lwip\pbuf_take(input_buf input_dataptr input_len)
  ```

  **Реализация C:** [pbuf.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1236)

  Источник: [pbuf.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1224) · [pbuf.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:21541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21541)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_050ea0600c0429ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:302 (lwip: pbuf_take)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:21541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21541)

- [`net\pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21568)

  **Результат:** ERR_OK в случае успеха, ERR_MEM, если pbuf недостаточно велик.

  **Форма вызова [`pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21568):**

  ```lm2
  net\lwip\pbuf_take_at(input_buf input_dataptr input_len input_offset)
  ```

  **Реализация C:** [pbuf.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1280)

  Источник: [pbuf.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1268) · [pbuf.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-303) · [Адаптер LMX: net.lm2:21556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21556)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a1c04e49e5046863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:303 (lwip: pbuf_take_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-303) · [Адаптер LMX: net.lm2:21556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21556)

- [`net\pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L20172)

  **Результат:** byte со offset в p [0..0xFF] OR отрицательный, если 'offset' >= p->tot_len

  **Форма вызова [`pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L20172):**

  ```lm2
  net\lwip\pbuf_try_get_at(input_p input_offset)
  ```

  **Реализация C:** [pbuf.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1429)

  Источник: [pbuf.c:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1420) · [pbuf.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20164)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a245512420a255a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:316 (lwip: pbuf_try_get_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20164)

### Служебные сообщения ICMP

ICMP обрабатывает служебные ответы и сообщения о невозможности доставки IP-пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `inp`, `c`, `t`, `pointer` | P содержит исходный пакет; inp — интерфейс приёма. C/t выбирает причину ICMP-ответа. Pointer указывает ошибочное поле внутри пакета для Parameter Problem. |
| `str1`, `str2`, `len` | Stricmp сравнивает две строки без учёта регистра; strnicmp ограничивает сравнение первыми len символами. |

- [`net\icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21581)

  Отправьте packet icmpv6 «пункт назначения недоступен».

  **Форма вызова [`icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21581):**

  ```lm2
  net\lwip\icmp6_dest_unreach(input_p input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

  </details>

  **Реализация C:** [icmp6.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-220)

  Источник: [icmp6.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-209) · [icmp6.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-57) · [Адаптер LMX: net.lm2:21573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21573)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e0f7e133891d07de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L22000)

  Обработать входное сообщение ICMPv6. Вызывается ip6_input.

  **Форма вызова [`icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L22000):**

  ```lm2
  net\lwip\icmp6_input(input_p input_inp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Будет генерировать ответ на эхо-запросы. Остальные сообщения перенаправляются на nd6_input или mld6_input.

  </details>

  **Реализация C:** [icmp6.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-83)

  Источник: [icmp6.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-73) · [icmp6.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-56) · [Адаптер LMX: net.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1dbae10803df6da4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21596)

  Отправьте packet icmpv6 «проблема с parameter».

  **Форма вызова [`icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21596):**

  ```lm2
  net\lwip\icmp6_param_problem(input_p input_c input_pointer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны, а вычисленное offset будет неправильным (рассчитано по ip6_current_header()).

  </details>

  **Реализация C:** [icmp6.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-292)

  Источник: [icmp6.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-279) · [icmp6.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21586)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_96278acbbd4cf6d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21609)

  Отправьте packet icmpv6 «время превышено».

  **Форма вызова [`icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21609):**

  ```lm2
  net\lwip\icmp6_time_exceeded(input_p input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

  </details>

  **Реализация C:** [icmp6.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-252)

  Источник: [icmp6.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-241) · [icmp6.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-59) · [Адаптер LMX: net.lm2:21601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21601)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4cae3309a27a2b12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21640)

  Отправьте packet icmp «пункт назначения недоступен», вызываемый из ip_input(), если протокол транспортного уровня неизвестен, и из udp_input(), если локальный порт не привязан.

  **Форма вызова [`icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21640):**

  ```lm2
  net\lwip\icmp_dest_unreach(input_p input_t)
  ```

  **Реализация C:** [icmp.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-309)

  Источник: [icmp.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-299) · [icmp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:21631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21631)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_69f73d57ce8bb236).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_input`](../../docs/core_catalog/bindings/net.lm2#L22007)

  Обрабатывает входные packet ICMP, вызываемые из ip_input().

  **Форма вызова [`icmp_input`](../../docs/core_catalog/bindings/net.lm2#L22007):**

  ```lm2
  net\lwip\icmp_input(input_p input_inp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В настоящее время обрабатывает только эхо-запросы icmp и отправляет эхо-ответ.

  </details>

  **Реализация C:** [icmp.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-80)

  Источник: [icmp.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-70) · [icmp.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c30869c7733ea0ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21653)

  Отправьте packet «превышено время», вызываемый из ip_forward(), если TTL равен 0.

  **Форма вызова [`icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21653):**

  ```lm2
  net\lwip\icmp_time_exceeded(input_p input_t)
  ```

  **Реализация C:** [icmp.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-324)

  Источник: [icmp.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-316) · [icmp.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:21645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21645)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_266640a1ab188ae2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18842)

  Это может быть #определено для stricmp() или strcasecmp() в зависимости от вашей платформы.

  **Форма вызова [`lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18842):**

  ```lm2
  net\lwip\lwip_stricmp(input_str1 input_str2)
  ```

  <a id="worked-capi_94ca03ca4947524c"></a>
  **Пример на LMX · `lwip_stricmp`**

  Сравним имена узлов Example.ORG и example.org без учёта регистра латинских букв.

  ```lm2
  int: order := net\lwip\lwip_stricmp(host canonical)
  int: sameHost := order = 0
  ```

  При разном регистре букв имена всё равно совпадают.

  **Реализация C:** [def.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-151)

  Источник: [def.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-140) · [Адаптер LMX: net.lm2:18834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18834) · [def.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:18834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18834)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_94ca03ca4947524c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L19208)

  Это может быть #определено для strnicmp() или strncasecmp() в зависимости от вашей платформы.

  **Форма вызова [`lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L19208):**

  ```lm2
  net\lwip\lwip_strnicmp(input_str1 input_str2 input_len)
  ```

  **Реализация C:** [def.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-186)

  Источник: [def.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-136) · [Адаптер LMX: net.lm2:19198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19198) · [def.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:19198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19198)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_77649a155705ca9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
