# Адреса и разрешение имён

Адреса и разрешение имён — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `net`.

Адрес включает IP и, для транспортного соединения, порт. Эти методы переводят адреса между строкой и структурным представлением, сопоставляют их и проверяют принадлежность подсети. Разрешение имени может требовать отдельного сетевого запроса.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3640) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18605) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L7832) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_enet.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8191) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net.acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L20956)

  **Форма вызова [`acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L20956):**

  ```lm2
  net.lwip\acd_netif_ip_addr_changed(input_netif input_old_addr input_new_addr)
  ```

  **Реализация C:** [acd.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-525)

  Источник: [acd.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-516) · [acd.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-100) · [LMX adapter: net.lm2:20949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20949)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a0bb2cacd2331a24).

  <a id="reading-method-capi_a0bb2cacd2331a24"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L695)

  Создайте представление IP-подсети из адреса IP и дополнительной сетевой маски или количества bit.

  **Форма вызова [`apr_ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L695):**

  ```lm2
  net.apr\ipsubnet_create(input_ipsub input_ipstr input_mask_or_numbits input_p)
  ```

  **Реализация C:** [sockaddr.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-1132)

  Источник: [apr_network_io.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-819) · [LMX adapter: net.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-684) · [apr_network_io.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-827) · [LMX adapter: net.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ca6dfa9394dae105).

  <a id="reading-method-capi_ca6dfa9394dae105"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`net.ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L201)

  Проверьте адрес IP в apr_sockaddr_t на соответствие предварительно созданному представлению IP-подсети.

  **Результат:** ненулевое значение, если адрес socket находится внутри подсети, 0 в противном случае

  **Форма вызова [`apr_ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L201):**

  ```lm2
  net.apr\ipsubnet_test(input_ipsub input_sa)
  ```

  **Реализация C:** [sockaddr.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-1198)

  Источник: [apr_network_io.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-832) · [LMX adapter: net.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-192) · [apr_network_io.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-839) · [LMX adapter: net.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_401e2c0c4bc33c57).

  <a id="reading-method-capi_401e2c0c4bc33c57"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`net.parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L836)

  Проанализируйте имя хоста/адрес IP с идентификатором области и портом.

  **Форма вызова [`apr_parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L836):**

  ```lm2
  net.apr\parse_addr_port(input_addr input_scope_id input_port input_str input_p)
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

  Источник: [apr_network_io.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-483) · [LMX adapter: net.lm2:820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-820) · [apr_network_io.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-513) · [LMX adapter: net.lm2:820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-820)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3560b40ebcad44fd).

  <a id="reading-method-capi_3560b40ebcad44fd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`net.sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L860)

  Посмотрите, эквивалентны ли address IP в двух address socket APR. Имеется соответствующая логика для сравнения address IPv6, сопоставленных с IPv4, с address IPv4.

  **Форма вызова [`apr_sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L860):**

  ```lm2
  net.apr\sockaddr_equal(input_addr1 input_addr2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value будет отличным от нуля, если address эквивалентны.

  </details>

  **Реализация C:** [sockaddr.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-949)

  Источник: [apr_network_io.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-781) · [LMX adapter: net.lm2:852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-852) · [apr_network_io.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-791) · [LMX adapter: net.lm2:852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-852)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_58e672ff480f8f50).

  <a id="reading-method-capi_58e672ff480f8f50"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L752)

  Скопируйте apr_sockaddr_t src в dst в пуле p.

  **Форма вызова [`apr_sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L752):**

  ```lm2
  net.apr\sockaddr_info_copy(input_dst input_src input_p)
  ```

  **Реализация C:** [sockaddr.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-705)

  Источник: [apr_network_io.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-434) · [LMX adapter: net.lm2:742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-742) · [apr_network_io.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-440) · [LMX adapter: net.lm2:742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-742)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d80d960e9f0a04e5).

  <a id="reading-method-capi_d80d960e9f0a04e5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L737)

  Создайте apr_sockaddr_t из имени хоста, семейства адресов и порта.

  **Форма вызова [`apr_sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L737):**

  ```lm2
  net.apr\sockaddr_info_get(input_sa input_hostname input_family input_port input_flags input_p)
  ```

  **Реализация C:** [sockaddr.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-644)

  Источник: [apr_network_io.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-403) · [LMX adapter: net.lm2:716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-716) · [apr_network_io.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-427) · [LMX adapter: net.lm2:716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_96ed36c6d182b4f9).

  <a id="reading-method-capi_96ed36c6d182b4f9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L799)

  Верните адрес IP (в format числовой string адреса) в адресе socket APR. APR выделит storage для адресной string IP из пула apr_sockaddr_t.

  **Форма вызова [`apr_sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L799):**

  ```lm2
  net.apr\sockaddr_ip_get(input_addr input_sockaddr)
  ```

  **Реализация C:** [sockaddr.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-173)

  Источник: [apr_network_io.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-763) · [LMX adapter: net.lm2:790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-790) · [apr_network_io.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-770) · [LMX adapter: net.lm2:790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3f1678c992562b53).

  <a id="reading-method-capi_3f1678c992562b53"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L628)

  Запишите адрес IP (в format числовой string адреса) адреса socket APR `sockaddr` в buffer `buf` (размера `buflen`).

  **Форма вызова [`apr_sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L628):**

  ```lm2
  net.apr\sockaddr_ip_getbuf(input_buf input_buflen input_sockaddr)
  ```

  **Реализация C:** [sockaddr.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-118)

  Источник: [apr_network_io.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-773) · [LMX adapter: net.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-617) · [apr_network_io.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-778) · [LMX adapter: net.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-617)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6e3e8e77c218b581).

  <a id="reading-method-capi_6e3e8e77c218b581"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L871)

  Посмотрите, относится ли адрес IP в адресе socket APR к подстановочному адресу для семейства протоколов (например, INADDR_ANY для IPv4).

  **Форма вызова [`apr_sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L871):**

  ```lm2
  net.apr\sockaddr_is_wildcard(input_addr)
  ```

  <a id="worked-capi_97abe7954c805e0b"></a>
  **Пример на LMX · `apr_sockaddr_is_wildcard`**

  Сохраним ответ `sockaddr_is_wildcard` и отметим его в счётчике истинных ответов.

  ```lm2
  int:
      matches := 0, flag := net.apr\sockaddr_is_wildcard(addr)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value будет отличным от нуля, если адрес инициализирован и является адресом с подстановочным знаком.

  </details>

  **Реализация C:** [sockaddr.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-968)

  Источник: [apr_network_io.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-794) · [LMX adapter: net.lm2:864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-864) · [apr_network_io.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-802) · [LMX adapter: net.lm2:864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-864)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_97abe7954c805e0b).

  <a id="reading-method-capi_97abe7954c805e0b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L664)

  Получите зону object локального адреса канала IPv6. И имя, и идентификатор могут быть NULL; в случае ошибок они не изменяются, если они не NULL.

  **Результат:** Возвращает APR_EBADIP для socket, отличного от IPv6, или socket без установленного идентификатора зоны, или другой ошибки, если интерфейс не может быть сопоставлен с именем.

  **Форма вызова [`apr_sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L664):**

  ```lm2
  net.apr\sockaddr_zone_get(input_sa input_name input_id input_p)
  ```

  **Реализация C:** [sockaddr.c:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-1270)

  Источник: [apr_network_io.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-455) · [LMX adapter: net.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-649) · [apr_network_io.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-466) · [LMX adapter: net.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ec8295c4ee12c188).

  <a id="reading-method-capi_ec8295c4ee12c188"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L215)

  Установите зону object локального адреса канала IPv6.

  **Результат:** Возвращает APR_EBADIP для socket, отличного от IPv6, или адреса IPv6, который не является локальным для канала.

  **Форма вызова [`apr_sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L215):**

  ```lm2
  net.apr\sockaddr_zone_set(input_sa input_zone_id)
  ```

  **Реализация C:** [sockaddr.c:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-1234)

  Источник: [apr_network_io.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-444) · [LMX adapter: net.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-206) · [apr_network_io.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-451) · [LMX adapter: net.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_472d2d2a84f1dbdf).

  <a id="reading-method-capi_472d2d2a84f1dbdf"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L711)

  Вернуть адрес, связанный с socket; либо адрес, к которому socket привязан локально, либо адрес узла, к которому подключен socket.

  **Форма вызова [`apr_socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L711):**

  ```lm2
  net.apr\socket_addr_get(input_sa input_which input_sock)
  ```

  **Реализация C:** [sockaddr.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-219)

  Источник: [apr_network_io.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-751) · [LMX adapter: net.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-700) · [apr_network_io.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-759) · [LMX adapter: net.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-700)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3953c4beeffce1a6).

  <a id="reading-method-capi_3953c4beeffce1a6"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L23807)

  проверьте, предоставил ли AutoIP netif->ip_addr

  **Результат:** 1, если AutoIP предоставил netif->ip_addr (в противном случае укажите BOUND),
  0

  **Форма вызова [`autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L23807):**

  ```lm2
  net.lwip\autoip_supplied_address(input_netif)
  ```

  **Реализация C:** [autoip.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-363)

  Источник: [autoip.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-356) · [autoip.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-77) · [LMX adapter: net.lm2:23800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23800)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0973d5e144689de5).

  <a id="reading-method-capi_0973d5e144689de5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L3660)

  **Форма вызова [`cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L3660):**

  ```lm2
  net.cute_net\cn_endpoint_equals(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_net.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4898) · [LMX adapter: net.lm2:3654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3654)

  Источник: [cute_net.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-279) · [LMX adapter: net.lm2:3654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3654)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_250538f5fde876c0).

  <a id="reading-method-capi_250538f5fde876c0"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L3842)

  **Форма вызова [`cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L3842):**

  ```lm2
  net.cute_net\cn_endpoint_init(input_endpoint input_address_and_port_string)
  ```

  **Реализация в заголовке:** [cute_net.h:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4817) · [LMX adapter: net.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3835)

  Источник: [cute_net.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-277) · [LMX adapter: net.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3835)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_6d407134d422aa73).

  <a id="reading-method-capi_6d407134d422aa73"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

  <a id="scenario-more_systems_cute_endpoint"></a>
  **Разобрать адрес узла и сравнить конечные точки**

  Конечная точка — IP-адрес вместе с номером порта. Разберём 127.0.0.1:4000, затем преобразуем результат обратно в текст.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsCuteEndpoint:
      return: int
      run:
          net.cute_net\cn_endpoint_t: first restored other
          text :[128]char
          standard.assert(net.cute_net\cn_endpoint_init(@first "127.0.0.1:4000") = 0)
          net.cute_net\cn_endpoint_to_string(first @text[0] 128)
          standard.assert(standard.strcmp(@text[0] "127.0.0.1:4000") = 0)
          standard.assert(net.cute_net\cn_endpoint_init(@restored @text[0]) = 0 && net.cute_net\cn_endpoint_equals(first restored))
          standard.assert(net.cute_net\cn_endpoint_init(@other "127.0.0.1:4001") = 0 && net.cute_net\cn_endpoint_equals(first other) = 0)
          standard.assert(net.cute_net\cn_endpoint_init(@other "invalid") != 0)
          standard.puts("endpoint = 127.0.0.1:4000; port change detected")
          return: 0
  ```

  Повторный разбор даёт равную конечную точку. Адрес с портом 4001 отличается, а недопустимый текст отвергается; сокеты не открываются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.lm3&lang=ru&ref=main#line-1)

- [`net.cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L3704)

  **Форма вызова [`cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L3704):**

  ```lm2
  net.cute_net\cn_endpoint_to_string(input_endpoint input_buffer input_buffer_size)
  ```

  **Реализация в заголовке:** [cute_net.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4858) · [LMX adapter: net.lm2:3696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3696)

  Источник: [cute_net.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-278) · [LMX adapter: net.lm2:3696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3696)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5fe3b37bea1cc0a4).

  <a id="reading-method-capi_5fe3b37bea1cc0a4"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L23512)

  проверьте, предоставил ли DHCP netif->ip_addr

  **Результат:** 1, если DHCP предоставил netif->ip_addr (в противном случае указывается BOUND или RENEWING),
  0

  **Форма вызова [`dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L23512):**

  ```lm2
  net.lwip\dhcp_supplied_address(input_netif)
  ```

  **Реализация C:** [dhcp.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-2000)

  Источник: [dhcp.c:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1993) · [dhcp.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-134) · [LMX adapter: net.lm2:23505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23505)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_93dbb5f406e9aa92).

  <a id="reading-method-capi_93dbb5f406e9aa92"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19028)

  **Результат:** код возврата err_t.

  **Форма вызова [`dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19028):**

  ```lm2
  net.lwip\dns_gethostbyname(input_hostname input_addr input_found input_callback_arg)
  ```

  **Реализация C:** [dns.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1549)

  Источник: [dns.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1528) · [dns.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-109) · [LMX adapter: net.lm2:19014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19014)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e4f7865d3416b5a8).

  <a id="reading-method-capi_e4f7865d3416b5a8"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19050)

  **Форма вызова [`dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19050):**

  ```lm2
  net.lwip\dns_gethostbyname_addrtype(input_hostname input_addr input_found input_callback_arg input_dns_addrtype)
  ```

  **Реализация C:** [dns.c:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1570)

  Источник: [dns.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1555) · [dns.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-111) · [LMX adapter: net.lm2:19033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19033)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5cff9e259752b40c).

  <a id="reading-method-capi_5cff9e259752b40c"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dns_init`](../../docs/core_catalog/bindings/net.lm2#L23148)

  Инициализируйте преобразователь: настройте плату UDP и настройте сервер по умолчанию (если установлен DNS_SERVER_ADDRESS).

  **Форма вызова [`dns_init`](../../docs/core_catalog/bindings/net.lm2#L23148):**

  ```lm2
  net.lwip\dns_init()
  ```

  **Реализация C:** [dns.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-315)

  Источник: [dns.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-310) · [dns.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-105) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f83a60215cff8134).

  <a id="reading-method-capi_f83a60215cff8134"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L18942)

  **Результат:** ERR_OK в случае успеха или ERR_MEM в случае ошибки memory.

  **Форма вызова [`dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L18942):**

  ```lm2
  net.lwip\dns_local_addhost(input_hostname input_addr)
  ```

  **Реализация C:** [dns.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-577)

  Источник: [dns.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-567) · [dns.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-121) · [LMX adapter: net.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18934)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c76984ec56aba2ed).

  <a id="reading-method-capi_c76984ec56aba2ed"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L19155)

  **Результат:** количество записей в локальном списке хостов

  **Форма вызова [`dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L19155):**

  ```lm2
  net.lwip\dns_local_iterate(input_iterator_fn input_iterator_arg)
  ```

  **Реализация C:** [dns.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-440)

  Источник: [dns.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-431) · [dns.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-117) · [LMX adapter: net.lm2:19147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19147)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d73eb5cd155531fe).

  <a id="reading-method-capi_d73eb5cd155531fe"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L19067)

  **Результат:** ERR_OK, если найден, ERR_ARG, если не найден.

  **Форма вызова [`dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L19067):**

  ```lm2
  net.lwip\dns_local_lookup(input_hostname input_addr input_dns_addrtype)
  ```

  **Реализация C:** [dns.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-477)

  Источник: [dns.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-463) · [dns.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-118) · [LMX adapter: net.lm2:19055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19055)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8a623c2847d3d3d0).

  <a id="reading-method-capi_8a623c2847d3d3d0"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L18954)

  **Результат:** количество удаленных записей

  **Форма вызова [`dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L18954):**

  ```lm2
  net.lwip\dns_local_removehost(input_hostname input_addr)
  ```

  **Реализация C:** [dns.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-541)

  Источник: [dns.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-530) · [dns.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-120) · [LMX adapter: net.lm2:18946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18946)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_61c881fe49451eb9).

  <a id="reading-method-capi_61c881fe49451eb9"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L22974)

  **Форма вызова [`dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L22974):**

  ```lm2
  net.lwip\dns_setserver(input_numdns input_dnsserver)
  ```

  **Реализация C:** [dns.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-361)

  Источник: [dns.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-353) · [dns.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-107) · [LMX adapter: net.lm2:22968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22968)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c4338fdbe8a7070d).

  <a id="reading-method-capi_c4338fdbe8a7070d"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L23155)

  Таймер клиента преобразователя DNS обрабатывает повторные попытки и timeout и должен вызываться каждые миллисекунды DNS_TMR_INTERVAL (по умолчанию каждую секунду).

  **Форма вызова [`dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L23155):**

  ```lm2
  net.lwip\dns_tmr()
  ```

  **Реализация C:** [dns.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-395)

  Источник: [dns.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-390) · [dns.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-106) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5c79c682a6d16b91).

  <a id="reading-method-capi_5c79c682a6d16b91"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L8047)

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

  **Форма вызова [`dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L8047):**

  ```lm2
  net.dyad\dyad_getAddress(input_stream)
  ```

  **Реализация C:** [dyad.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1134)

  Источник: [dyad.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-96) · [LMX adapter: net.lm2:8041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8041) · [httpserv.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_9017edee0747072a).

  <a id="reading-method-capi_9017edee0747072a"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L9054)

  Пытается выполнить обратный поиск field хоста в parameter адреса.

  **Результат:** имя хоста, заканчивающееся нулем, в hostName в случае успеха 0 в случае успеха < 0 в случае неудачи

  **Форма вызова [`enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L9054):**

  ```lm2
  net.enet\enet_address_get_host(input_address input_hostName input_nameLength)
  ```

  **Реализация C — варианты исходников:** [unix.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-192) · [win32.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-121)

  Источник: [enet.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-550) · [LMX adapter: net.lm2:9043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9043) · [enet.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-558) · [LMX adapter: net.lm2:9043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9043)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_19318b3d400c50b3).

  <a id="reading-method-capi_19318b3d400c50b3"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9063)

  Предоставляет печатную форму адреса IP, указанного в parameter адреса.

  **Результат:** имя хоста, заканчивающееся нулем, в hostName в случае успеха 0 в случае успеха < 0 в случае неудачи

  **Форма вызова [`enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9063):**

  ```lm2
  net.enet\enet_address_get_host_ip(input_address input_hostName input_nameLength)
  ```

  **Реализация C — варианты исходников:** [unix.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-172) · [win32.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-105)

  Источник: [enet.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-540) · [LMX adapter: net.lm2:9043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9043) · [enet.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-548) · [LMX adapter: net.lm2:9043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9043)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_1eef69c015e6b309).

  <a id="reading-method-capi_1eef69c015e6b309"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L8679)

  Пытается разрешить хост, указанный в parameter hostName, и в случае успеха устанавливает field хоста в parameter адреса.

  **Результат:** 0 в случае успеха < 0 в случае сбоя адрес данного hostName в адресе в случае успеха

  **Форма вызова [`enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L8679):**

  ```lm2
  net.enet\enet_address_set_host(input_address input_hostName)
  ```

  **Реализация C — варианты исходников:** [unix.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-117) · [win32.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-90)

  Источник: [enet.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-530) · [LMX adapter: net.lm2:8669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8669) · [enet.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-538) · [LMX adapter: net.lm2:8669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8669)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d6f0944f0ff4b699).

  <a id="reading-method-capi_d6f0944f0ff4b699"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L8688)

  Пытается проанализировать печатную форму адреса IP в parameter hostName и в случае успеха устанавливает field хоста в parameter адреса.

  **Результат:** 0 в случае успеха < 0 в случае сбоя адрес данного hostName в адресе в случае успеха

  **Форма вызова [`enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L8688):**

  ```lm2
  net.enet\enet_address_set_host_ip(input_address input_hostName)
  ```

  **Реализация C — варианты исходников:** [unix.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-104) · [win32.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-64)

  Источник: [enet.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-520) · [LMX adapter: net.lm2:8669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8669) · [enet.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-528) · [LMX adapter: net.lm2:8669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8669)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_23884bc6b11fd201).

  <a id="reading-method-capi_23884bc6b11fd201"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L8549)

  **Форма вызова [`enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L8549):**

  ```lm2
  net.enet\enet_socket_get_address(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-273) · [win32.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-168)

  Источник: [enet.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-501) · [LMX adapter: net.lm2:8542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8542) · [unix.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-273)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_ce0122f343d445d6).

  <a id="reading-method-capi_ce0122f343d445d6"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L20851)

  Находит (стабильную) пару адресов Ethernet/IP из таблицы ARP, используя интерфейс и index адреса IP.

  **Результат:** index таблицы, если найден, -1 в противном случае

  **Форма вызова [`etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L20851):**

  ```lm2
  net.lwip\etharp_find_addr(input_netif input_ipaddr input_eth_ret input_ip_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обратите внимание: address в таблице ARP указаны в сетевом порядке!

  </details>

  **Реализация C:** [etharp.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-584)

  Источник: [etharp.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-572) · [etharp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-78) · [LMX adapter: net.lm2:20838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20838)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c3f08dbfcdbfa5b9).

  <a id="reading-method-capi_c3f08dbfcdbfa5b9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L21299)

  Отправьте packet icmpv6 «превышено время» с явными address источника и назначения.

  **Форма вызова [`icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L21299):**

  ```lm2
  net.lwip\icmp6_time_exceeded_with_addrs(input_p input_c input_src_addr input_dest_addr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно использовать для отправки ответа через некоторое время после получения packet, для которого предназначен этот ответ. Предоставленные address источника и назначения используются в первую очередь для сохранения информации об их зоне.

  </details>

  **Реализация C:** [icmp6.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-273)

  Источник: [icmp6.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-257) · [icmp6.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-60) · [LMX adapter: net.lm2:21288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21288)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_76bca386e9de63b9).

  <a id="reading-method-capi_76bca386e9de63b9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L19142)

  inet_chksum:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L19142):**

  ```lm2
  net.lwip\inet_chksum(input_dataptr input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет контрольную сумму Интернета по участку memory. Используется в основном для IP и ICMP.

  </details>

  **Реализация C:** [inet_chksum.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-555)

  Источник: [inet_chksum.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-544) · [inet_chksum.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-74) · [LMX adapter: net.lm2:19133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19133)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_222715dbd9a83724).

  <a id="reading-method-capi_222715dbd9a83724"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L24027)

  Вычислить контрольную сумму по цепочке pbufs (без псевдозаголовка, очень похоже на inet_chksum, используются только pbufs).

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L24027):**

  ```lm2
  net.lwip\inet_chksum_pbuf(input_p)
  ```

  **Реализация C:** [inet_chksum.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-568)

  Источник: [inet_chksum.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-560) · [inet_chksum.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-75) · [LMX adapter: net.lm2:24020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24020)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4b69b2d2b7f21107).

  <a id="reading-method-capi_4b69b2d2b7f21107"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L21923)

  inet_chksum_pseudo:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L21923):**

  ```lm2
  net.lwip\inet_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет псевдоинтернет-контрольную сумму IPv4, используемую TCP и UDP для цепочки pbuf.
  Ожидается, что address IP будут располагаться в сетевом byte order.

  </details>

  **Реализация C:** [inet_chksum.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-310)

  Источник: [inet_chksum.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-297) · [inet_chksum.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-81) · [LMX adapter: net.lm2:21909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21909)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6821539add3ce2d7).

  <a id="reading-method-capi_6821539add3ce2d7"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L21982)

  inet_chksum_pseudo_partial:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L21982):**

  ```lm2
  net.lwip\inet_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет псевдоинтернет-контрольную сумму IPv4, используемую TCP и UDP для цепочки pbuf.
  Ожидается, что address IP будут располагаться в сетевом byte order.

  </details>

  **Реализация C:** [inet_chksum.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-456)

  Источник: [inet_chksum.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-443) · [inet_chksum.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-83) · [LMX adapter: net.lm2:21967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21967)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9ad56bd0a17e1c4e).

  <a id="reading-method-capi_9ad56bd0a17e1c4e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L21962)

  ip_chksum_pseudo:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L21962):**

  ```lm2
  net.lwip\ip_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет псевдоинтернет-контрольную сумму IPv4 или IPv6, используемую TCP и UDP для цепочки pbuf.
  Ожидается, что address IP будут располагаться в сетевом byte order.

  </details>

  **Реализация C:** [inet_chksum.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-379)

  Источник: [inet_chksum.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-366) · [inet_chksum.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-95) · [LMX adapter: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7a55dff495418bef).

  <a id="reading-method-capi_7a55dff495418bef"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22023)

  ip_chksum_pseudo_partial:

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22023):**

  ```lm2
  net.lwip\ip_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет псевдоинтернет-контрольную сумму IPv4 или IPv6, используемую TCP и UDP для цепочки pbuf.

  </details>

  **Реализация C:** [inet_chksum.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-526)

  Источник: [inet_chksum.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-514) · [inet_chksum.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-97) · [LMX adapter: net.lm2:22008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22008)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6955220926bd153e).

  <a id="reading-method-capi_6955220926bd153e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L18696)

  Для обратной совместимости

  **Результат:** IP-адрес в порядке сети

  **Форма вызова [`ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L18696):**

  ```lm2
  net.lwip\ipaddr_addr(input_cp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Процедура интерпретации интернет-адресов Ascii.
  Возвращаемое значение находится в сетевом порядке.

  </details>

  **Реализация C:** [ip4_addr.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-123)

  Источник: [ip4_addr.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-115) · [ip4_addr.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-210) · [LMX adapter: net.lm2:18689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18689)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8c66d3294d16a594).

  <a id="reading-method-capi_8c66d3294d16a594"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L18998)

  **Результат:** 1 в случае успеха, 0 в случае ошибки.

  **Форма вызова [`ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L18998):**

  ```lm2
  net.lwip\ipaddr_aton(input_cp input_addr)
  ```

  **Реализация C:** [ip.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-123)

  Источник: [ip.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-113) · [ip_addr.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-265) · [LMX adapter: net.lm2:18990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18990)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9a9dfc7aa76bbcda).

  <a id="reading-method-capi_9a9dfc7aa76bbcda"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23490)

  **Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

  **Форма вызова [`ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23490):**

  ```lm2
  net.lwip\ipaddr_ntoa(input_addr)
  ```

  **Реализация C:** [ip.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-79)

  Источник: [ip.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-70) · [ip_addr.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-263) · [LMX adapter: net.lm2:23484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23484)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_344b542a49ed64dd).

  <a id="reading-method-capi_344b542a49ed64dd"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L19781)

  **Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

  **Форма вызова [`ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L19781):**

  ```lm2
  net.lwip\ipaddr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **Реализация C:** [ip.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-101)

  Источник: [ip.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-91) · [ip_addr.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-264) · [LMX adapter: net.lm2:19771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19771)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_09f3c6eb32f33055).

  <a id="reading-method-capi_09f3c6eb32f33055"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L19581)

  Безопасно, но медленно: сначала позвоните MEMCPY, затем позвоните LWIP_CHKSUM. В архитектурах с большими cache данные могут все еще находиться в cache при формировании контрольной суммы после копирования.

  **Форма вызова [`lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L19581):**

  ```lm2
  net.lwip\lwip_chksum_copy(input_dst input_src input_len)
  ```

  **Реализация C:** [inet_chksum.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-603)

  Источник: [inet_chksum.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-598) · [inet_chksum.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-77) · [LMX adapter: net.lm2:19570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19570)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1bf8dd8d9281e989).

  <a id="reading-method-capi_1bf8dd8d9281e989"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L18714)

  **Форма вызова [`lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L18714):**

  ```lm2
  net.lwip\lwip_gethostbyname(input_name)
  ```

  Источник: [netdb.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-122) · [LMX adapter: net.lm2:18709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18709)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1d8db589e4f5f93e).

  <a id="reading-method-capi_1d8db589e4f5f93e"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L19100)

  **Форма вызова [`lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L19100):**

  ```lm2
  net.lwip\lwip_gethostbyname_r(input_name input_ret input_buf input_buflen input_result input_h_errnop)
  ```

  Источник: [netdb.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-123) · [LMX adapter: net.lm2:19085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19085)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a3b7790af57db46f).

  <a id="reading-method-capi_a3b7790af57db46f"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L19199)

  **Форма вызова [`lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L19199):**

  ```lm2
  net.lwip\lwip_inet_ntop(input_af input_src input_dst input_size)
  ```

  Источник: [sockets.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-627) · [LMX adapter: net.lm2:19188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19188)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b7dca365e3fd5af9).

  <a id="reading-method-capi_b7dca365e3fd5af9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L19183)

  **Форма вызова [`lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L19183):**

  ```lm2
  net.lwip\lwip_inet_pton(input_af input_src input_dst)
  ```

  Источник: [sockets.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-628) · [LMX adapter: net.lm2:19174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19174)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a77c357e5dea907a).

  <a id="reading-method-capi_a77c357e5dea907a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L21127)

  packet должен быть передан в определенный пункт назначения IPv6 на определенном интерфейсе. Проверьте, сможем ли мы найти аппаратный адрес следующего перехода, который будет использоваться для packet. Если да, сообщите аппаратный адрес вызывающему абоненту, который должен использовать его для немедленной отправки packet. В противном случае поставьте packet в очередь для последующей передачи, проверяя аппаратный адрес, если это возможно.

  **Результат:** - ERR_OK в случае успеха, ERR_RTE, если для packet не найден маршрут, или ERR_MEM, если нехватка memory вообще запрещает отправку packet.

  **Форма вызова [`nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L21127):**

  ```lm2
  net.lwip\nd6_get_next_hop_addr_or_queue(input_netif input_q input_ip6addr input_hwaddrp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Таким образом, эта function возвращает один из трех возможных результатов:

  - ERR_OK с кодом, отличным от NULL 'hwaddrp': , вызывающий абонент должен отправить packet сейчас.
  - ERR_OK с NULL 'hwaddrp':  — packet поставлен в очередь на позднее время.
  - не ERR_OK: что-то пошло не так; переслать ошибку вверх по stack.

  </details>

  **Реализация C:** [nd6.c:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2299)

  Источник: [nd6.c:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2276) · [nd6.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-73) · [LMX adapter: net.lm2:21109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21109)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7f5410867428691d).

  <a id="reading-method-capi_7f5410867428691d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L20413)

  Получите type сетевого подключения (в виде перечисления netconn_type).

  **Форма вызова [`netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L20413):**

  ```lm2
  net.lwip\netconn_getaddr(input_conn input_addr input_port input_local)
  ```

  Источник: [api.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-316) · [LMX adapter: net.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20401) · [api.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-319) · [LMX adapter: net.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20401)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ec0679517a7e4df3).

  <a id="reading-method-capi_ec0679517a7e4df3"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19009)

  **Форма вызова [`netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19009):**

  ```lm2
  net.lwip\netconn_gethostbyname(input_name input_addr)
  ```

  Источник: [api.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-364) · [LMX adapter: net.lm2:19002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19002)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_339aae79c03bb8cd).

  <a id="reading-method-capi_339aae79c03bb8cd"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19080)

  **Форма вызова [`netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19080):**

  ```lm2
  net.lwip\netconn_gethostbyname_addrtype(input_name input_addr input_dns_addrtype)
  ```

  Источник: [api.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-361) · [LMX adapter: net.lm2:19071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19071)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_eaa14f0b84bae02e).

  <a id="reading-method-capi_eaa14f0b84bae02e"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L20661)

  **Форма вызова [`netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L20661):**

  ```lm2
  net.lwip\netif_add_noaddr(input_netif input_state input_init input_input)
  ```

  **Реализация C:** [netif.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-250)

  Источник: [netif.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-431) · [LMX adapter: net.lm2:20650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20650)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8f38614b7a99fd66).

  <a id="reading-method-capi_8f38614b7a99fd66"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L20833)

  **Форма вызова [`netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L20833):**

  ```lm2
  net.lwip\netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
  ```

  **Реализация C:** [netif.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-681)

  Источник: [netif.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-670) · [netif.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-437) · [LMX adapter: net.lm2:20825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20825)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f65d1973a0cb9b82).

  <a id="reading-method-capi_f65d1973a0cb9b82"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L20758)

  **Форма вызова [`netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L20758):**

  ```lm2
  net.lwip\netif_set_ipaddr(input_netif input_ipaddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вызовите netif_set_addr(), если вы также хотите изменить маску сети и шлюз по умолчанию.

  </details>

  **Реализация C:** [netif.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-523)

  Источник: [netif.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-512) · [netif.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-453) · [LMX adapter: net.lm2:20752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20752)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9269998fdd5a4e05).

  <a id="reading-method-capi_9269998fdd5a4e05"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L20821)

  **Форма вызова [`netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L20821):**

  ```lm2
  net.lwip\netifapi_netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
  ```

  Источник: [netifapi.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-78) · [LMX adapter: net.lm2:20812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20812)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_08a0c12a16e9916c).

  <a id="reading-method-capi_08a0c12a16e9916c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L23500)

  Эта function вызывается из netif.c при изменении адреса.

  **Форма вызова [`udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L23500):**

  ```lm2
  net.lwip\udp_netif_ip_addr_changed(input_old_addr input_new_addr)
  ```

  **Реализация C:** [udp.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1288)

  Источник: [udp.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1283) · [udp.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-187) · [LMX adapter: net.lm2:23494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23494)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4392af4e2680d76b).

  <a id="reading-method-capi_4392af4e2680d76b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

<a id="example-capi_250538f5fde876c0"></a>
#### Пример на LMX · `cn_endpoint_equals`

Две записи содержат один адрес IPv4 `127.0.0.1` и порт 4000. Проверим, обозначают ли они одну точку подключения.

```lm2
SameEndpoint:
    original :net.cute_net\cn_endpoint_t
    copyOfEndpoint :net.cute_net\cn_endpoint_t
    return: int
    run:
        return: net.cute_net\cn_endpoint_equals(original copyOfEndpoint)
```

Результат 1 показывает, что адрес и порт совпали. Открывать соединение для сравнения не требуется.

[`cn_endpoint_equals`](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_250538f5fde876c0) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2#L49) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2#L62)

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

- [`net.altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L20105)

  **Форма вызова [`altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L20105):**

  ```lm2
  net.lwip\altcp_get_tcp_addrinfo(input_conn input_local input_addr input_port)
  ```

  **Реализация C:** [altcp.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-478)

  Источник: [altcp.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-129) · [LMX adapter: net.lm2:20094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20094)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2020d0728e621c37).

  <a id="reading-method-capi_2020d0728e621c37"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.gethostname`](../../docs/core_catalog/bindings/net.lm2#L644)

  Получить имя текущей машины. Если buffer недостаточно велик, будет возвращена ошибка.

  **Форма вызова [`apr_gethostname`](../../docs/core_catalog/bindings/net.lm2#L644):**

  ```lm2
  net.apr\gethostname(input_buf input_len input_cont)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-132) · [unix/sockopt.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-389) · [win32/sockopt.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-289)

  Источник: [apr_network_io.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-519) · [LMX adapter: net.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-633) · [apr_network_io.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-527) · [LMX adapter: net.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e8566fa2a5ac576).

  <a id="reading-method-capi_5e8566fa2a5ac576"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`net.getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L815)

  Найдите имя хоста по apr_sockaddr_t. Результаты могут значительно различаться на разных платформах при обработке address socket с подстановочными знаками.

  **Форма вызова [`apr_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L815):**

  ```lm2
  net.apr\getnameinfo(input_hostname input_sa input_flags)
  ```

  **Реализация C:** [sockaddr.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-741)

  Источник: [apr_network_io.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-471) · [LMX adapter: net.lm2:804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-804) · [apr_network_io.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-479) · [LMX adapter: net.lm2:804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e2d93950766f3614).

  <a id="reading-method-capi_e2d93950766f3614"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`net.getservbyname`](../../docs/core_catalog/bindings/net.lm2#L227)

  Учитывая apr_sockaddr_t и имя службы, установите порт для службы.

  **Форма вызова [`apr_getservbyname`](../../docs/core_catalog/bindings/net.lm2#L227):**

  ```lm2
  net.apr\getservbyname(input_sockaddr input_servname)
  ```

  **Реализация C:** [sockaddr.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=ru#line-871)

  Источник: [apr_network_io.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-812) · [LMX adapter: net.lm2:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-219) · [apr_network_io.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-817) · [LMX adapter: net.lm2:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ff63549b30fa3571).

  <a id="reading-method-capi_ff63549b30fa3571"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`net.dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L24406)

  **Результат:** IP адрес индексируемого сервера DNS или "ip_addr_any", если сервер DNS не настроен.

  **Форма вызова [`dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L24406):**

  ```lm2
  net.lwip\dns_getserver(input_numdns)
  ```

  <a id="worked-capi_4e688b14f5cd2869"></a>
  **Пример на LMX · `dns_getserver`**

  Сохраним адрес, возвращённый `dns_getserver`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@net.lwip\ip_addr_t net.lwip\dns_getserver(numdns)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [dns.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-381)

  Источник: [dns.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-372) · [dns.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-108) · [LMX adapter: net.lm2:24400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24400)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4e688b14f5cd2869).

  <a id="reading-method-capi_4e688b14f5cd2869"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L23552)

  **Форма вызова [`lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L23552):**

  ```lm2
  net.lwip\lwip_freeaddrinfo(input_ai)
  ```

  Источник: [netdb.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-125) · [LMX adapter: net.lm2:23548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23548)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c9bfdff3aee62e42).

  <a id="reading-method-capi_c9bfdff3aee62e42"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L18877)

  **Форма вызова [`lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L18877):**

  ```lm2
  net.lwip\lwip_getaddrinfo(input_nodename input_servname input_hints input_res)
  ```

  Источник: [netdb.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-126) · [LMX adapter: net.lm2:18866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18866)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1ef9855c36a9876f).

  <a id="reading-method-capi_1ef9855c36a9876f"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L22234)

  **Форма вызова [`tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L22234):**

  ```lm2
  net.lwip\tcp_tcp_get_tcp_addrinfo(input_pcb input_local input_addr input_port)
  ```

  **Реализация C:** [tcp.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2370)

  Источник: [tcp.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-480) · [LMX adapter: net.lm2:22223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22223)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_215dd4f45f215147).

  <a id="reading-method-capi_215dd4f45f215147"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

### Адреса IPv4

Семейство работает с числовым адресом IPv4, его строковой формой и маской подсети.

| Аргументы | Назначение и применение |
| --- | --- |
| `cp`, `addr` | Aton разбирает строку cp в addr; ntoa читает addr и возвращает его текст. Broadcast-проверка получает адрес числом. |
| `buf`, `buflen` | Выходная строка IPv4 и её ёмкость в байтах, включая завершающий NUL. |
| `netmask`, `netif` | Netmask — проверяемая маска IPv4; netif задаёт контекст интерфейса для проверки broadcast-адреса. |

- [`net.ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L22874)

  Определите, является ли адрес широковещательным адресом на сетевом интерфейсе.

  **Результат:** возвращает ненулевое значение, если адрес является широковещательным адресом

  **Форма вызова [`ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L22874):**

  ```lm2
  net.lwip\ip4_addr_isbroadcast_u32(input_addr input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в ip4_addr_eq.

  </details>

  **Реализация C:** [ip4_addr.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-58)

  Источник: [ip4_addr.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-50) · [ip4_addr.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-150) · [LMX adapter: net.lm2:22865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22865)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3727d2e819510fd).

  <a id="reading-method-capi_b3727d2e819510fd"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L24346)

  Проверяет, действительна ли сетевая маска (начиная с единиц, затем только с нулей)

  **Результат:** 1, если сетевая маска действительна, 0, если нет.

  **Форма вызова [`ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L24346):**

  ```lm2
  net.lwip\ip4_addr_netmask_valid(input_netmask)
  ```

  **Реализация C:** [ip4_addr.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-93)

  Источник: [ip4_addr.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-87) · [ip4_addr.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-163) · [LMX adapter: net.lm2:24339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24339)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d07e10ad3700a329).

  <a id="reading-method-capi_d07e10ad3700a329"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L18970)

  Проверьте, является ли "cp" допустимым ascii-представлением интернет-адреса, и преобразуйте его в двоичный адрес. Возвращает 1, если адрес действителен, и 0, если нет. Это заменяет inet_addr, return value которого не позволяет отличить ошибку от локального широковещательного адреса.

  **Результат:** 1, если cp можно преобразовать в addr, 0 в случае ошибки

  **Форма вызова [`ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L18970):**

  ```lm2
  net.lwip\ip4addr_aton(input_cp input_addr)
  ```

  **Реализация C:** [ip4_addr.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-145)

  Источник: [ip4_addr.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-133) · [ip4_addr.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-214) · [LMX adapter: net.lm2:18959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18959)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0810ebfd7bd991e2).

  <a id="reading-method-capi_0810ebfd7bd991e2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

  <a id="scenario-more_systems_lwip_ipv4_text"></a>
  **Разобрать IPv4-адрес и проверить маску сети**

  Преобразуем адрес 192.0.2.25 из текста и обратно. Маска IPv4 допустима, когда её единичные биты образуют непрерывный префикс.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsLwipIpv4Text:
      return: int
      run:
          net.lwip\ip4_addr_t: address mask
          text :[16]char
          standard.assert(net.lwip\ip4addr_aton("192.0.2.25" @address))
          standard.assert(net.lwip\ip4addr_ntoa_r(@address @text[0] 16) = @text[0])
          standard.assert(standard.strcmp(@text[0] "192.0.2.25") = 0)
          standard.assert(net.lwip\ip4addr_aton("255.255.255.0" @mask) && net.lwip\ip4_addr_netmask_valid(mask\addr))
          standard.assert(net.lwip\ip4addr_aton("255.0.255.0" @mask) && net.lwip\ip4_addr_netmask_valid(mask\addr) = 0)
          standard.assert(net.lwip\ip4addr_aton("300.0.0.1" @address) = 0)
          standard.puts("IPv4 preserved; /24 mask valid; broken mask rejected")
          return: 0
  ```

  Адрес сохраняется, маска 255.255.255.0 допустима, а 255.0.255.0 — нет. Для этих операций сетевой интерфейс не требуется.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_lwip_ipv4_text.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_lwip_ipv4_text.lm3&lang=ru&ref=main#line-1)

- [`net.ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23355)

  возвращает ptr в статический buffer; не реентерабельный!

  **Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

  **Форма вызова [`ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23355):**

  ```lm2
  net.lwip\ip4addr_ntoa(input_addr)
  ```

  <a id="worked-capi_02c15d2561ad512e"></a>
  **Пример на LMX · `ip4addr_ntoa`**

  Сохраним адрес, возвращённый `ip4addr_ntoa`, и проверим его перед обращением к данным.

  ```lm2
  address :@char net.lwip\ip4addr_ntoa(addr)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразуйте числовой адрес IP в десятичное представление ASCII, разделенное точками.
  возвращает ptr в статический buffer; не реентерабельный!

  </details>

  **Реализация C:** [ip4_addr.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-269)

  Источник: [ip4_addr.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-260) · [ip4_addr.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-215) · [LMX adapter: net.lm2:23348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23348)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_02c15d2561ad512e).

  <a id="reading-method-capi_02c15d2561ad512e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L19707)

  То же, что ip4addr_ntoa, но реентерабельно, поскольку используется buffer, предоставленный пользователем.

  **Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

  **Форма вызова [`ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L19707):**

  ```lm2
  net.lwip\ip4addr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **Реализация C:** [ip4_addr.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-285)

  Источник: [ip4_addr.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-275) · [ip4_addr.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-217) · [LMX adapter: net.lm2:19696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19696)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_af029e02368b0c3a).

  <a id="reading-method-capi_af029e02368b0c3a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

<a id="example-capi_d07e10ad3700a329"></a>
#### Пример на LMX · `ip4_addr_netmask_valid`

Проверим маску IPv4 `255.255.255.255`. Все её 32 бита равны единице.

```lm2
SingleAddressMask:
    return: net.lwip\u8_t
    run:
        mask :net.lwip\u32_t 0xFFFFFFFF
        return: net.lwip\ip4_addr_netmask_valid(mask)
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

- [`net.ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L21943)

  Вычисляет контрольную сумму с помощью псевдозаголовка IPv6, используемого TCP и UDP для цепочки pbuf. Ожидается, что address IPv6 будут располагаться в сетевом byte order.

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L21943):**

  ```lm2
  net.lwip\ip6_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  **Реализация C:** [inet_chksum.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-343)

  Источник: [inet_chksum.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-331) · [inet_chksum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-88) · [LMX adapter: net.lm2:21928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21928)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e385a4a49b4694fc).

  <a id="reading-method-capi_e385a4a49b4694fc"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22003)

  Вычисляет контрольную сумму с помощью псевдозаголовка IPv6, используемого TCP и UDP для цепочки pbuf. Ожидается, что address IPv6 будут располагаться в сетевом byte order. Будет вычисляться только для части payload.

  **Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

  **Форма вызова [`ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22003):**

  ```lm2
  net.lwip\ip6_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  **Реализация C:** [inet_chksum.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-491)

  Источник: [inet_chksum.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-477) · [inet_chksum.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-90) · [LMX adapter: net.lm2:21987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21987)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed5b1a38749aa87e).

  <a id="reading-method-capi_ed5b1a38749aa87e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L20897)

  **Результат:** наиболее подходящий адрес источника или NULL, если подходящий адрес источника не найден.

  **Форма вызова [`ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L20897):**

  ```lm2
  net.lwip\ip6_select_source_address(input_netif input_dest)
  ```

  **Реализация C:** [ip6.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-283)

  Источник: [ip6.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-257) · [ip6.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-61) · [LMX adapter: net.lm2:20889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20889)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_30e35ffc503bc459).

  <a id="reading-method-capi_30e35ffc503bc459"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L18985)

  Проверьте, является ли "cp" допустимым ascii-представлением адреса IPv6, и преобразуйте его в двоичный адрес. Возвращает 1, если адрес действителен, и 0, если нет.

  **Результат:** 1, если cp можно преобразовать в addr, 0 в случае ошибки

  **Форма вызова [`ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L18985):**

  ```lm2
  net.lwip\ip6addr_aton(input_cp input_addr)
  ```

  **Реализация C:** [ip6_addr.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-72)

  Источник: [ip6_addr.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-62) · [ip6_addr.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-359) · [LMX adapter: net.lm2:18975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18975)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ac074ebf4a5a8a4e).

  <a id="reading-method-capi_ac074ebf4a5a8a4e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23421)

  возвращает ptr в статический buffer; не реентерабельный!

  **Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

  **Форма вызова [`ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L23421):**

  ```lm2
  net.lwip\ip6addr_ntoa(input_addr)
  ```

  <a id="worked-capi_fbb2e1839d1607d5"></a>
  **Пример на LMX · `ip6addr_ntoa`**

  Сохраним адрес, возвращённый `ip6addr_ntoa`, и проверим его перед обращением к данным.

  ```lm2
  address :@char net.lwip\ip6addr_ntoa(addr)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразуйте числовой адрес IPv6 в представление ASCII.
  возвращает ptr в статический buffer; не реентерабельный!

  </details>

  **Реализация C:** [ip6_addr.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-218)

  Источник: [ip6_addr.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-209) · [ip6_addr.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-360) · [LMX adapter: net.lm2:23414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23414)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fbb2e1839d1607d5).

  <a id="reading-method-capi_fbb2e1839d1607d5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L19752)

  То же, что ipaddr_ntoa, но реентерабельно, поскольку используется buffer, предоставляемый пользователем.

  **Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

  **Форма вызова [`ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L19752):**

  ```lm2
  net.lwip\ip6addr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **Реализация C:** [ip6_addr.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-234)

  Источник: [ip6_addr.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-224) · [ip6_addr.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-362) · [LMX adapter: net.lm2:19741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19741)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_592b33c7fe421852).

  <a id="reading-method-capi_592b33c7fe421852"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L20944)

  **Форма вызова [`netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L20944):**

  ```lm2
  net.lwip\netif_add_ip6_address(input_netif input_ip6addr input_chosen_idx)
  ```

  **Реализация C:** [netif.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1621)

  Источник: [netif.c:1610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1610) · [netif.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-542) · [LMX adapter: net.lm2:20935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20935)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_158dcf23e8be74fe).

  <a id="reading-method-capi_158dcf23e8be74fe"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L21196)

  **Форма вызова [`netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L21196):**

  ```lm2
  net.lwip\netif_create_ip6_linklocal_address(input_netif input_from_mac_48bit)
  ```

  **Реализация C:** [netif.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1553)

  Источник: [netif.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1544) · [netif.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-541) · [LMX adapter: net.lm2:21189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21189)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9d7272d93c0cf265).

  <a id="reading-method-capi_9d7272d93c0cf265"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L20930)

  Проверяет, присутствует ли конкретный локальный адрес в netif, и возвращает его index. В зависимости от его состояния он может быть назначен или не назначен интерфейсу (согласно терминологии RFC).

  **Результат:** >= 0: адрес найден, это его index -1: адрес не найден в этом нетифе

  **Форма вызова [`netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L20930):**

  ```lm2
  net.lwip\netif_get_ip6_addr_match(input_netif input_ip6addr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Данный адрес может быть зонирован или не зонирован (т. е. иметь index зоны, отличный от IP6_NO_ZONE). Если адрес зонирован, он должен иметь правильную зону для данного нетифа, иначе совпадение не будет найдено.

  </details>

  **Реализация C:** [netif.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1520)

  Источник: [netif.c:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1505) · [netif.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-540) · [LMX adapter: net.lm2:20920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20920)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7b60527f0073ecca).

  <a id="reading-method-capi_7b60527f0073ecca"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L21140)

  **Форма вызова [`netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L21140):**

  ```lm2
  net.lwip\netif_ip6_addr_set(input_netif input_addr_idx input_addr6)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вызовите netif_ip6_addr_set_state(), чтобы установить действительный/желательный адрес.

  </details>

  **Реализация C:** [netif.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1370)

  Источник: [netif.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1359) · [netif.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-534) · [LMX adapter: net.lm2:21132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21132)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_83bfd2befb82d702).

  <a id="reading-method-capi_83bfd2befb82d702"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L21157)

  Измените IPv6-адрес сетевого интерфейса (внутренняя версия 4 * u32_t)).

  **Форма вызова [`netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L21157):**

  ```lm2
  net.lwip\netif_ip6_addr_set_parts(input_netif input_addr_idx input_i0 input_i1 input_i2 input_i3)
  ```

  **Реализация C:** [netif.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1392)

  Источник: [netif.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1381) · [netif.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-537) · [LMX adapter: net.lm2:21145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21145)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f165209ce296f021).

  <a id="reading-method-capi_f165209ce296f021"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L21184)

  **Форма вызова [`netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L21184):**

  ```lm2
  net.lwip\netif_ip6_addr_set_state(input_netif input_addr_idx input_state)
  ```

  **Реализация C:** [netif.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1449)

  Источник: [netif.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1438) · [netif.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-539) · [LMX adapter: net.lm2:21176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21176)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8a800cd23640b783).

  <a id="reading-method-capi_8a800cd23640b783"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
