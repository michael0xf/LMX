# Сетевые операции

Сетевые операции — библиотеки Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP и Mbed TLS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Сетевой обмен включает адресацию, создание соединения или датаграммного канала, передачу и обработку событий. Здесь оставлены общие операции, а TCP, сокеты, HTTP и другие крупные семейства вынесены на отдельные страницы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L26399) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L3662) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18701) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_enet.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L8240) | Надёжная передача пакетов по UDP и управление соединениями. |

## Связанные группы

- [Обмен данными по CAN](net-can.ru.md) — `net\can`.
- [Обнаружение сетевых служб](net-discovery.ru.md) — `net\discovery`.
- [Разрешение имён DNS](net-dns.ru.md) — `net\dns`.
- [Сетевые события](net-event.ru.md) — `net\event`.
- [Запросы HTTP](net-http.ru.md) — `net\http`.
- [Обмен данными Modbus](net-modbus.ru.md) — `net\modbus`.
- [Сообщения MQTT](net-mqtt.ru.md) — `net\mqtt`.
- [Защищённые соединения SSH](net-ssh.ru.md) — `net\ssh`.
- [Защищённые соединения TLS](net-tls.ru.md) — `net\tls`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Адреса и разрешение имён](net--address.ru.md) | 84 |
| [Сетевые интерфейсы и маршруты](net--interfaces.ru.md) | 125 |
| [IP, ICMP и пакеты](net--ip.ru.md) | 77 |
| [Соединения TCP](net--tcp.ru.md) | 71 |
| [Сокеты и операции соединения](net--sockets.ru.md) | 130 |
| [Обмен между узлами](net--peer.ru.md) | 62 |
| [Передача данных и запросы](net--http-transfer.ru.md) | 166 |
| [Буферы, таймеры и системные службы](net--runtime.ru.md) | 89 |

## Содержание

- [Датаграммы UDP](#purpose-udp)
- [Multicast и группы узлов](#purpose-multicast)
- [Защищённые соединения](#purpose-tls)
- [Сжатие и контроль пакетов](#purpose-packet-coding)

<a id="purpose-udp"></a>
## Датаграммы UDP

Каждая отправка передаёт отдельную датаграмму; адрес назначения и границы сообщения сохраняют явное значение.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb` | Соединение netconn или UDP PCB, к которому привязывают адрес и обработчик датаграмм. |
| `p`, `new_buf`, `udphdr`, `inp`, `netif` | Send читает пакет p; input получает p вместе с интерфейсом inp. Recv_netbuf возвращает принятый пакет через new_buf. Netif выбирает интерфейс отправки, udphdr — заголовок для печати. |
| `ipaddr`, `port`, `dst_ip`, `dst_port`, `src_ip` | Bind задаёт локальный адрес/порт, connect — адрес/порт получателя. Sendto получает назначение через dst_ip/dst_port; src_ip явно выбирает адрес отправителя. |
| `recv`, `recv_arg`, `apiflags` | Recv устанавливает callback и передаваемые ему данные recv_arg. Apiflags управляет получением netbuf, например ожиданием данных. |
| `have_chksum`, `chksum` | Have_chksum сообщает, что контрольная сумма payload уже вычислена; chksum передаёт её значение. |

- [`net\netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/bindings/net.lm2#L20742)

  **Форма вызова [`netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/bindings/net.lm2#L20742):**

  ```lm2
  net\lwip\netconn_recv_udp_raw_netbuf(input_conn input_new_buf)
  ```

  Источник: [api.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-335) · [Адаптер LMX: net.lm2:20729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20729)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6728fa767630c70f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20757)

  **Форма вызова [`netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20757):**

  ```lm2
  net\lwip\netconn_recv_udp_raw_netbuf_flags(input_conn input_new_buf input_apiflags)
  ```

  Источник: [api.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20747)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_39fa1bc4a67904cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_bind`](../../docs/core_catalog/bindings/net.lm2#L22803)

  **Результат:** error code lwIP.
  - ERR_OK. Успешный. Никакой ошибки не произошло.
  - ERR_USE. Указанный ipaddr и порт уже привязаны к другому UDP PCB..

  **Форма вызова [`udp_bind`](../../docs/core_catalog/bindings/net.lm2#L22803):**

  ```lm2
  net\lwip\udp_bind(input_pcb input_ipaddr input_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: udp_disconnect()

  </details>

  **Реализация C:** [udp.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-935)

  Источник: [udp.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-914) · [udp.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:22790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22790)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e96c949063a35562).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_connect`](../../docs/core_catalog/bindings/net.lm2#L22812)

  **Результат:** error code lwIP

  Ожидается, что ipaddr и порт будут иметь тот же byte order, что и в печатной плате.

  Плата udp привязана к случайному локальному порту, если она еще не привязана.

  **Форма вызова [`udp_connect`](../../docs/core_catalog/bindings/net.lm2#L22812):**

  ```lm2
  net\lwip\udp_connect(input_pcb input_ipaddr input_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: udp_disconnect()

  </details>

  **Реализация C:** [udp.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1078)

  Источник: [udp.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1060) · [udp.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:22790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22790)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f09cdadf09fb4ec6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24669)

  Распечатайте информацию заголовка UDP для целей отладки.

  **Форма вызова [`udp_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24669):**

  ```lm2
  net\lwip\udp_debug_print(input_udphdr)
  ```

  <a id="worked-capi_2bf2071efba9a608"></a>
  **Пример на LMX · `udp_debug_print`**

  Посчитаем вызовы `udp_debug_print` при обработке очередного элемента.

  ```lm2
  if: hasItem
      net\lwip\udp_debug_print(udphdr)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [udp.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1311)

  Источник: [udp.c:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1305) · [udp.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-182) · [Адаптер LMX: net.lm2:24664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24664)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2bf2071efba9a608).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24689)

  **Форма вызова [`udp_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24689):**

  ```lm2
  net\lwip\udp_disconnect(input_pcb)
  ```

  **Реализация C:** [udp.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1133)

  Источник: [udp.c:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1125) · [udp.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:24674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24674)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6c50bb06dc7e4bbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_input`](../../docs/core_catalog/bindings/net.lm2#L22028)

  Следующие function представляют собой интерфейс нижнего уровня для UDP.

  **Форма вызова [`udp_input`](../../docs/core_catalog/bindings/net.lm2#L22028):**

  ```lm2
  net\lwip\udp_input(input_p input_inp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обработать входящую датаграмму UDP.

  Учитывая входящую датаграмму UDP (как цепочку pbufs), эта function находит соответствующий UDP PCB  и передает pbuf function Recv pcbs. Если плата не найдена или датаграмма неверна, pbuf освобождается.

  </details>

  **Реализация C:** [udp.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-194)

  Источник: [udp.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-181) · [udp.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f0d4ff27fdfa45a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_recv`](../../docs/core_catalog/bindings/net.lm2#L22994)

  **Форма вызова [`udp_recv`](../../docs/core_catalog/bindings/net.lm2#L22994):**

  ```lm2
  net\lwip\udp_recv(input_pcb input_recv input_recv_arg)
  ```

  **Реализация C:** [udp.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1165)

  Источник: [udp.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1155) · [udp.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-128) · [Адаптер LMX: net.lm2:22986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22986)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e558485fcdcbeccc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_remove`](../../docs/core_catalog/bindings/net.lm2#L24695)

  **Форма вызова [`udp_remove`](../../docs/core_catalog/bindings/net.lm2#L24695):**

  ```lm2
  net\lwip\udp_remove(input_pcb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: udp_new()

  </details>

  **Реализация C:** [udp.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1186)

  Источник: [udp.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1176) · [udp.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:24674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24674)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e8ab36ff27849b98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_send`](../../docs/core_catalog/bindings/net.lm2#L22839)

  **Результат:** error code lwIP.
  - ERR_OK. Успешный. Никакой ошибки не произошло.
  - ERR_MEM. Из memory.
  - ERR_RTE. Не удалось найти маршрут до адреса назначения.
  - ERR_VAL. Никакие PCB или PCB не являются двухстековыми.
  - Больше ошибок может быть возвращено нижними уровнями протокола.

  **Форма вызова [`udp_send`](../../docs/core_catalog/bindings/net.lm2#L22839):**

  ```lm2
  net\lwip\udp_send(input_pcb input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: udp_disconnect() udp_sendto()

  </details>

  **Реализация C:** [udp.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-470)

  Источник: [udp.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-448) · [udp.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-138) · [Адаптер LMX: net.lm2:22828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22828)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fba1e764bd9b8982).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_send_chksum`](../../docs/core_catalog/bindings/net.lm2#L22981)

  **Форма вызова [`udp_send_chksum`](../../docs/core_catalog/bindings/net.lm2#L22981):**

  ```lm2
  net\lwip\udp_send_chksum(input_pcb input_p input_have_chksum input_chksum)
  ```

  **Реализация C:** [udp.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-488)

  Источник: [udp.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-148) · [Адаптер LMX: net.lm2:22970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22970)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e8cdb8831a351295).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto`](../../docs/core_catalog/bindings/net.lm2#L22857)

  **Результат:** error code lwIP (@возможные error code см. в udp_send)

  **Форма вызова [`udp_sendto`](../../docs/core_catalog/bindings/net.lm2#L22857):**

  ```lm2
  net\lwip\udp_sendto(input_pcb input_p input_dst_ip input_dst_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: udp_disconnect() udp_send()

  </details>

  **Реализация C:** [udp.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-523)

  Источник: [udp.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-504) · [udp.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-136) · [Адаптер LMX: net.lm2:22844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22844)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_12c93c42cc5730e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_chksum`](../../docs/core_catalog/bindings/net.lm2#L22965)

  **Форма вызова [`udp_sendto_chksum`](../../docs/core_catalog/bindings/net.lm2#L22965):**

  ```lm2
  net\lwip\udp_sendto_chksum(input_pcb input_p input_dst_ip input_dst_port input_have_chksum input_chksum)
  ```

  **Реализация C:** [udp.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-533)

  Источник: [udp.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:22950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22950)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d5b6ee42e005a972).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if`](../../docs/core_catalog/bindings/net.lm2#L22945)

  **Результат:** error code lwIP (@возможные error code см. в udp_send)

  **Форма вызова [`udp_sendto_if`](../../docs/core_catalog/bindings/net.lm2#L22945):**

  ```lm2
  net\lwip\udp_sendto_if(input_pcb input_p input_dst_ip input_dst_port input_netif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: udp_disconnect() udp_send()

  </details>

  **Реализация C:** [udp.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-627)

  Источник: [udp.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-606) · [udp.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:22930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22930)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_705dcf3a60ad77b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_chksum`](../../docs/core_catalog/bindings/net.lm2#L22880)

  То же, что udp_sendto_if(), но с контрольной суммой.

  **Форма вызова [`udp_sendto_if_chksum`](../../docs/core_catalog/bindings/net.lm2#L22880):**

  ```lm2
  net\lwip\udp_sendto_if_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum)
  ```

  **Реализация C:** [udp.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-636)

  Источник: [udp.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-634) · [udp.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:22862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22862)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2d2902bc5ddf8dad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22925)

  **Форма вызова [`udp_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22925):**

  ```lm2
  net\lwip\udp_sendto_if_src(input_pcb input_p input_dst_ip input_dst_port input_netif input_src_ip)
  ```

  **Реализация C:** [udp.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-702)

  Источник: [udp.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-133) · [Адаптер LMX: net.lm2:22910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22910)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_114f3e69e2b9cf65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_src_chksum`](../../docs/core_catalog/bindings/net.lm2#L22905)

  То же, что udp_sendto_if_src(), но с контрольной суммой.

  **Форма вызова [`udp_sendto_if_src_chksum`](../../docs/core_catalog/bindings/net.lm2#L22905):**

  ```lm2
  net\lwip\udp_sendto_if_src_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum input_src_ip)
  ```

  **Реализация C:** [udp.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-711)

  Источник: [udp.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-709) · [udp.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:22885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22885)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e4081ea1c771b898).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Аргументов нет: udp_init подготавливает подсистему UDP, udp_new возвращает новый UDP PCB.

- [`net\udp_init`](../../docs/core_catalog/bindings/net.lm2#L23771)

  Инициализируйте этот модуль.

  **Форма вызова [`udp_init`](../../docs/core_catalog/bindings/net.lm2#L23771):**

  ```lm2
  net\lwip\udp_init()
  ```

  **Реализация C:** [udp.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-87)

  Источник: [udp.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-83) · [udp.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-165) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_01a3a4a6f191116d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_new`](../../docs/core_catalog/bindings/net.lm2#L23538)

  Следующие function представляют собой интерфейс прикладного уровня для кода UDP.

  **Форма вызова [`udp_new`](../../docs/core_catalog/bindings/net.lm2#L23538):**

  ```lm2
  net\lwip\udp_new()
  ```

  <a id="worked-capi_2e8dccff359f2ffa"></a>
  **Пример на LMX · `udp_new`**

  Сохраним адрес, возвращённый `udp_new`, и проверим его перед обращением к данным.

  ```lm2
  @net\lwip\struct_udp_pcb: address := net\lwip\udp_new()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [udp.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1226)

  Источник: [udp.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23532) · [udp.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23532)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2e8dccff359f2ffa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

<a id="purpose-multicast"></a>
## Multicast и группы узлов

Участие в группе определяет, какие групповые сообщения принимает интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `conn` | Сокет APR или netconn, для которого настраивают multicast. |
| `join`, `addr`, `multiaddr`, `source` | Join/addr/multiaddr выбирает multicast-группу. Source ограничивает подписку указанным отправителем, если передан. |
| `iface`, `netif_addr`, `if_idx` | Интерфейс участия в группе: адрес интерфейса либо его индекс. |
| `ttl`, `opt`, `join_or_leave` | Ttl ограничивает число переходов пакета; opt включает loopback multicast. Join_or_leave выбирает вступление в группу или выход. |

- [`net\mcast_hops`](../../docs/core_catalog/bindings/net.lm2#L273)

  Установите время жизни многоадресной рассылки (ttl) для многоадресной передачи. Если TTL равен 0, packet будут видны только socket на локальном компьютере и только тогда, когда включена многоадресная обратная связь.

  **Форма вызова [`apr_mcast_hops`](../../docs/core_catalog/bindings/net.lm2#L273):**

  ```lm2
  net\apr\mcast_hops(input_sock input_ttl)
  ```

  **Реализация C:** [multicast.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=ru#line-265)

  Источник: [apr_network_io.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-917) · [Адаптер LMX: net.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-264) · [apr_network_io.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-924) · [Адаптер LMX: net.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_48b2b3ca93f52e41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_interface`](../../docs/core_catalog/bindings/net.lm2#L442)

  Установите интерфейс, который будет использоваться для исходящих многоадресных передач.

  **Форма вызова [`apr_mcast_interface`](../../docs/core_catalog/bindings/net.lm2#L442):**

  ```lm2
  net\apr\mcast_interface(input_sock input_iface)
  ```

  **Реализация C:** [multicast.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=ru#line-284)

  Источник: [apr_network_io.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-936) · [Адаптер LMX: net.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-434) · [apr_network_io.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-941) · [Адаптер LMX: net.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dae6b0fe645c8d5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_join`](../../docs/core_catalog/bindings/net.lm2#L517)

  Присоединяйтесь к группе многоадресной рассылки

  **Форма вызова [`apr_mcast_join`](../../docs/core_catalog/bindings/net.lm2#L517):**

  ```lm2
  net\apr\mcast_join(input_sock input_join input_iface input_source)
  ```

  **Реализация C:** [multicast.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=ru#line-241)

  Источник: [apr_network_io.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-888) · [Адаптер LMX: net.lm2:503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-503) · [apr_network_io.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-897) · [Адаптер LMX: net.lm2:503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-503)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8c5fc94e10bc8139).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_leave`](../../docs/core_catalog/bindings/net.lm2#L499)

  Выйдите из многоадресной группы. Все argument должны быть такими же, как apr_mcast_join.

  **Форма вызова [`apr_mcast_leave`](../../docs/core_catalog/bindings/net.lm2#L499):**

  ```lm2
  net\apr\mcast_leave(input_sock input_addr input_iface input_source)
  ```

  **Реализация C:** [multicast.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=ru#line-253)

  Источник: [apr_network_io.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-902) · [Адаптер LMX: net.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-485) · [apr_network_io.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-912) · [Адаптер LMX: net.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_98b532e76cbbeb59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_loopback`](../../docs/core_catalog/bindings/net.lm2#L260)

  Toggle IP Многоадресная петля

  **Форма вызова [`apr_mcast_loopback`](../../docs/core_catalog/bindings/net.lm2#L260):**

  ```lm2
  net\apr\mcast_loopback(input_sock input_opt)
  ```

  <a id="worked-capi_ba2ca022e9b87077"></a>
  **Пример на LMX · `apr_mcast_loopback`**

  Вызовем `mcast_loopback` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\apr\apr_status_t: observed := net\apr\mcast_loopback(sock opt)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [multicast.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=ru#line-274)

  Источник: [apr_network_io.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-927) · [Адаптер LMX: net.lm2:252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-252) · [apr_network_io.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-932) · [Адаптер LMX: net.lm2:252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ba2ca022e9b87077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\netconn_join_leave_group`](../../docs/core_catalog/bindings/net.lm2#L20670)

  **Форма вызова [`netconn_join_leave_group`](../../docs/core_catalog/bindings/net.lm2#L20670):**

  ```lm2
  net\lwip\netconn_join_leave_group(input_conn input_multiaddr input_netif_addr input_join_or_leave)
  ```

  Источник: [api.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-354) · [Адаптер LMX: net.lm2:20659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20659)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_077b6ee95632a86f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_join_leave_group_netif`](../../docs/core_catalog/bindings/net.lm2#L20707)

  **Форма вызова [`netconn_join_leave_group_netif`](../../docs/core_catalog/bindings/net.lm2#L20707):**

  ```lm2
  net\lwip\netconn_join_leave_group_netif(input_conn input_multiaddr input_if_idx input_join_or_leave)
  ```

  Источник: [api.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-356) · [Адаптер LMX: net.lm2:20696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20696)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5ff804526499c886).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

<a id="purpose-tls"></a>
## Защищённые соединения

Настройки защищённого канала связывают транспорт с ключами и проверкой удалённой стороны.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg`, `config`, `ip_type` | Config — подготовленная TLS-конфигурация ALTCP; alloc получает её как arg. Ip_type выбирает IPv4/IPv6 для создаваемого PCB. |
| `ca`, `ca_len`, `cert`, `cert_len` | Сертификаты и их длины в байтах. У create_config_client cert — доверенный CA; в вариантах с собственным ключом cert — сертификат стороны, ca — доверенные CA. |
| `privkey`, `privkey_len`, `privkey_pass`, `privkey_pass_len` | Закрытый ключ и его длина; пароль зашифрованного ключа передаётся отдельным массивом байтов с длиной. |
| `cert_count`, `dest`, `ctx` | Cert_count задаёт число пар ключ/сертификат в серверной конфигурации. Dest — инициализируемая TLS session; ctx — инициализируемый сетевой контекст Mbed TLS. |

- [`net\altcp_tls_alloc`](../../docs/core_catalog/bindings/net.lm2#L19956)

  altcp_allocator_t / `altcp_new`. 'arg'  должен содержать структуру altcp_tls_config *.

  **Форма вызова [`altcp_tls_alloc`](../../docs/core_catalog/bindings/net.lm2#L19956):**

  ```lm2
  net\lwip\altcp_tls_alloc(input_arg input_ip_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта стандартная function allocator создает плату altcp для TLS поверх TCP.

  </details>

  **Реализация C:** [altcp_alloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-80)

  Источник: [altcp_alloc.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-77) · [altcp_tls.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:19941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19941)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ccbf318900e82b72).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_client`](../../docs/core_catalog/bindings/net.lm2#L20227)

  **Форма вызова [`altcp_tls_create_config_client`](../../docs/core_catalog/bindings/net.lm2#L20227):**

  ```lm2
  net\lwip\altcp_tls_create_config_client(input_cert input_cert_len)
  ```

  Источник: [altcp_tls.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:20219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20219) · [altcp_tls.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:20219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20219)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fcefb326e4b4cf56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/bindings/net.lm2#L20253)

  **Форма вызова [`altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/bindings/net.lm2#L20253):**

  ```lm2
  net\lwip\altcp_tls_create_config_client_2wayauth(input_ca input_ca_len input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Источник: [altcp_tls.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:20232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20232) · [altcp_tls.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:20232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20232)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0829e8439f9b638c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_server`](../../docs/core_catalog/bindings/net.lm2#L25434)

  **Форма вызова [`altcp_tls_create_config_server`](../../docs/core_catalog/bindings/net.lm2#L25434):**

  ```lm2
  net\lwip\altcp_tls_create_config_server(input_cert_count)
  ```

  Источник: [altcp_tls.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:25429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25429) · [altcp_tls.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:25429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25429)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b6bf686c183d2aad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20275)

  altcp_tls_config_server_add_privkey_cert)

  **Форма вызова [`altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20275):**

  ```lm2
  net\lwip\altcp_tls_create_config_server_privkey_cert(input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Источник: [altcp_tls.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:20258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20258) · [altcp_tls.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:20258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20258)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_39413472d0a59ea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_init_session`](../../docs/core_catalog/bindings/net.lm2#L24167)

  **Форма вызова [`altcp_tls_init_session`](../../docs/core_catalog/bindings/net.lm2#L24167):**

  ```lm2
  net\lwip\altcp_tls_init_session(input_dest)
  ```

  Источник: [altcp_tls.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-164) · [Адаптер LMX: net.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156) · [altcp_tls.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-168) · [Адаптер LMX: net.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0881a614d35461ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_new`](../../docs/core_catalog/bindings/net.lm2#L20595)

  Эта стандартная function allocator создает плату altcp для TLS поверх TCP.

  **Форма вызова [`altcp_tls_new`](../../docs/core_catalog/bindings/net.lm2#L20595):**

  ```lm2
  net\lwip\altcp_tls_new(input_config input_ip_type)
  ```

  **Реализация C:** [altcp_alloc.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-61)

  Источник: [altcp_alloc.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-58) · [altcp_tls.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:20586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20586)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f6dab84e2a4e7cda).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_init`](../../docs/core_catalog/bindings/net.lm2#L26582)

  Инициализировать context. Просто подготавливает context к безопасному использованию или освобождению.

  **Форма вызова [`mbedtls_net_init`](../../docs/core_catalog/bindings/net.lm2#L26582):**

  ```lm2
  net\mbedtls\mbedtls_net_init(input_ctx)
  ```

  <a id="worked-capi_8cd877f4e5b94e37"></a>
  **Пример на LMX · `mbedtls_net_init`**

  Вызовем `mbedtls_net_init` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\mbedtls\mbedtls_net_init(ctx)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context

  </details>

  **Реализация C:** [net_sockets.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-148)

  Источник: [net_sockets.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-145) · [net_sockets.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:26565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8cd877f4e5b94e37).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `config`, `conf`, `privkey`, `privkey_len`, `privkey_pass`, `privkey_pass_len`, `cert`, `cert_len` | Config/conf получает пару закрытый ключ/сертификат и пароль ключа при необходимости; длины соответствующих массивов задаются в байтах. |
| `protos` | Список имён ALPN-протоколов, завершённый NULL, в порядке предпочтения. |
| `conn`, `from` | Conn — TLS-соединение ALTCP; from содержит сохранённую session для возобновления. |
| `ctx` | Сетевой контекст Mbed TLS, переводимый в блокирующий или неблокирующий режим. |

- [`net\altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20567)

  **Форма вызова [`altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20567):**

  ```lm2
  net\lwip\altcp_tls_config_server_add_privkey_cert(input_config input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Источник: [altcp_tls.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:20548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20548) · [altcp_tls.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:20548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20548)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d6f4dec4153c00cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L20543)

  **Форма вызова [`altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L20543):**

  ```lm2
  net\lwip\altcp_tls_configure_alpn_protocols(input_conf input_protos)
  ```

  Источник: [altcp_tls.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:20535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20535) · [altcp_tls.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-111) · [Адаптер LMX: net.lm2:20535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20535)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1eda2fe7a4e9d468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_set_session`](../../docs/core_catalog/bindings/net.lm2#L20478)

  **Форма вызова [`altcp_tls_set_session`](../../docs/core_catalog/bindings/net.lm2#L20478):**

  ```lm2
  net\lwip\altcp_tls_set_session(input_conn input_from)
  ```

  Источник: [altcp_tls.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20471) · [altcp_tls.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-182) · [Адаптер LMX: net.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20471)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bd7fe033d1045c6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_set_block`](../../docs/core_catalog/bindings/net.lm2#L26554)

  Установить блокировку socket

  **Результат:** 0 в случае успеха или ненулевой error code.

  **Форма вызова [`mbedtls_net_set_block`](../../docs/core_catalog/bindings/net.lm2#L26554):**

  ```lm2
  net\mbedtls\mbedtls_net_set_block(input_ctx)
  ```

  <a id="worked-capi_8d04b65ac68cfe7e"></a>
  **Пример на LMX · `mbedtls_net_set_block`**

  Проверим, успешно ли завершился вызов `mbedtls_net_set_block`.

  ```lm2
  int: status := net\mbedtls\mbedtls_net_set_block(ctx)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите блокировку или неблокировку socket

  </details>

  **Реализация C:** [net_sockets.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-425)

  Источник: [net_sockets.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-422) · [net_sockets.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-188) · [Адаптер LMX: net.lm2:26547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d04b65ac68cfe7e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_set_nonblock`](../../docs/core_catalog/bindings/net.lm2#L26561)

  Установить socket неблокирующим

  **Результат:** 0 в случае успеха или ненулевой error code.

  **Форма вызова [`mbedtls_net_set_nonblock`](../../docs/core_catalog/bindings/net.lm2#L26561):**

  ```lm2
  net\mbedtls\mbedtls_net_set_nonblock(input_ctx)
  ```

  **Реализация C:** [net_sockets.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-436)

  Источник: [net_sockets.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-197) · [Адаптер LMX: net.lm2:26547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26547) · [net_sockets.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-204) · [Адаптер LMX: net.lm2:26547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7828e60ef93aeca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `config`, `inner_pcb`, `ctx` | Conn/ctx выбирает соединение. Wrap создаёт TLS-слой с config поверх уже существующего inner_pcb. |
| `bind_ctx`, `client_ctx`, `client_ip`, `buf_size`, `cip_len` | Accept принимает соединение от bind_ctx в client_ctx. Client_ip получает адрес клиента, buf_size задаёт ёмкость в байтах, cip_len возвращает длину адреса. |
| `bind_ip`, `host`, `port`, `proto` | Bind_ip выбирает локальный адрес, host — удалённый узел; port — строка порта/службы, proto — TCP или UDP. |
| `buf`, `len` | Send читает len байтов из buf; recv записывает в buf не больше len байтов. Успешный результат сообщает фактическое число переданных байтов. |
| `rw`, `timeout`, `usec` | Rw выбирает ожидание чтения/записи. Timeout у poll и recv_timeout измеряется в миллисекундах; usec у net_usleep — в микросекундах. |
| `public_key`, `secret_key` | Выходные объекты пары ключей подписи Cute Net; sign_keygen заполняет оба. |

- [`net\altcp_tls_context`](../../docs/core_catalog/bindings/net.lm2#L24099)

  **Форма вызова [`altcp_tls_context`](../../docs/core_catalog/bindings/net.lm2#L24099):**

  ```lm2
  net\lwip\altcp_tls_context(input_conn)
  ```

  Источник: [altcp_tls.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-147) · [Адаптер LMX: net.lm2:24094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24094) · [altcp_tls.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-151) · [Адаптер LMX: net.lm2:24094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24094)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d84052a48628292d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_wrap`](../../docs/core_catalog/bindings/net.lm2#L20581)

  **Форма вызова [`altcp_tls_wrap`](../../docs/core_catalog/bindings/net.lm2#L20581):**

  ```lm2
  net\lwip\altcp_tls_wrap(input_config input_inner_pcb)
  ```

  Источник: [altcp_tls.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:20572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20572) · [altcp_tls.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-132) · [Адаптер LMX: net.lm2:20572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20572)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_feac1cc97b36d2fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_crypto_generate_key`](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_fcfea6b32cc1ad85)

  Генерирует криптографический ключ криптографически безопасным способом.

  **Форма вызова `cn_crypto_generate_key`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_net.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5388) · [Описание LMX: bundles_extra_cute_net.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=ru#line-180)

  Источник: [cute_net.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-287) · [Описание LMX: bundles_extra_cute_net.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=ru#line-180) · [cute_net.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-290) · [Описание LMX: bundles_extra_cute_net.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=ru#line-180)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_fcfea6b32cc1ad85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_crypto_sign_keygen`](../../docs/core_catalog/bindings/net.lm2#L3955)

  Создает криптографически безопасную пару ключей, используемую для облегчения использования token подключения.

  **Форма вызова [`cn_crypto_sign_keygen`](../../docs/core_catalog/bindings/net.lm2#L3955):**

  ```lm2
  net\cute_net\cn_crypto_sign_keygen(input_public_key input_secret_key)
  ```

  **Реализация в заголовке:** [cute_net.h:5402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5402) · [Адаптер LMX: net.lm2:3947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3947)

  Источник: [cute_net.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-297) · [Адаптер LMX: net.lm2:3947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3947) · [cute_net.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-300) · [Адаптер LMX: net.lm2:3947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3947)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5fd95a1d11d639ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\mbedtls_net_accept`](../../docs/core_catalog/bindings/net.lm2#L26521)

  Принять соединение от удаленного клиента

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_BIND_FAILED,
  MBEDTLS_ERR_NET_ACCEPT_FAILED, или MBEDTLS_ERR_NET_BUFFER_TOO_SMALL, если buf_size слишком мал, MBEDTLS_ERR_SSL_WANT_READ, если для bind_fd установлено значение неблокировки, и метод Accept() будет блокироваться.

  **Форма вызова [`mbedtls_net_accept`](../../docs/core_catalog/bindings/net.lm2#L26521):**

  ```lm2
  net\mbedtls\mbedtls_net_accept(input_bind_ctx input_client_ctx input_client_ip input_buf_size input_cip_len)
  ```

  **Реализация C:** [net_sockets.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-315)

  Источник: [net_sockets.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:26504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26504) · [net_sockets.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-157) · [Адаптер LMX: net.lm2:26504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a973079749e50d31).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_bind`](../../docs/core_catalog/bindings/net.lm2#L26481)

  Создайте принимающий socket на порту bind_ip:port в выбранном протоколе. Если bind_ip == NULL, all связаны интерфейсы.

  **Результат:** 0 в случае успеха или одно из:
  MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_UNKNOWN_HOST,
  MBEDTLS_ERR_NET_BIND_FAILED,
  MBEDTLS_ERR_NET_LISTEN_FAILED

  **Форма вызова [`mbedtls_net_bind`](../../docs/core_catalog/bindings/net.lm2#L26481):**

  ```lm2
  net\mbedtls\mbedtls_net_bind(input_ctx input_bind_ip input_port input_proto)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте socket прослушивания на bind_ip:port.

  примечание: независимо от протокола открывает socket и привязывает их.
  Кроме того, настройте прослушивание socket, если протокол TCP.

  </details>

  **Реализация C:** [net_sockets.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-203)

  Источник: [net_sockets.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-200) · [net_sockets.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:26467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_debfc513d1a2f0f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_connect`](../../docs/core_catalog/bindings/net.lm2#L26499)

  Инициировать соединение с хостом: портом в данном протоколе.

  **Результат:** 0 в случае успеха или одно из:
  MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_UNKNOWN_HOST,
  MBEDTLS_ERR_NET_CONNECT_FAILED

  **Форма вызова [`mbedtls_net_connect`](../../docs/core_catalog/bindings/net.lm2#L26499):**

  ```lm2
  net\mbedtls\mbedtls_net_connect(input_ctx input_host input_port input_proto)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициируйте соединение TCP с хостом:порт и заданным протоколом.

  Примечание. Устанавливает socket в подключенный режим даже с UDP.

  </details>

  **Реализация C:** [net_sockets.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-156)

  Источник: [net_sockets.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-153) · [net_sockets.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-102) · [Адаптер LMX: net.lm2:26485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_42573b1194730912).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_poll`](../../docs/core_catalog/bindings/net.lm2#L26542)

  Проверьте и подождите, пока context будет готов для чтения/записи.

  **Результат:** bitmask, состоящая из MBEDTLS_NET_POLL_READ/WRITE
  on, успеха или timeout, или отрицательного кода возврата в противном случае.

  **Форма вызова [`mbedtls_net_poll`](../../docs/core_catalog/bindings/net.lm2#L26542):**

  ```lm2
  net\mbedtls\mbedtls_net_poll(input_ctx input_rw input_timeout)
  ```

  <a id="worked-capi_413f233c225db932"></a>
  **Пример на LMX · `mbedtls_net_poll`**

  Сверим ответ `mbedtls_net_poll` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\mbedtls\mbedtls_net_poll(ctx rw timeout)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте, доступны ли данные в socket

  Примечание. Текущая реализация этой function использует select() и возвращает ошибку, если file descriptor равен `FD_SETSIZE` или выше.

  </details>

  **Реализация C:** [net_sockets.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-451)

  Источник: [net_sockets.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-447) · [net_sockets.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-161) · [Адаптер LMX: net.lm2:26526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_413f233c225db932).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_recv`](../../docs/core_catalog/bindings/net.lm2#L26441)

  Прочитайте не более символов 'len'. Если ошибок не возникает, возвращается фактическая прочитанная сумма.

  **Результат:** количество полученных byte или ненулевой error code; с неблокирующим socket MBEDTLS_ERR_SSL_WANT_READ указывает, что read() будет блокироваться.

  **Форма вызова [`mbedtls_net_recv`](../../docs/core_catalog/bindings/net.lm2#L26441):**

  ```lm2
  net\mbedtls\mbedtls_net_recv(input_ctx input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочитайте не более символов 'len'.

  </details>

  **Реализация C:** [net_sockets.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-538)

  Источник: [net_sockets.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-535) · [net_sockets.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-216) · [Адаптер LMX: net.lm2:26429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d512b3e29e5dd99b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_recv_timeout`](../../docs/core_catalog/bindings/net.lm2#L26462)

  Прочитайте не более символов 'len', блокируя не более 'timeout' секунд. Если ошибок не возникает, возвращается фактическая прочитанная сумма.

  **Результат:** Количество byte, полученных в случае успеха.
  MBEDTLS_ERR_SSL_TIMEOUT, если истекло время ожидания операции.
  MBEDTLS_ERR_SSL_WANT_READ, если прерывается сигналом.
  Еще один отрицательный error code (MBEDTLS_ERR_NET_xxx) для других сбоев.

  **Форма вызова [`mbedtls_net_recv_timeout`](../../docs/core_catalog/bindings/net.lm2#L26462):**

  ```lm2
  net\mbedtls\mbedtls_net_recv_timeout(input_ctx input_buf input_len input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтение не более символов 'len', блокировка не более 'timeout' мс.

  Примечание. Текущая реализация этой function использует select() и возвращает ошибку, если file descriptor равен `FD_SETSIZE` или выше.

  Примечание. Эта function будет блокироваться (до тех пор, пока данные не станут доступны или не истечет timeout), даже если socket установлен в неблокирующий режим. Обработка timeout с помощью неблокирующего чтения требует другой стратегии.

  </details>

  **Реализация C:** [net_sockets.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-579)

  Источник: [net_sockets.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-576) · [net_sockets.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-244) · [Адаптер LMX: net.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_70a01f87cb518a1c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_send`](../../docs/core_catalog/bindings/net.lm2#L26424)

  Введите не более символов 'len'. Если ошибок не возникает, возвращается фактическая записанная сумма.

  **Результат:** количество отправленных byte или ненулевой error code; с неблокирующим socket MBEDTLS_ERR_SSL_WANT_WRITE указывает, что write() будет блокироваться.

  **Форма вызова [`mbedtls_net_send`](../../docs/core_catalog/bindings/net.lm2#L26424):**

  ```lm2
  net\mbedtls\mbedtls_net_send(input_ctx input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Введите не более 'len' символов.

  </details>

  **Реализация C:** [net_sockets.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-627)

  Источник: [net_sockets.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-624) · [net_sockets.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-230) · [Адаптер LMX: net.lm2:26412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5fbedf1fd49f124c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_usleep`](../../docs/core_catalog/bindings/net.lm2#L26592)

  Портативный помощник для сна

  **Форма вызова [`mbedtls_net_usleep`](../../docs/core_catalog/bindings/net.lm2#L26592):**

  ```lm2
  net\mbedtls\mbedtls_net_usleep(input_usec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реальное количество времени сна не будет меньше, чем гранулярность timeout select() (обычно 10 мс).

  </details>

  **Реализация C:** [net_sockets.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-518)

  Источник: [net_sockets.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-206) · [Адаптер LMX: net.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26587) · [net_sockets.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-214) · [Адаптер LMX: net.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_78e24bf05d300383).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conf` — ALT TCP TLS config, `dest` — сохранённая TLS session, `ctx` — Mbed TLS network context. Соответствующая free/close-функция завершает работу выбранного объекта.

- [`net\altcp_tls_free_config`](../../docs/core_catalog/bindings/net.lm2#L24151)

  **Форма вызова [`altcp_tls_free_config`](../../docs/core_catalog/bindings/net.lm2#L24151):**

  ```lm2
  net\lwip\altcp_tls_free_config(input_conf)
  ```

  Источник: [altcp_tls.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24146) · [altcp_tls.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-116) · [Адаптер LMX: net.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d2c8dc56eaa9a276).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_free_entropy`](../../docs/core_catalog/bindings/net.lm2#L23594)

  **Форма вызова [`altcp_tls_free_entropy`](../../docs/core_catalog/bindings/net.lm2#L23594):**

  ```lm2
  net\lwip\altcp_tls_free_entropy()
  ```

  Источник: [altcp_tls.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [altcp_tls.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_761a3fc95ad5e325).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_free_session`](../../docs/core_catalog/bindings/net.lm2#L24161)

  **Форма вызова [`altcp_tls_free_session`](../../docs/core_catalog/bindings/net.lm2#L24161):**

  ```lm2
  net\lwip\altcp_tls_free_session(input_dest)
  ```

  Источник: [altcp_tls.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-184) · [Адаптер LMX: net.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156) · [altcp_tls.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-188) · [Адаптер LMX: net.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f87be717a1d614d2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_close`](../../docs/core_catalog/bindings/net.lm2#L26570)

  Закрывает соединение и освобождает связанные данные

  **Форма вызова [`mbedtls_net_close`](../../docs/core_catalog/bindings/net.lm2#L26570):**

  ```lm2
  net\mbedtls\mbedtls_net_close(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закрыть соединение

  Примечание. Эта function освобождает и очищает данные, связанные с context, но не освобождает memory, на которую указывает `ctx.`. За эту memory отвечает вызывающая сторона.

  </details>

  **Реализация C:** [net_sockets.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-668)

  Источник: [net_sockets.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-665) · [net_sockets.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-273) · [Адаптер LMX: net.lm2:26565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ad7d4e7f6446a0bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_free`](../../docs/core_catalog/bindings/net.lm2#L26576)

  Грамотно закройте соединение и освободите связанные данные.

  **Форма вызова [`mbedtls_net_free`](../../docs/core_catalog/bindings/net.lm2#L26576):**

  ```lm2
  net\mbedtls\mbedtls_net_free(input_ctx)
  ```

  <a id="worked-capi_6007b5bdcced1ee3"></a>
  **Пример на LMX · `mbedtls_net_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\mbedtls\mbedtls_net_free(ctx)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mbedtls_net_free`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Грамотно закройте соединение

  Примечание. Эта function освобождает и очищает данные, связанные с context, но не освобождает memory, на которую указывает `ctx.`. За эту memory отвечает вызывающая сторона.

  </details>

  **Реализация C:** [net_sockets.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-682)

  Источник: [net_sockets.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=ru#line-679) · [net_sockets.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=ru#line-284) · [Адаптер LMX: net.lm2:26565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-26565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6007b5bdcced1ee3).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `dest` | Conn — действующее TLS-соединение ALTCP; get_session записывает его session в dest. |
| `data`, `byte_count` | Random_bytes заполняет data указанным числом случайных байтов. |

- [`net\altcp_tls_get_session`](../../docs/core_catalog/bindings/net.lm2#L20467)

  **Форма вызова [`altcp_tls_get_session`](../../docs/core_catalog/bindings/net.lm2#L20467):**

  ```lm2
  net\lwip\altcp_tls_get_session(input_conn input_dest)
  ```

  Источник: [altcp_tls.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-170) · [Адаптер LMX: net.lm2:20459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20459) · [altcp_tls.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-175) · [Адаптер LMX: net.lm2:20459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20459)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b1ba81215c310ac0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_crypto_random_bytes`](../../docs/core_catalog/bindings/net.lm2#L3838)

  Заполняет buffer криптографически безопасным способом (т. е. медленным способом).

  **Форма вызова [`cn_crypto_random_bytes`](../../docs/core_catalog/bindings/net.lm2#L3838):**

  ```lm2
  net\cute_net\cn_crypto_random_bytes(input_data input_byte_count)
  ```

  <a id="worked-capi_289e8abe792de50c"></a>
  **Пример на LMX · `cn_crypto_random_bytes`**

  Посчитаем вызовы `cn_crypto_random_bytes` при обработке очередного элемента.

  ```lm2
  if: hasItem
      net\cute_net\cn_crypto_random_bytes(data byte_count)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [cute_net.h:5396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5396) · [Адаптер LMX: net.lm2:3831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3831)

  Источник: [cute_net.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-292) · [Адаптер LMX: net.lm2:3831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3831) · [cute_net.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:3831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3831)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_289e8abe792de50c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

<a id="purpose-packet-coding"></a>
## Сжатие и контроль пакетов

Сжатие изменяет представление передаваемого блока, а контрольное значение проверяет его содержимое.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | Контекст range coder, полученный через create; compress/decompress используют его, destroy освобождает. |
| `buffers`, `bufferCount` | В crc32 buffers — входной массив ENetBuffer, bufferCount — число его элементов. |
| `inBuffers`, `inBufferCount`, `inLimit`, `inData` | Compress читает inBufferCount входных участков, суммарно не больше inLimit байтов. Decompress читает непрерывный inData длиной inLimit байтов. |
| `outData`, `outLimit` | Выходная память и её ёмкость в байтах. Результат compress/decompress сообщает записанную длину. |
| `commandNumber` | Код команды ENet, размер протокольного представления которой запрашивается. |

- [`net\enet_crc32`](../../docs/core_catalog/bindings/net.lm2#L9184)

  **Форма вызова [`enet_crc32`](../../docs/core_catalog/bindings/net.lm2#L9184):**

  ```lm2
  net\enet\enet_crc32(input_arg1 input_arg2)
  ```

  **Реализация C:** [packet.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-138)

  Источник: [enet.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-565) · [Адаптер LMX: net.lm2:9177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9177) · [packet.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-138)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_b3a8b3aa63ccd350).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:565 (enet: enet_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-565) · [Адаптер LMX: net.lm2:9177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9177)

- [`net\enet_protocol_command_size`](../../docs/core_catalog/bindings/net.lm2#L8527)

  **Форма вызова [`enet_protocol_command_size`](../../docs/core_catalog/bindings/net.lm2#L8527):**

  ```lm2
  net\enet\enet_protocol_command_size(input_arg1)
  ```

  <a id="worked-capi_b5516530af5164eb"></a>
  **Пример на LMX · `enet_protocol_command_size`**

  Сравним результат `enet_protocol_command_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := net\enet\enet_protocol_command_size(inputEnetUint81)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [protocol.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-30)

  Источник: [enet.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-609) · [Адаптер LMX: net.lm2:8522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8522) · [protocol.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_b5516530af5164eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:609 (enet: enet_protocol_command_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-609) · [Адаптер LMX: net.lm2:8522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8522)

- [`net\enet_range_coder_compress`](../../docs/core_catalog/bindings/net.lm2#L9105)

  **Форма вызова [`enet_range_coder_compress`](../../docs/core_catalog/bindings/net.lm2#L9105):**

  ```lm2
  net\enet\enet_range_coder_compress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [compress.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-247)

  Источник: [enet.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-606) · [Адаптер LMX: net.lm2:9089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9089)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_b2897c3dec76974c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:606 (enet: enet_range_coder_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-606) · [Адаптер LMX: net.lm2:9089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9089)

- [`net\enet_range_coder_create`](../../docs/core_catalog/bindings/net.lm2#L9227)

  **Форма вызова [`enet_range_coder_create`](../../docs/core_catalog/bindings/net.lm2#L9227):**

  ```lm2
  net\enet\enet_range_coder_create()
  ```

  **Реализация C:** [compress.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-49)

  Источник: [enet.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-604) · [Адаптер LMX: net.lm2:9222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9222)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_dec1cb83e989efbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:604 (enet: enet_range_coder_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-604) · [Адаптер LMX: net.lm2:9222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9222)

- [`net\enet_range_coder_decompress`](../../docs/core_catalog/bindings/net.lm2#L9123)

  **Форма вызова [`enet_range_coder_decompress`](../../docs/core_catalog/bindings/net.lm2#L9123):**

  ```lm2
  net\enet\enet_range_coder_decompress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [compress.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-499)

  Источник: [enet.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-607) · [Адаптер LMX: net.lm2:9110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9110) · [compress.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-499)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_4d9398543313e134).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:607 (enet: enet_range_coder_decompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-607) · [Адаптер LMX: net.lm2:9110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9110)

- [`net\enet_range_coder_destroy`](../../docs/core_catalog/bindings/net.lm2#L9249)

  **Форма вызова [`enet_range_coder_destroy`](../../docs/core_catalog/bindings/net.lm2#L9249):**

  ```lm2
  net\enet\enet_range_coder_destroy(input_arg1)
  ```

  **Реализация C:** [compress.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-59)

  Источник: [enet.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-605) · [Адаптер LMX: net.lm2:9240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9240) · [compress.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_b425c33a8661a454).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:605 (enet: enet_range_coder_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-605) · [Адаптер LMX: net.lm2:9240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9240)

[Все группы операторов](../operators.ru.md)
