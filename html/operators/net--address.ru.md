# Адреса и разрешение имён

Адреса и разрешение имён — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Адрес включает IP и, для транспортного соединения, порт. Эти методы переводят адреса между строкой и структурным представлением, сопоставляют их и проверяют принадлежность подсети. Разрешение имени может требовать отдельного сетевого запроса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L3662) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18701) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L7881) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_enet.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L8240) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-address"></a>
## Адреса и разрешение имён

### Адреса, порты и подсети

Преобразования связывают строковую запись с полями адреса; сравнение и проверка подсети используют эти поля.

| Аргументы | Назначение и применение |
| --- | --- |
| `ipstr`, `str`, `hostname`, `name`, `address_and_port_string`, `cp`, `hostName`, `nameLength`, `endpoint`, `a`, `b`, `address` | AtON/pton и endpoint_init читают текст адреса и записывают двоичный результат; NTOA/ntop и get_host делают обратное. HostName у ENet set_host — вход, у get_host — выход ёмкостью nameLength байтов. A/b — сравниваемые endpoints. |
| `addr`, `addr1`, `addr2`, `sa`, `sockaddr`, `dst`, `src`, `buf`, `buflen`, `buffer`, `buffer_size`, `size`, `af`, `family`, `flags` | Addr1/addr2 сравниваются; copy читает src и создаёт dst. Format-функции записывают текст в buf/buffer/dst с заданной байтовой ёмкостью. Af/family выбирает IPv4/IPv6; info_get записывает список адресов через sa. |
| `ipsub`, `mask_or_numbits`, `p`, `scope_id`, `zone_id`, `id`, `port`, `which`, `sock`, `socket`, `conn`, `local` | Ipsub описывает подсеть с маской/длиной префикса; p у APR — pool для результата. Parse_addr_port возвращает addr, scope_id и port. Zone_get возвращает имя зоны и id; zone_set читает zone_id. Getaddr получает соединение и возвращает адрес/порт выбранной local/which стороны. |
| `found`, `callback_arg`, `iterator_fn`, `iterator_arg`, `dns_addrtype`, `numdns`, `dnsserver`, `ret`, `result`, `h_errnop` | DNS получает имя и возвращает addr; found вызывается с callback_arg при завершении отложенного поиска. Iterator_fn/iterator_arg обходят локальные записи. Dns_addrtype выбирает семейство, numdns — слот сервера. GetHostByName_r заполняет ret/result, h_errnop — код ошибки. |
| `netif`, `old_addr`, `new_addr`, `ipaddr`, `netmask`, `gw`, `state`, `init`, `input`, `stream` | Netif — настраиваемый интерфейс с адресом, netmask и gw. State передаётся его init/input callbacks; old_addr/new_addr описывают смену адреса. Stream выбирает соединение Dyad для запроса адреса. |
| `eth_ret`, `ip_ret`, `hwaddrp`, `q`, `ip6addr` | Поиск соседа получает IP-адрес и возвращает найденные адреса через eth_ret/ip_ret или hwaddrp. Q — пакет, который lwIP ставит в очередь, пока выясняет адрес следующего узла. |
| `dataptr`, `len`, `proto`, `proto_len`, `chksum_len`, `src_addr`, `dest_addr`, `c`, `src`, `dest` | Checksum читает len байтов dataptr либо pbuf; proto и адреса источника src/назначения dest задают pseudo-header, proto_len/chksum_len — полную и проверяемую длину в байтах. Chksum_copy копирует src в dst. ICMP c — код причины, src_addr/dest_addr — адреса сообщения. |

- [`net\acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L21277)

  **Форма вызова [`acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L21277):**

  ```lm2
  net\lwip\acd_netif_ip_addr_changed(input_netif input_old_addr input_new_addr)
  ```

  **Реализация C:** [acd.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-525)

  Источник: [acd.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-516) · [acd.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:21269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21269)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a0bb2cacd2331a24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L702)

  Создайте представление IP-подсети из адреса IP и дополнительной сетевой маски или количества bit.

  **Форма вызова [`apr_ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L702):**

  ```lm2
  net\apr\ipsubnet_create(input_ipsub input_ipstr input_mask_or_numbits input_p)
  ```

  **Реализация C:** [sockaddr.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-1132)

  Источник: [apr_network_io.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-690) · [apr_network_io.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-827) · [Адаптер LMX: net.lm2:690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-690)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ca6dfa9394dae105).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L201)

  Проверьте адрес IP в apr_sockaddr_t на соответствие предварительно созданному представлению IP-подсети.

  **Результат:** ненулевое значение, если адрес socket находится внутри подсети, 0 в противном случае

  **Форма вызова [`apr_ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L201):**

  ```lm2
  net\apr\ipsubnet_test(input_ipsub input_sa)
  ```

  **Реализация C:** [sockaddr.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-1198)

  Источник: [apr_network_io.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-832) · [Адаптер LMX: net.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-192) · [apr_network_io.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-839) · [Адаптер LMX: net.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_401e2c0c4bc33c57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L846)

  Проанализируйте имя хоста/адрес IP с идентификатором области и портом.

  **Форма вызова [`apr_parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L846):**

  ```lm2
  net\apr\parse_addr_port(input_addr input_scope_id input_port input_str input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Принимаются любые из следующих string:
  8080 (только номер порта) www.apache.org (только имя хоста) www.apache.org:8080 (имя хоста и номер порта) [fe80::1]:80          (IPv6 только числовая string адреса) [fe80::1%eth0] (числовая string адреса IPv6 и идентификатор области)

  Неверные string:
  (пустая string) [abc] (недопустимая string числового адреса IPv6)
  abc:65536 (неверный номер порта)

  Если идентификатор области не должен быть разрешен, проверьте наличие scope_id != NULL в дополнение к проверке кода возврата.  Если необходимо указать адрес/имя хоста, помимо проверки кода возврата проверьте наличие адреса == NULL.

  </details>

  **Реализация C:** [sockaddr.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-250)

  Источник: [apr_network_io.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-483) · [Адаптер LMX: net.lm2:829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-829) · [apr_network_io.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-513) · [Адаптер LMX: net.lm2:829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-829)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3560b40ebcad44fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L871)

  Посмотрите, эквивалентны ли address IP в двух address socket APR. Имеется соответствующая логика для сравнения address IPv6, сопоставленных с IPv4, с address IPv4.

  **Форма вызова [`apr_sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L871):**

  ```lm2
  net\apr\sockaddr_equal(input_addr1 input_addr2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value будет отличным от нуля, если address эквивалентны.

  </details>

  **Реализация C:** [sockaddr.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-949)

  Источник: [apr_network_io.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-781) · [Адаптер LMX: net.lm2:862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-862) · [apr_network_io.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-791) · [Адаптер LMX: net.lm2:862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-862)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_58e672ff480f8f50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L759)

  Скопируйте apr_sockaddr_t src в dst в пуле p.

  **Форма вызова [`apr_sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L759):**

  ```lm2
  net\apr\sockaddr_info_copy(input_dst input_src input_p)
  ```

  **Реализация C:** [sockaddr.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-705)

  Источник: [apr_network_io.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-434) · [Адаптер LMX: net.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-749) · [apr_network_io.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-440) · [Адаптер LMX: net.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d80d960e9f0a04e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L744)

  Создайте apr_sockaddr_t из имени хоста, семейства адресов и порта.

  **Форма вызова [`apr_sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L744):**

  ```lm2
  net\apr\sockaddr_info_get(input_sa input_hostname input_family input_port input_flags input_p)
  ```

  **Реализация C:** [sockaddr.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-644)

  Источник: [apr_network_io.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-403) · [Адаптер LMX: net.lm2:723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-723) · [apr_network_io.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-427) · [Адаптер LMX: net.lm2:723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-723)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_96ed36c6d182b4f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L808)

  Верните адрес IP (в format числовой string адреса) в адресе socket APR. APR выделит storage для адресной string IP из пула apr_sockaddr_t.

  **Форма вызова [`apr_sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L808):**

  ```lm2
  net\apr\sockaddr_ip_get(input_addr input_sockaddr)
  ```

  **Реализация C:** [sockaddr.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-173)

  Источник: [apr_network_io.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-763) · [Адаптер LMX: net.lm2:799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-799) · [apr_network_io.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-770) · [Адаптер LMX: net.lm2:799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-799)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3f1678c992562b53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L634)

  Запишите адрес IP (в format числовой string адреса) адреса socket APR `sockaddr` в buffer `buf` (размера `buflen`).

  **Форма вызова [`apr_sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L634):**

  ```lm2
  net\apr\sockaddr_ip_getbuf(input_buf input_buflen input_sockaddr)
  ```

  **Реализация C:** [sockaddr.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-118)

  Источник: [apr_network_io.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-773) · [Адаптер LMX: net.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-623) · [apr_network_io.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-778) · [Адаптер LMX: net.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6e3e8e77c218b581).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L882)

  Посмотрите, относится ли адрес IP в адресе socket APR к подстановочному адресу для семейства протоколов (например, INADDR_ANY для IPv4).

  **Форма вызова [`apr_sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L882):**

  ```lm2
  net\apr\sockaddr_is_wildcard(input_addr)
  ```

  <a id="worked-capi_97abe7954c805e0b"></a>
  **Пример на LMX · `apr_sockaddr_is_wildcard`**

  Сохраним ответ `sockaddr_is_wildcard` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := net\apr\sockaddr_is_wildcard(addr)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value будет отличным от нуля, если адрес инициализирован и является адресом с подстановочным знаком.

  </details>

  **Реализация C:** [sockaddr.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-968)

  Источник: [apr_network_io.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-794) · [Адаптер LMX: net.lm2:875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-875) · [apr_network_io.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-802) · [Адаптер LMX: net.lm2:875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-875)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_97abe7954c805e0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L670)

  Получите зону object локального адреса канала IPv6. И имя, и идентификатор могут быть NULL; в случае ошибок они не изменяются, если они не NULL.

  **Результат:** Возвращает APR_EBADIP для socket, отличного от IPv6, или socket без установленного идентификатора зоны, или другой ошибки, если интерфейс не может быть сопоставлен с именем.

  **Форма вызова [`apr_sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L670):**

  ```lm2
  net\apr\sockaddr_zone_get(input_sa input_name input_id input_p)
  ```

  **Реализация C:** [sockaddr.c:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-1270)

  Источник: [apr_network_io.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-455) · [Адаптер LMX: net.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-655) · [apr_network_io.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-466) · [Адаптер LMX: net.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ec8295c4ee12c188).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L215)

  Установите зону object локального адреса канала IPv6.

  **Результат:** Возвращает APR_EBADIP для socket, отличного от IPv6, или адреса IPv6, который не является локальным для канала.

  **Форма вызова [`apr_sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L215):**

  ```lm2
  net\apr\sockaddr_zone_set(input_sa input_zone_id)
  ```

  **Реализация C:** [sockaddr.c:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-1234)

  Источник: [apr_network_io.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-444) · [Адаптер LMX: net.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-206) · [apr_network_io.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-451) · [Адаптер LMX: net.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_472d2d2a84f1dbdf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L718)

  Вернуть адрес, связанный с socket; либо адрес, к которому socket привязан локально, либо адрес узла, к которому подключен socket.

  **Форма вызова [`apr_socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L718):**

  ```lm2
  net\apr\socket_addr_get(input_sa input_which input_sock)
  ```

  **Реализация C:** [sockaddr.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-219)

  Источник: [apr_network_io.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-751) · [Адаптер LMX: net.lm2:707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-707) · [apr_network_io.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-759) · [Адаптер LMX: net.lm2:707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3953c4beeffce1a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24313)

  проверьте, предоставил ли AutoIP netif->ip_addr

  **Результат:** 1, если AutoIP предоставил netif->ip_addr (в противном случае укажите BOUND),
  0

  **Форма вызова [`autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24313):**

  ```lm2
  net\lwip\autoip_supplied_address(input_netif)
  ```

  **Реализация C:** [autoip.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-363)

  Источник: [autoip.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-356) · [autoip.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:24306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24306)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0973d5e144689de5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L3742)

  **Форма вызова [`cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L3742):**

  ```lm2
  net\cute_net\cn_endpoint_equals(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_net.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4898) · [Адаптер LMX: net.lm2:3735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3735)

  Источник: [cute_net.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-279) · [Адаптер LMX: net.lm2:3735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3735)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_250538f5fde876c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L3967)

  **Форма вызова [`cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L3967):**

  ```lm2
  net\cute_net\cn_endpoint_init(input_endpoint input_address_and_port_string)
  ```

  **Реализация в заголовке:** [cute_net.h:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4817) · [Адаптер LMX: net.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3960)

  Источник: [cute_net.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-277) · [Адаптер LMX: net.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3960)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_6d407134d422aa73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_cute_endpoint"></a>
  **Разобрать адрес узла и сравнить конечные точки**

  Конечная точка — IP-адрес вместе с номером порта. Разберём 127.0.0.1:4000, затем преобразуем результат обратно в текст.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsCuteEndpoint:
      return: int
      run:
          net\cute_net\cn_endpoint_t: first
          net\cute_net\cn_endpoint_t: restored
          net\cute_net\cn_endpoint_t: other
          [128]char: text
          Standard\assert(net\cute_net\cn_endpoint_init(@first "127.0.0.1:4000") = 0)
          net\cute_net\cn_endpoint_to_string(first @text[0] 128)
          Standard\assert(Standard\strcmp(@text[0] "127.0.0.1:4000") = 0)
          Standard\assert(net\cute_net\cn_endpoint_init(@restored @text[0]) = 0 && net\cute_net\cn_endpoint_equals(first restored))
          Standard\assert(net\cute_net\cn_endpoint_init(@other "127.0.0.1:4001") = 0 && net\cute_net\cn_endpoint_equals(first other) = 0)
          Standard\assert(net\cute_net\cn_endpoint_init(@other "invalid") != 0)
          Standard\puts("endpoint = 127.0.0.1:4000; port change detected")
          return: 0
  ```

  Повторный разбор даёт равную конечную точку. Адрес с портом 4001 отличается, а недопустимый текст отвергается; сокеты не открываются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.lm3&lang=ru&ref=main#line-1)

- [`net\cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L3826)

  **Форма вызова [`cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L3826):**

  ```lm2
  net\cute_net\cn_endpoint_to_string(input_endpoint input_buffer input_buffer_size)
  ```

  **Реализация в заголовке:** [cute_net.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4858) · [Адаптер LMX: net.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3818)

  Источник: [cute_net.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3818)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5fe3b37bea1cc0a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24017)

  проверьте, предоставил ли DHCP netif->ip_addr

  **Результат:** 1, если DHCP предоставил netif->ip_addr (в противном случае указывается BOUND или RENEWING),
  0

  **Форма вызова [`dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24017):**

  ```lm2
  net\lwip\dhcp_supplied_address(input_netif)
  ```

  **Реализация C:** [dhcp.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-2000)

  Источник: [dhcp.c:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1993) · [dhcp.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:24010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24010)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_93dbb5f406e9aa92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19325)

  **Результат:** код возврата err_t.

  **Форма вызова [`dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19325):**

  ```lm2
  net\lwip\dns_gethostbyname(input_hostname input_addr input_found input_callback_arg)
  ```

  **Реализация C:** [dns.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1549)

  Источник: [dns.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1528) · [dns.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-109) · [Адаптер LMX: net.lm2:19311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19311)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e4f7865d3416b5a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19347)

  **Форма вызова [`dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19347):**

  ```lm2
  net\lwip\dns_gethostbyname_addrtype(input_hostname input_addr input_found input_callback_arg input_dns_addrtype)
  ```

  **Реализация C:** [dns.c:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1570)

  Источник: [dns.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1555) · [dns.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-111) · [Адаптер LMX: net.lm2:19330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19330)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5cff9e259752b40c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_init`](../../docs/core_catalog/bindings/net.lm2#L23618)

  Инициализируйте преобразователь: настройте плату UDP и настройте сервер по умолчанию (если установлен DNS_SERVER_ADDRESS).

  **Форма вызова [`dns_init`](../../docs/core_catalog/bindings/net.lm2#L23618):**

  ```lm2
  net\lwip\dns_init()
  ```

  **Реализация C:** [dns.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-315)

  Источник: [dns.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-310) · [dns.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f83a60215cff8134).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L19239)

  **Результат:** ERR_OK в случае успеха или ERR_MEM в случае ошибки memory.

  **Форма вызова [`dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L19239):**

  ```lm2
  net\lwip\dns_local_addhost(input_hostname input_addr)
  ```

  **Реализация C:** [dns.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-577)

  Источник: [dns.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-567) · [dns.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:19231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19231)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c76984ec56aba2ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L19453)

  **Результат:** количество записей в локальном списке хостов

  **Форма вызова [`dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L19453):**

  ```lm2
  net\lwip\dns_local_iterate(input_iterator_fn input_iterator_arg)
  ```

  **Реализация C:** [dns.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-440)

  Источник: [dns.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-431) · [dns.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:19445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19445)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d73eb5cd155531fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L19364)

  **Результат:** ERR_OK, если найден, ERR_ARG, если не найден.

  **Форма вызова [`dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L19364):**

  ```lm2
  net\lwip\dns_local_lookup(input_hostname input_addr input_dns_addrtype)
  ```

  **Реализация C:** [dns.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-477)

  Источник: [dns.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-463) · [dns.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:19352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19352)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8a623c2847d3d3d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L19251)

  **Результат:** количество удаленных записей

  **Форма вызова [`dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L19251):**

  ```lm2
  net\lwip\dns_local_removehost(input_hostname input_addr)
  ```

  **Реализация C:** [dns.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-541)

  Источник: [dns.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-530) · [dns.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:19243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19243)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_61c881fe49451eb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L23334)

  **Форма вызова [`dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L23334):**

  ```lm2
  net\lwip\dns_setserver(input_numdns input_dnsserver)
  ```

  **Реализация C:** [dns.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-361)

  Источник: [dns.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-353) · [dns.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-107) · [Адаптер LMX: net.lm2:23328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23328)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c4338fdbe8a7070d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L23625)

  Таймер клиента преобразователя DNS обрабатывает повторные попытки и timeout и должен вызываться каждые миллисекунды DNS_TMR_INTERVAL (по умолчанию каждую секунду).

  **Форма вызова [`dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L23625):**

  ```lm2
  net\lwip\dns_tmr()
  ```

  **Реализация C:** [dns.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-395)

  Источник: [dns.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-390) · [dns.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-106) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5c79c682a6d16b91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L8136)

  **Фрагмент исходного примера:**

  ```c

  static void onLine(dyad_Event *e) {
    char path[128];
    if (sscanf(e->data, "GET %127s", path) == 1) {
      /* Print request */
      printf("%s %s\n", dyad_getAddress(e->stream), path);
      /* Send header */
      dyad_writef(e->stream, "HTTP/1.1 200 OK\r\n\r\n");
      /* Handle request */
      if (!strcmp(path, "/")) {
        dyad_writef(e->stream, "<html><body><pre>"
                               "<a href='/date'>date</a><br>"
                               "<a href='/count'>count</a><br>"
  ```

  Для сервера нужен свободный порт TCP 8000. Примеры путей запроса — `/`, `/date`, `/count` и `/ip`. Лицензия примера — MIT.

  **Форма вызова [`dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L8136):**

  ```lm2
  net\dyad\dyad_getAddress(input_stream)
  ```

  **Реализация C:** [dyad.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1134)

  Источник: [dyad.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:8130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8130) · [httpserv.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_9017edee0747072a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:96 (dyad: dyad_getAddress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:8130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8130)

- [`net\enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L9139)

  Пытается выполнить обратный поиск field хоста в parameter адреса.

  **Результат:** имя хоста, заканчивающееся нулем, в hostName в случае успеха 0 в случае успеха < 0 в случае неудачи

  **Форма вызова [`enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L9139):**

  ```lm2
  net\enet\enet_address_get_host(input_address input_hostName input_nameLength)
  ```

  **Реализация C — варианты исходников:** [unix.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-192) · [win32.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-121)

  Источник: [enet.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-550) · [Адаптер LMX: net.lm2:9128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9128) · [enet.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-558) · [Адаптер LMX: net.lm2:9128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9128)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_19318b3d400c50b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:558 (enet: enet_address_get_host)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-558) · [Адаптер LMX: net.lm2:9128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9128)

- [`net\enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9148)

  Предоставляет печатную форму адреса IP, указанного в parameter адреса.

  **Результат:** имя хоста, заканчивающееся нулем, в hostName в случае успеха 0 в случае успеха < 0 в случае неудачи

  **Форма вызова [`enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9148):**

  ```lm2
  net\enet\enet_address_get_host_ip(input_address input_hostName input_nameLength)
  ```

  **Реализация C — варианты исходников:** [unix.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-172) · [win32.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-105)

  Источник: [enet.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:9128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9128) · [enet.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:9128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9128)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_1eef69c015e6b309).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:548 (enet: enet_address_get_host_ip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:9128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9128)

- [`net\enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L8759)

  Пытается разрешить хост, указанный в parameter hostName, и в случае успеха устанавливает field хоста в parameter адреса.

  **Результат:** 0 в случае успеха < 0 в случае сбоя адрес данного hostName в адресе в случае успеха

  **Форма вызова [`enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L8759):**

  ```lm2
  net\enet\enet_address_set_host(input_address input_hostName)
  ```

  **Реализация C — варианты исходников:** [unix.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-117) · [win32.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-90)

  Источник: [enet.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-530) · [Адаптер LMX: net.lm2:8749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8749) · [enet.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:8749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8749)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d6f0944f0ff4b699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:538 (enet: enet_address_set_host)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:8749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8749)

- [`net\enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L8768)

  Пытается проанализировать печатную форму адреса IP в parameter hostName и в случае успеха устанавливает field хоста в parameter адреса.

  **Результат:** 0 в случае успеха < 0 в случае сбоя адрес данного hostName в адресе в случае успеха

  **Форма вызова [`enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L8768):**

  ```lm2
  net\enet\enet_address_set_host_ip(input_address input_hostName)
  ```

  **Реализация C — варианты исходников:** [unix.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-104) · [win32.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-64)

  Источник: [enet.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-520) · [Адаптер LMX: net.lm2:8749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8749) · [enet.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-528) · [Адаптер LMX: net.lm2:8749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8749)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_23884bc6b11fd201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:528 (enet: enet_address_set_host_ip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-528) · [Адаптер LMX: net.lm2:8749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8749)

- [`net\enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L8628)

  **Форма вызова [`enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L8628):**

  ```lm2
  net\enet\enet_socket_get_address(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-273) · [win32.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-168)

  Источник: [enet.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-501) · [Адаптер LMX: net.lm2:8621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8621) · [unix.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-273)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_ce0122f343d445d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:501 (enet: enet_socket_get_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-501) · [Адаптер LMX: net.lm2:8621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8621)

- [`net\etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L21171)

  Находит (стабильную) пару адресов Ethernet/IP из таблицы ARP, используя интерфейс и index адреса IP.

  **Результат:** index таблицы, если найден, -1 в противном случае

  **Форма вызова [`etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L21171):**

  ```lm2
  net\lwip\etharp_find_addr(input_netif input_ipaddr input_eth_ret input_ip_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обратите внимание: address в таблице ARP указаны в сетевом порядке!

  </details>

  **Реализация C:** [etharp.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-584)

  Источник: [etharp.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-572) · [etharp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:21158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21158)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c3f08dbfcdbfa5b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L21626)

  Отправьте packet icmpv6 «превышено время» с явными address источника и назначения.

  **Форма вызова [`icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L21626):**

  ```lm2
  net\lwip\icmp6_time_exceeded_with_addrs(input_p input_c input_src_addr input_dest_addr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно использовать для отправки ответа через некоторое время после получения packet, для которого предназначен этот ответ. Предоставленные address источника и назначения используются в первую очередь для сохранения информации об их зоне.

  </details>

  **Реализация C:** [icmp6.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-273)

  Источник: [icmp6.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-257) · [icmp6.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-60) · [Адаптер LMX: net.lm2:21614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21614)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_76bca386e9de63b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L19440)

  inet_chksum:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L19440):**

  ```lm2
  net\lwip\inet_chksum(input_dataptr input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет контрольную сумму Интернета по участку memory. Используется в основном для IP и ICMP.

  </details>

  **Реализация C:** [inet_chksum.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-555)

  Источник: [inet_chksum.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-544) · [inet_chksum.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:19431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19431)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_222715dbd9a83724).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L24534)

  Вычислить контрольную сумму по цепочке pbufs (без псевдозаголовка, очень похоже на inet_chksum, используются только pbufs).

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L24534):**

  ```lm2
  net\lwip\inet_chksum_pbuf(input_p)
  ```

  **Реализация C:** [inet_chksum.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-568)

  Источник: [inet_chksum.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-560) · [inet_chksum.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:24527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24527)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4b69b2d2b7f21107).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22273)

  inet_chksum_pseudo:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22273):**

  ```lm2
  net\lwip\inet_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет псевдоинтернет-контрольную сумму IPv4, используемую TCP и UDP для цепочки pbuf.
  Ожидается, что address IP будут располагаться в сетевом byte order.

  </details>

  **Реализация C:** [inet_chksum.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-310)

  Источник: [inet_chksum.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-297) · [inet_chksum.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:22258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22258)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6821539add3ce2d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22336)

  inet_chksum_pseudo_partial:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22336):**

  ```lm2
  net\lwip\inet_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет псевдоинтернет-контрольную сумму IPv4, используемую TCP и UDP для цепочки pbuf.
  Ожидается, что address IP будут располагаться в сетевом byte order.

  </details>

  **Реализация C:** [inet_chksum.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-456)

  Источник: [inet_chksum.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-443) · [inet_chksum.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:22319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22319)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9ad56bd0a17e1c4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22314)

  ip_chksum_pseudo:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22314):**

  ```lm2
  net\lwip\ip_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет псевдоинтернет-контрольную сумму IPv4 или IPv6, используемую TCP и UDP для цепочки pbuf.
  Ожидается, что address IP будут располагаться в сетевом byte order.

  </details>

  **Реализация C:** [inet_chksum.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-379)

  Источник: [inet_chksum.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-366) · [inet_chksum.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:22299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22299)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7a55dff495418bef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22381)

  ip_chksum_pseudo_partial:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22381):**

  ```lm2
  net\lwip\ip_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет псевдоинтернет-контрольную сумму IPv4 или IPv6, используемую TCP и UDP для цепочки pbuf.

  </details>

  **Реализация C:** [inet_chksum.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-526)

  Источник: [inet_chksum.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-514) · [inet_chksum.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:22364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22364)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6955220926bd153e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L18791)

  Для обратной совместимости

  **Результат:** IP-адрес в порядке сети

  **Форма вызова [`ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L18791):**

  ```lm2
  net\lwip\ipaddr_addr(input_cp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Процедура интерпретации интернет-адресов Ascii.
  Возвращаемое значение находится в сетевом порядке.

  </details>

  **Реализация C:** [ip4_addr.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-123)

  Источник: [ip4_addr.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-115) · [ip4_addr.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-210) · [Адаптер LMX: net.lm2:18784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18784)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8c66d3294d16a594).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L19295)

  **Результат:** 1 в случае успеха, 0 в случае ошибки.

  **Форма вызова [`ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L19295):**

  ```lm2
  net\lwip\ipaddr_aton(input_cp input_addr)
  ```

  **Реализация C:** [ip.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-123)

  Источник: [ip.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-113) · [ip_addr.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-265) · [Адаптер LMX: net.lm2:19287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19287)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9a9dfc7aa76bbcda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23994)

  **Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

  **Форма вызова [`ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23994):**

  ```lm2
  net\lwip\ipaddr_ntoa(input_addr)
  ```

  **Реализация C:** [ip.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-79)

  Источник: [ip.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-70) · [ip_addr.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-263) · [Адаптер LMX: net.lm2:23988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23988)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_344b542a49ed64dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20085)

  **Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

  **Форма вызова [`ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20085):**

  ```lm2
  net\lwip\ipaddr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **Реализация C:** [ip.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-101)

  Источник: [ip.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-91) · [ip_addr.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-264) · [Адаптер LMX: net.lm2:20075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20075)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_09f3c6eb32f33055).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L19885)

  Безопасно, но медленно: сначала позвоните MEMCPY, затем позвоните LWIP_CHKSUM. В архитектурах с большими cache данные могут все еще находиться в cache при формировании контрольной суммы после копирования.

  **Форма вызова [`lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L19885):**

  ```lm2
  net\lwip\lwip_chksum_copy(input_dst input_src input_len)
  ```

  **Реализация C:** [inet_chksum.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-603)

  Источник: [inet_chksum.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-598) · [inet_chksum.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:19874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19874)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1bf8dd8d9281e989).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L18809)

  **Форма вызова [`lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L18809):**

  ```lm2
  net\lwip\lwip_gethostbyname(input_name)
  ```

  Источник: [netdb.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:18804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18804)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1d8db589e4f5f93e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L19397)

  **Форма вызова [`lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L19397):**

  ```lm2
  net\lwip\lwip_gethostbyname_r(input_name input_ret input_buf input_buflen input_result input_h_errnop)
  ```

  Источник: [netdb.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:19382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19382)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a3b7790af57db46f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L19497)

  **Форма вызова [`lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L19497):**

  ```lm2
  net\lwip\lwip_inet_ntop(input_af input_src input_dst input_size)
  ```

  Источник: [sockets.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-627) · [Адаптер LMX: net.lm2:19486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19486)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b7dca365e3fd5af9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L19481)

  **Форма вызова [`lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L19481):**

  ```lm2
  net\lwip\lwip_inet_pton(input_af input_src input_dst)
  ```

  Источник: [sockets.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-628) · [Адаптер LMX: net.lm2:19472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19472)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a77c357e5dea907a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L21448)

  packet должен быть передан в определенный пункт назначения IPv6 на определенном интерфейсе. Проверьте, сможем ли мы найти аппаратный адрес следующего перехода, который будет использоваться для packet. Если да, сообщите аппаратный адрес вызывающему абоненту, который должен использовать его для немедленной отправки packet. В противном случае поставьте packet в очередь для последующей передачи, проверяя аппаратный адрес, если это возможно.

  **Результат:** - ERR_OK в случае успеха, ERR_RTE, если для packet не найден маршрут, или ERR_MEM, если нехватка memory вообще запрещает отправку packet.

  **Форма вызова [`nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L21448):**

  ```lm2
  net\lwip\nd6_get_next_hop_addr_or_queue(input_netif input_q input_ip6addr input_hwaddrp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Таким образом, эта function возвращает один из трех возможных результатов:

  - ERR_OK с кодом, отличным от NULL 'hwaddrp': , вызывающий абонент должен отправить packet сейчас.
  - ERR_OK с NULL 'hwaddrp':  — packet поставлен в очередь на позднее время.
  - не ERR_OK: что-то пошло не так; переслать ошибку вверх по stack.

  </details>

  **Реализация C:** [nd6.c:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2299)

  Источник: [nd6.c:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2276) · [nd6.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:21430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21430)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7f5410867428691d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L20724)

  Получите type сетевого подключения (в виде перечисления netconn_type).

  **Форма вызова [`netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L20724):**

  ```lm2
  net\lwip\netconn_getaddr(input_conn input_addr input_port input_local)
  ```

  Источник: [api.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:20712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20712) · [api.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:20712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20712)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ec0679517a7e4df3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19306)

  **Форма вызова [`netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19306):**

  ```lm2
  net\lwip\netconn_gethostbyname(input_name input_addr)
  ```

  Источник: [api.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-364) · [Адаптер LMX: net.lm2:19299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19299)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_339aae79c03bb8cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19377)

  **Форма вызова [`netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19377):**

  ```lm2
  net\lwip\netconn_gethostbyname_addrtype(input_name input_addr input_dns_addrtype)
  ```

  Источник: [api.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-361) · [Адаптер LMX: net.lm2:19368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19368)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_eaa14f0b84bae02e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L20973)

  **Форма вызова [`netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L20973):**

  ```lm2
  net\lwip\netif_add_noaddr(input_netif input_state input_init input_input)
  ```

  **Реализация C:** [netif.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-250)

  Источник: [netif.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-431) · [Адаптер LMX: net.lm2:20962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20962)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8f38614b7a99fd66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:431 (lwip: netif_add_noaddr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-431) · [Адаптер LMX: net.lm2:20962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20962)

- [`net\netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21153)

  **Форма вызова [`netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21153):**

  ```lm2
  net\lwip\netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
  ```

  **Реализация C:** [netif.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-681)

  Источник: [netif.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-670) · [netif.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-437) · [Адаптер LMX: net.lm2:21143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21143)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f65d1973a0cb9b82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:437 (lwip: netif_set_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-437) · [Адаптер LMX: net.lm2:21143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21143)

- [`net\netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L21070)

  **Форма вызова [`netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L21070):**

  ```lm2
  net\lwip\netif_set_ipaddr(input_netif input_ipaddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вызовите netif_set_addr(), если вы также хотите изменить маску сети и шлюз по умолчанию.

  </details>

  **Реализация C:** [netif.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-523)

  Источник: [netif.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-512) · [netif.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-453) · [Адаптер LMX: net.lm2:21064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21064)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9269998fdd5a4e05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:453 (lwip: netif_set_ipaddr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-453) · [Адаптер LMX: net.lm2:21064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21064)

- [`net\netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21139)

  **Форма вызова [`netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21139):**

  ```lm2
  net\lwip\netifapi_netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
  ```

  Источник: [netifapi.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:21128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21128)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_08a0c12a16e9916c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L24005)

  Эта function вызывается из netif.c при изменении адреса.

  **Форма вызова [`udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L24005):**

  ```lm2
  net\lwip\udp_netif_ip_addr_changed(input_old_addr input_new_addr)
  ```

  **Реализация C:** [udp.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1288)

  Источник: [udp.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1283) · [udp.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:23998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23998)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4392af4e2680d76b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_250538f5fde876c0"></a>
#### Пример на LMX · `cn_endpoint_equals`

Две записи содержат один адрес IPv4 `127.0.0.1` и порт 4000. Проверим, обозначают ли они одну точку подключения.

```lm2
SameEndpoint:
    net\cute_net\cn_endpoint_t: original
    net\cute_net\cn_endpoint_t: copyOfEndpoint
    return: int
    run:
        return: net\cute_net\cn_endpoint_equals(original copyOfEndpoint)
```

Результат 1 показывает, что адрес и порт совпали. Открывать соединение для сравнения не требуется.

[`cn_endpoint_equals`](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_250538f5fde876c0) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2#L50) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2#L64)

**Практические примеры**

- [Разобрать адрес узла и сравнить конечные точки](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#scenario-more_systems_cute_endpoint)

### Разрешение имён

Имена узлов и сервисов сопоставляются сетевым адресам и портам.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `local`, `addr`, `port` | Get_tcp_addrinfo читает соединение; local выбирает локальную или удалённую сторону, addr/port получают её адрес и порт. |
| `buf`, `len`, `cont`, `hostname`, `sa`, `flags`, `sockaddr`, `servname` | GetHostname записывает локальное имя в buf ёмкостью len байтов; cont — pool APR. GetNameInfo возвращает hostname по sa; GetServByName устанавливает порт sockaddr по имени службы servname. |
| `nodename`, `hints`, `res`, `ai` | GetAddrInfo получает имя узла/службы и ограничения hints, возвращает список через res; FreeAddrInfo освобождает этот список ai. |
| `numdns` | Индекс настроенного DNS-сервера, адрес которого возвращается. |

- [`net\altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L20413)

  **Форма вызова [`altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L20413):**

  ```lm2
  net\lwip\altcp_get_tcp_addrinfo(input_conn input_local input_addr input_port)
  ```

  **Реализация C:** [altcp.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-478)

  Источник: [altcp.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:20402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20402)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2020d0728e621c37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:129 (lwip: altcp_get_tcp_addrinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:20402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20402)

- [`net\gethostname`](../../docs/core_catalog/bindings/net.lm2#L650)

  Получить имя текущей машины. Если buffer недостаточно велик, будет возвращена ошибка.

  **Форма вызова [`apr_gethostname`](../../docs/core_catalog/bindings/net.lm2#L650):**

  ```lm2
  net\apr\gethostname(input_buf input_len input_cont)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-132) · [unix/sockopt.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-389) · [win32/sockopt.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-289)

  Источник: [apr_network_io.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-519) · [Адаптер LMX: net.lm2:639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-639) · [apr_network_io.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-527) · [Адаптер LMX: net.lm2:639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-639)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e8566fa2a5ac576).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L824)

  Найдите имя хоста по apr_sockaddr_t. Результаты могут значительно различаться на разных платформах при обработке address socket с подстановочными знаками.

  **Форма вызова [`apr_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L824):**

  ```lm2
  net\apr\getnameinfo(input_hostname input_sa input_flags)
  ```

  **Реализация C:** [sockaddr.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-741)

  Источник: [apr_network_io.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-471) · [Адаптер LMX: net.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-813) · [apr_network_io.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-479) · [Адаптер LMX: net.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-813)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e2d93950766f3614).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\getservbyname`](../../docs/core_catalog/bindings/net.lm2#L227)

  Учитывая apr_sockaddr_t и имя службы, установите порт для службы.

  **Форма вызова [`apr_getservbyname`](../../docs/core_catalog/bindings/net.lm2#L227):**

  ```lm2
  net\apr\getservbyname(input_sockaddr input_servname)
  ```

  **Реализация C:** [sockaddr.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-871)

  Источник: [apr_network_io.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-812) · [Адаптер LMX: net.lm2:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-219) · [apr_network_io.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-817) · [Адаптер LMX: net.lm2:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ff63549b30fa3571).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L25473)

  **Результат:** IP адрес индексируемого сервера DNS или "ip_addr_any", если сервер DNS не настроен.

  **Форма вызова [`dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L25473):**

  ```lm2
  net\lwip\dns_getserver(input_numdns)
  ```

  <a id="worked-capi_4e688b14f5cd2869"></a>
  **Пример на LMX · `dns_getserver`**

  Сохраним адрес, возвращённый `dns_getserver`, и проверим его перед обращением к данным.

  ```lm2
  const: @net\lwip\ip_addr_t: address := net\lwip\dns_getserver(numdns)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [dns.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-381)

  Источник: [dns.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-372) · [dns.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:25467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25467)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4e688b14f5cd2869).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L24057)

  **Форма вызова [`lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L24057):**

  ```lm2
  net\lwip\lwip_freeaddrinfo(input_ai)
  ```

  Источник: [netdb.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:24053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24053)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c9bfdff3aee62e42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L19171)

  **Форма вызова [`lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L19171):**

  ```lm2
  net\lwip\lwip_getaddrinfo(input_nodename input_servname input_hints input_res)
  ```

  Источник: [netdb.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:19159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19159)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1ef9855c36a9876f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L22594)

  **Форма вызова [`tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L22594):**

  ```lm2
  net\lwip\tcp_tcp_get_tcp_addrinfo(input_pcb input_local input_addr input_port)
  ```

  **Реализация C:** [tcp.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2370)

  Источник: [tcp.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22583)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_215dd4f45f215147).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Адреса IPv4

Семейство работает с числовым адресом IPv4, его строковой формой и маской подсети.

| Аргументы | Назначение и применение |
| --- | --- |
| `cp`, `addr` | Aton разбирает строку cp в addr; ntoa читает addr и возвращает его текст. Broadcast-проверка получает адрес числом. |
| `buf`, `buflen` | Выходная строка IPv4 и её ёмкость в байтах, включая завершающий NUL. |
| `netmask`, `netif` | Netmask — проверяемая маска IPv4; netif задаёт контекст интерфейса для проверки broadcast-адреса. |

- [`net\ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L23234)

  Определите, является ли адрес широковещательным адресом на сетевом интерфейсе.

  **Результат:** возвращает ненулевое значение, если адрес является широковещательным адресом

  **Форма вызова [`ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L23234):**

  ```lm2
  net\lwip\ip4_addr_isbroadcast_u32(input_addr input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в ip4_addr_eq.

  </details>

  **Реализация C:** [ip4_addr.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-58)

  Источник: [ip4_addr.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-50) · [ip4_addr.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:23225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23225)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3727d2e819510fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L25403)

  Проверяет, действительна ли сетевая маска (начиная с единиц, затем только с нулей)

  **Результат:** 1, если сетевая маска действительна, 0, если нет.

  **Форма вызова [`ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L25403):**

  ```lm2
  net\lwip\ip4_addr_netmask_valid(input_netmask)
  ```

  **Реализация C:** [ip4_addr.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-93)

  Источник: [ip4_addr.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-87) · [ip4_addr.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-163) · [Адаптер LMX: net.lm2:25396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25396)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d07e10ad3700a329).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19267)

  Проверьте, является ли "cp" допустимым ascii-представлением интернет-адреса, и преобразуйте его в двоичный адрес. Возвращает 1, если адрес действителен, и 0, если нет. Это заменяет inet_addr, return value которого не позволяет отличить ошибку от локального широковещательного адреса.

  **Результат:** 1, если cp можно преобразовать в addr, 0 в случае ошибки

  **Форма вызова [`ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19267):**

  ```lm2
  net\lwip\ip4addr_aton(input_cp input_addr)
  ```

  **Реализация C:** [ip4_addr.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-145)

  Источник: [ip4_addr.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-133) · [ip4_addr.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-214) · [Адаптер LMX: net.lm2:19256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19256)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0810ebfd7bd991e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

  <a id="scenario-more_systems_lwip_ipv4_text"></a>
  **Разобрать IPv4-адрес и проверить маску сети**

  Преобразуем адрес 192.0.2.25 из текста и обратно. Маска IPv4 допустима, когда её единичные биты образуют непрерывный префикс.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsLwipIpv4Text:
      return: int
      run:
          net\lwip\ip4_addr_t: address
          net\lwip\ip4_addr_t: mask
          [16]char: text
          Standard\assert(net\lwip\ip4addr_aton("192.0.2.25" @address))
          Standard\assert(net\lwip\ip4addr_ntoa_r(@address @text[0] 16) = @text[0])
          Standard\assert(Standard\strcmp(@text[0] "192.0.2.25") = 0)
          Standard\assert(net\lwip\ip4addr_aton("255.255.255.0" @mask) && net\lwip\ip4_addr_netmask_valid(mask\addr))
          Standard\assert(net\lwip\ip4addr_aton("255.0.255.0" @mask) && net\lwip\ip4_addr_netmask_valid(mask\addr) = 0)
          Standard\assert(net\lwip\ip4addr_aton("300.0.0.1" @address) = 0)
          Standard\puts("IPv4 preserved; /24 mask valid; broken mask rejected")
          return: 0
  ```

  Адрес сохраняется, маска 255.255.255.0 допустима, а 255.0.255.0 — нет. Для этих операций сетевой интерфейс не требуется.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_lwip_ipv4_text.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_lwip_ipv4_text.lm3&lang=ru&ref=main#line-1)

- [`net\ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23855)

  возвращает ptr в статический buffer; не реентерабельный!

  **Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

  **Форма вызова [`ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23855):**

  ```lm2
  net\lwip\ip4addr_ntoa(input_addr)
  ```

  <a id="worked-capi_02c15d2561ad512e"></a>
  **Пример на LMX · `ip4addr_ntoa`**

  Сохраним адрес, возвращённый `ip4addr_ntoa`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := net\lwip\ip4addr_ntoa(addr)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразуйте числовой адрес IP в десятичное представление ASCII, разделенное точками.
  возвращает ptr в статический buffer; не реентерабельный!

  </details>

  **Реализация C:** [ip4_addr.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-269)

  Источник: [ip4_addr.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-260) · [ip4_addr.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-215) · [Адаптер LMX: net.lm2:23848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23848)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_02c15d2561ad512e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20011)

  То же, что ip4addr_ntoa, но реентерабельно, поскольку используется buffer, предоставленный пользователем.

  **Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

  **Форма вызова [`ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20011):**

  ```lm2
  net\lwip\ip4addr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **Реализация C:** [ip4_addr.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-285)

  Источник: [ip4_addr.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-275) · [ip4_addr.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-217) · [Адаптер LMX: net.lm2:20000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20000)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_af029e02368b0c3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_d07e10ad3700a329"></a>
#### Пример на LMX · `ip4_addr_netmask_valid`

Проверим маску IPv4 `255.255.255.255`. Все её 32 бита равны единице.

```lm2
SingleAddressMask:
    return: net\lwip\u8_t
    run:
        net\lwip\u32_t: mask := 0xFFFFFFFF
        return: net\lwip\ip4_addr_netmask_valid(mask)
```

Результат 1 означает, что маска допустима. Свободных битов адреса не осталось, поэтому маска выделяет один адрес.

[`ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d07e10ad3700a329) · [Исходные данные](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2#L60)

**Практические примеры**

- [Разобрать IPv4-адрес и проверить маску сети](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#scenario-more_systems_lwip_ipv4_text)

### Адреса IPv6

Семейство работает с адресами IPv6, их строковой формой и состоянием на интерфейсе.

| Аргументы | Назначение и применение |
| --- | --- |
| `cp`, `addr`, `buf`, `buflen` | Aton читает cp и записывает IPv6 в addr. Ntoa читает addr; вариант _r пишет текст в buf ёмкостью buflen байтов. |
| `netif`, `ip6addr`, `dest`, `chosen_idx`, `addr_idx`, `addr6`, `state` | Netif выбирает интерфейс. Add_ip6_address добавляет ip6addr и возвращает слот через chosen_idx; addr_idx выбирает слот для установки addr6 или state. Select_source_address подбирает адрес отправителя для dest. |
| `from_mac_48bit`, `i0`, `i1`, `i2`, `i3` | From_mac_48bit выбирает построение link-local адреса из 48-битного MAC. I0…i3 задают четыре слова IPv6-адреса при установке по частям. |
| `p`, `proto`, `proto_len`, `chksum_len`, `src` | P содержит проверяемое сообщение; src/dest и proto формируют IPv6 pseudo-header. Proto_len — длина сообщения, chksum_len — проверяемая часть, в байтах. |

- [`net\ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22294)

  Вычисляет контрольную сумму с помощью псевдозаголовка IPv6, используемого TCP и UDP для цепочки pbuf. Ожидается, что address IPv6 будут располагаться в сетевом byte order.

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22294):**

  ```lm2
  net\lwip\ip6_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  **Реализация C:** [inet_chksum.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-343)

  Источник: [inet_chksum.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-331) · [inet_chksum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:22278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22278)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e385a4a49b4694fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22359)

  Вычисляет контрольную сумму с помощью псевдозаголовка IPv6, используемого TCP и UDP для цепочки pbuf. Ожидается, что address IPv6 будут располагаться в сетевом byte order. Будет вычисляться только для части payload.

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22359):**

  ```lm2
  net\lwip\ip6_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  **Реализация C:** [inet_chksum.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-491)

  Источник: [inet_chksum.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-477) · [inet_chksum.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22341)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed5b1a38749aa87e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L21217)

  **Результат:** наиболее подходящий адрес источника или NULL, если подходящий адрес источника не найден.

  **Форма вызова [`ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L21217):**

  ```lm2
  net\lwip\ip6_select_source_address(input_netif input_dest)
  ```

  **Реализация C:** [ip6.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-283)

  Источник: [ip6.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-257) · [ip6.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:21209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21209)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_30e35ffc503bc459).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19282)

  Проверьте, является ли "cp" допустимым ascii-представлением адреса IPv6, и преобразуйте его в двоичный адрес. Возвращает 1, если адрес действителен, и 0, если нет.

  **Результат:** 1, если cp можно преобразовать в addr, 0 в случае ошибки

  **Форма вызова [`ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19282):**

  ```lm2
  net\lwip\ip6addr_aton(input_cp input_addr)
  ```

  **Реализация C:** [ip6_addr.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-72)

  Источник: [ip6_addr.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-62) · [ip6_addr.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:19272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19272)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ac074ebf4a5a8a4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23923)

  возвращает ptr в статический buffer; не реентерабельный!

  **Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

  **Форма вызова [`ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23923):**

  ```lm2
  net\lwip\ip6addr_ntoa(input_addr)
  ```

  <a id="worked-capi_fbb2e1839d1607d5"></a>
  **Пример на LMX · `ip6addr_ntoa`**

  Сохраним адрес, возвращённый `ip6addr_ntoa`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := net\lwip\ip6addr_ntoa(addr)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразуйте числовой адрес IPv6 в представление ASCII.
  возвращает ptr в статический buffer; не реентерабельный!

  </details>

  **Реализация C:** [ip6_addr.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-218)

  Источник: [ip6_addr.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-209) · [ip6_addr.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-360) · [Адаптер LMX: net.lm2:23916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23916)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fbb2e1839d1607d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20056)

  То же, что ipaddr_ntoa, но реентерабельно, поскольку используется buffer, предоставляемый пользователем.

  **Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

  **Форма вызова [`ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20056):**

  ```lm2
  net\lwip\ip6addr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **Реализация C:** [ip6_addr.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-234)

  Источник: [ip6_addr.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-224) · [ip6_addr.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-362) · [Адаптер LMX: net.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20045)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_592b33c7fe421852).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L21264)

  **Форма вызова [`netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L21264):**

  ```lm2
  net\lwip\netif_add_ip6_address(input_netif input_ip6addr input_chosen_idx)
  ```

  **Реализация C:** [netif.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1621)

  Источник: [netif.c:1610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1610) · [netif.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-542) · [Адаптер LMX: net.lm2:21255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21255)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_158dcf23e8be74fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:542 (lwip: netif_add_ip6_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-542) · [Адаптер LMX: net.lm2:21255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21255)

- [`net\netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L21520)

  **Форма вызова [`netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L21520):**

  ```lm2
  net\lwip\netif_create_ip6_linklocal_address(input_netif input_from_mac_48bit)
  ```

  **Реализация C:** [netif.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1553)

  Источник: [netif.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1544) · [netif.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-541) · [Адаптер LMX: net.lm2:21513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21513)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9d7272d93c0cf265).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:541 (lwip: netif_create_ip6_linklocal_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-541) · [Адаптер LMX: net.lm2:21513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21513)

- [`net\netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L21250)

  Проверяет, присутствует ли конкретный локальный адрес в netif, и возвращает его index. В зависимости от его состояния он может быть назначен или не назначен интерфейсу (согласно терминологии RFC).

  **Результат:** >= 0: адрес найден, это его index -1: адрес не найден в этом нетифе

  **Форма вызова [`netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L21250):**

  ```lm2
  net\lwip\netif_get_ip6_addr_match(input_netif input_ip6addr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Данный адрес может быть зонирован или не зонирован (т. е. иметь index зоны, отличный от IP6_NO_ZONE). Если адрес зонирован, он должен иметь правильную зону для данного нетифа, иначе совпадение не будет найдено.

  </details>

  **Реализация C:** [netif.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1520)

  Источник: [netif.c:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1505) · [netif.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:21240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21240)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7b60527f0073ecca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:540 (lwip: netif_get_ip6_addr_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:21240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21240)

- [`net\netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L21461)

  **Форма вызова [`netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L21461):**

  ```lm2
  net\lwip\netif_ip6_addr_set(input_netif input_addr_idx input_addr6)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вызовите netif_ip6_addr_set_state(), чтобы установить действительный/желательный адрес.

  </details>

  **Реализация C:** [netif.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1370)

  Источник: [netif.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1359) · [netif.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-534) · [Адаптер LMX: net.lm2:21453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21453)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_83bfd2befb82d702).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:536 (lwip: netif_ip6_addr_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-536) · [Адаптер LMX: net.lm2:21453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21453)

- [`net\netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L21481)

  Измените IPv6-адрес сетевого интерфейса (внутренняя версия 4 * u32_t)).

  **Форма вызова [`netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L21481):**

  ```lm2
  net\lwip\netif_ip6_addr_set_parts(input_netif input_addr_idx input_i0 input_i1 input_i2 input_i3)
  ```

  **Реализация C:** [netif.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1392)

  Источник: [netif.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1381) · [netif.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-537) · [Адаптер LMX: net.lm2:21466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21466)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f165209ce296f021).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:537 (lwip: netif_ip6_addr_set_parts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-537) · [Адаптер LMX: net.lm2:21466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21466)

- [`net\netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L21508)

  **Форма вызова [`netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L21508):**

  ```lm2
  net\lwip\netif_ip6_addr_set_state(input_netif input_addr_idx input_state)
  ```

  **Реализация C:** [netif.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1449)

  Источник: [netif.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1438) · [netif.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-539) · [Адаптер LMX: net.lm2:21500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21500)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8a800cd23640b783).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:539 (lwip: netif_ip6_addr_set_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-539) · [Адаптер LMX: net.lm2:21500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21500)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
