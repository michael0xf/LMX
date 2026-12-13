# Соединения TCP

Соединения TCP — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

TCP предоставляет упорядоченный поток байтов. Клиент устанавливает соединение, сервер принимает его через слушающий endpoint; затем обработчики передают данные и подтверждают их потребление. Закрытие соединения и аварийный abort имеют разные последствия для незавершённого обмена.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18701) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-tcp"></a>
## Соединения TCP

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `allocator` | Conn/pcb хранит состояние TCP-соединения; allocator создаёт слои ALTCP. |
| `ipaddr`, `port`, `backlog` | Bind задаёт локальный адрес/порт, connect — удалённый. Backlog ограничивает очередь ещё не принятых соединений. |
| `accept`, `connected`, `err` | Accept и connected — callbacks принятия и завершения подключения. В listen_with_backlog_and_err err получает код ошибки. |

- [`net\altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24126)

  **Форма вызова [`altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24126):**

  ```lm2
  net\lwip\altcp_abort(input_conn)
  ```

  **Реализация C:** [altcp.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-342)

  Источник: [altcp.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122) · [altcp.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_167970078aaf6999).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:113 (lwip: altcp_abort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

- [`net\altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L20297)

  **Форма вызова [`altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L20297):**

  ```lm2
  net\lwip\altcp_accept(input_conn input_accept)
  ```

  **Реализация C:** [altcp.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-225)

  Источник: [altcp.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:20291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20291)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4f020501eaabe05d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:97 (lwip: altcp_accept)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:20291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20291)

- [`net\altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L20438)

  **Форма вызова [`altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L20438):**

  ```lm2
  net\lwip\altcp_bind(input_conn input_ipaddr input_port)
  ```

  **Реализация C:** [altcp.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-303)

  Источник: [altcp.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:20429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20429)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fdadd654df4e5d43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:104 (lwip: altcp_bind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:20429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20429)

- [`net\altcp_close`](../../docs/core_catalog/bindings/net.lm2#L24076)

  **Форма вызова [`altcp_close`](../../docs/core_catalog/bindings/net.lm2#L24076):**

  ```lm2
  net\lwip\altcp_close(input_conn)
  ```

  **Реализация C:** [altcp.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-354)

  Источник: [altcp.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:24071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24071)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2dcb09b6ef6eac08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:114 (lwip: altcp_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:24071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24071)

- [`net\altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L20454)

  **Форма вызова [`altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L20454):**

  ```lm2
  net\lwip\altcp_connect(input_conn input_ipaddr input_port input_connected)
  ```

  **Реализация C:** [altcp.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-316)

  Источник: [altcp.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:20443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20443)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_51a31c8238bd0213).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:105 (lwip: altcp_connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:20443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20443)

- [`net\altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L20530)

  вернуть conn для совместимости исходного кода только с callback tcp API

  **Форма вызова [`altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L20530):**

  ```lm2
  net\lwip\altcp_listen_with_backlog_and_err(input_conn input_backlog input_err)
  ```

  **Реализация C:** [altcp.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-329)

  Источник: [altcp.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-107) · [Адаптер LMX: net.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20520) · [altcp.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20520)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1680056830f5a33b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:108 (lwip: altcp_listen_with_backlog_and_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20520)

- [`net\altcp_new`](../../docs/core_catalog/bindings/net.lm2#L23838)

  **Форма вызова [`altcp_new`](../../docs/core_catalog/bindings/net.lm2#L23838):**

  ```lm2
  net\lwip\altcp_new(input_allocator)
  ```

  **Реализация C:** [altcp.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-174)

  Источник: [altcp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23833)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b5bb4ba2351bcba2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:92 (lwip: altcp_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23833)

- [`net\altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L23843)

  **Форма вызова [`altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L23843):**

  ```lm2
  net\lwip\altcp_new_ip6(input_allocator)
  ```

  **Реализация C:** [altcp.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-164)

  Источник: [altcp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23833)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ced041dcf99e7942).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:93 (lwip: altcp_new_ip6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23833)

- [`net\tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24614)

  **Форма вызова [`tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24614):**

  ```lm2
  net\lwip\tcp_abort(input_pcb)
  ```

  **Реализация C:** [tcp.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-638)

  Источник: [tcp.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-626) · [tcp.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-466) · [Адаптер LMX: net.lm2:24610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24610)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_921dcc2562d70518).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L22663)

  **Форма вызова [`tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L22663):**

  ```lm2
  net\lwip\tcp_accept(input_pcb input_accept)
  ```

  **Реализация C:** [tcp.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2086)

  Источник: [tcp.c:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2075) · [tcp.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-419) · [Адаптер LMX: net.lm2:22656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22656)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d2be99586b60472).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24619)

  **Форма вызова [`tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24619):**

  ```lm2
  net\lwip\tcp_backlog_accepted(input_pcb)
  ```

  **Реализация C:** [tcp.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-317)

  Источник: [tcp.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-307) · [tcp.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-449) · [Адаптер LMX: net.lm2:24610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24610)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_83a063b15dbf558e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L22621)

  **Результат:** ERR_USE, если порт уже используется. ERR_VAL, если привязка не удалась, поскольку PCB не находится в допустимом состоянии. ERR_OK, если привязка.

  **Форма вызова [`tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L22621):**

  ```lm2
  net\lwip\tcp_bind(input_pcb input_ipaddr input_port)
  ```

  **Реализация C:** [tcp.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-662)

  Источник: [tcp.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-643) · [tcp.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-458) · [Адаптер LMX: net.lm2:22610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22610)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dddf693fb50c4884).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24600)

  **Результат:** ERR_OK, если соединение было закрыто, другой err_t, если закрытие не удалось и плата не освобождена

  **Форма вызова [`tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24600):**

  ```lm2
  net\lwip\tcp_close(input_pcb)
  ```

  **Реализация C:** [tcp.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-484)

  Источник: [tcp.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-462) · [tcp.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:24594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24594)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79c1d9205fc4c646).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L22640)

  **Результат:** ERR_VAL, если указаны недопустимые argument. ERR_OK, если запрос на соединение отправлен. Другие значения err_t, если запрос на соединение не может быть отправлен.

  **Форма вызова [`tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L22640):**

  ```lm2
  net\lwip\tcp_connect(input_pcb input_ipaddr input_port input_connected)
  ```

  **Реализация C:** [tcp.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1071)

  Источник: [tcp.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1041) · [tcp.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-461) · [Адаптер LMX: net.lm2:22626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22626)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79d6cadf5474cbf2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22733)

  **Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

  **Форма вызова [`tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22733):**

  ```lm2
  net\lwip\tcp_listen_with_backlog(input_pcb input_backlog)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: исходный tcp_pcb освобожден. Поэтому эту function следует вызывать следующим образом:
  tpcb = tcp_listen_with_backlog(tpcb, отставание);

  </details>

  **Реализация C:** [tcp.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-826)

  Источник: [tcp.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-792) · [tcp.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-465) · [Адаптер LMX: net.lm2:22725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22725)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3c5bd93c93594f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22785)

  **Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

  **Форма вызова [`tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22785):**

  ```lm2
  net\lwip\tcp_listen_with_backlog_and_err(input_pcb input_backlog input_err)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: исходный tcp_pcb освобожден. Поэтому эту function следует вызывать следующим образом:
  tpcb = tcp_listen_with_backlog_and_err(tpcb, отставание, &err);

  </details>

  **Реализация C:** [tcp.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-849)

  Источник: [tcp.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-832) · [tcp.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-464) · [Адаптер LMX: net.lm2:22775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22775)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e7c9200156bce560).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_new`](../../docs/core_catalog/bindings/net.lm2#L23529)

  Интерфейс прикладной программы:

  **Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

  **Форма вызова [`tcp_new`](../../docs/core_catalog/bindings/net.lm2#L23529):**

  ```lm2
  net\lwip\tcp_new()
  ```

  <a id="worked-capi_ed342546807edecb"></a>
  **Пример на LMX · `tcp_new`**

  Сохраним адрес, возвращённый `tcp_new`, и проверим его перед обращением к данным.

  ```lm2
  @net\lwip\struct_tcp_pcb: address := net\lwip\tcp_new()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [tcp.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1953)

  Источник: [tcp.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1937) · [tcp.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-410) · [Адаптер LMX: net.lm2:23522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23522)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed342546807edecb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `tpcb`, `ip_type`, `local`, `s` | Conn/pcb выбирает соединение; wrap получает существующий tpcb, alloc — семейство ip_type. Local выбирает локальную или удалённую сторону запроса адреса/порта. S — TCP state для текстового представления. |
| `arg`, `id` | Arg связывает данные с callbacks или со слотом дополнительных данных id. У altcp_tcp_alloc arg не используется. |
| `err`, `poll`, `sent`, `interval` | Err/poll/sent устанавливают callbacks ошибки, периодического обслуживания и подтверждения отправленных байтов. Interval у poll задаёт число тактов TCP coarse timer. |
| `idle`, `intvl`, `count` | Keepalive использует idle и intvl в миллисекундах; count — число проверочных пакетов до признания соединения потерянным. |
| `prio`, `shut_rx`, `shut_tx` | Prio задаёт приоритет PCB; shut_rx/shut_tx отдельно отключают приём и передачу. |
| `arg3`, `p`, `size` | В lwip_tcp_event arg3 выбирает событие; p передаёт пакет, size — число подтверждённых байтов, err — код результата события. |

- [`net\altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L20424)

  **Форма вызова [`altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L20424):**

  ```lm2
  net\lwip\altcp_arg(input_conn input_arg)
  ```

  **Реализация C:** [altcp.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-213)

  Источник: [altcp.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20418)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0f97c9adcfdb664f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:96 (lwip: altcp_arg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20418)

- [`net\altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L24067)

  **Форма вызова [`altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L24067):**

  ```lm2
  net\lwip\altcp_dbg_get_tcp_state(input_conn)
  ```

  **Реализация C:** [altcp.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-524)

  Источник: [altcp.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:24062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24062)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_04a861666ad9b0a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:139 (lwip: altcp_dbg_get_tcp_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:24062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24062)

- [`net\altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20308)

  **Форма вызова [`altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20308):**

  ```lm2
  net\lwip\altcp_err(input_conn input_err)
  ```

  **Реализация C:** [altcp.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-277)

  Источник: [altcp.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:20302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20302)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f16ba25514e1c52c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:101 (lwip: altcp_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:20302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20302)

- [`net\altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20372)

  **Форма вызова [`altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20372):**

  ```lm2
  net\lwip\altcp_get_ip(input_conn input_local)
  ```

  **Реализация C:** [altcp.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-487)

  Источник: [altcp.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:20365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20365)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7c2db486cf08a3d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:130 (lwip: altcp_get_ip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:20365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20365)

- [`net\altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20383)

  **Форма вызова [`altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20383):**

  ```lm2
  net\lwip\altcp_get_port(input_conn input_local)
  ```

  **Реализация C:** [altcp.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-496)

  Источник: [altcp.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-131) · [Адаптер LMX: net.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20376)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8942f3793bee5799).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:131 (lwip: altcp_get_port)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-131) · [Адаптер LMX: net.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20376)

- [`net\altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L24131)

  **Форма вызова [`altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L24131):**

  ```lm2
  net\lwip\altcp_keepalive_disable(input_conn)
  ```

  **Реализация C:** [altcp.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-506)

  Источник: [altcp.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1ba2dc85393650ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:134 (lwip: altcp_keepalive_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

- [`net\altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L20504)

  **Форма вызова [`altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L20504):**

  ```lm2
  net\lwip\altcp_keepalive_enable(input_conn input_idle input_intvl input_count)
  ```

  **Реализация C:** [altcp.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-514)

  Источник: [altcp.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:20494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20494)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79dea38efad403ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:135 (lwip: altcp_keepalive_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:20494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20494)

- [`net\altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L24108)

  **Форма вызова [`altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L24108):**

  ```lm2
  net\lwip\altcp_mss(input_conn)
  ```

  **Реализация C:** [altcp.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-406)

  Источник: [altcp.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5a1247b9785f4a26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:120 (lwip: altcp_mss)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

- [`net\altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L24136)

  **Форма вызова [`altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L24136):**

  ```lm2
  net\lwip\altcp_nagle_disable(input_conn)
  ```

  **Реализация C:** [altcp.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-441)

  Источник: [altcp.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d8102c8048c13c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:123 (lwip: altcp_nagle_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

- [`net\altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L24090)

  **Форма вызова [`altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L24090):**

  ```lm2
  net\lwip\altcp_nagle_disabled(input_conn)
  ```

  **Реализация C:** [altcp.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-457)

  Источник: [altcp.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:24085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24085)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_46f0d3c5cfa264c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:125 (lwip: altcp_nagle_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:24085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24085)

- [`net\altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L24141)

  **Форма вызова [`altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L24141):**

  ```lm2
  net\lwip\altcp_nagle_enable(input_conn)
  ```

  **Реализация C:** [altcp.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-449)

  Источник: [altcp.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-124) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c2bc8e6992499cee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:124 (lwip: altcp_nagle_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-124) · [Адаптер LMX: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

- [`net\altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20321)

  **Форма вызова [`altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20321):**

  ```lm2
  net\lwip\altcp_poll(input_conn input_poll input_interval)
  ```

  **Реализация C:** [altcp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-261)

  Источник: [altcp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:20313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20313)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_63952b9367d7a40f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:100 (lwip: altcp_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:20313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20313)

- [`net\altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20343)

  **Форма вызова [`altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20343):**

  ```lm2
  net\lwip\altcp_sent(input_conn input_sent)
  ```

  **Реализация C:** [altcp.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-249)

  Источник: [altcp.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:20337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20337)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dadb840479cc1027).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:99 (lwip: altcp_sent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:20337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20337)

- [`net\altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L20515)

  **Форма вызова [`altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L20515):**

  ```lm2
  net\lwip\altcp_setprio(input_conn input_prio)
  ```

  **Реализация C:** [altcp.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-470)

  Источник: [altcp.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:20509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20509)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9bfef7abf43a54bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:127 (lwip: altcp_setprio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:20509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20509)

- [`net\altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20397)

  **Форма вызова [`altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20397):**

  ```lm2
  net\lwip\altcp_shutdown(input_conn input_shut_rx input_shut_tx)
  ```

  **Реализация C:** [altcp.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-367)

  Источник: [altcp.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:20388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20388)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cfb052e9019c2c0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:115 (lwip: altcp_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:20388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20388)

- [`net\altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L24113)

  **Форма вызова [`altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L24113):**

  ```lm2
  net\lwip\altcp_sndbuf(input_conn)
  ```

  **Реализация C:** [altcp.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-419)

  Источник: [altcp.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1f656585165371d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:121 (lwip: altcp_sndbuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

- [`net\altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L24118)

  **Форма вызова [`altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L24118):**

  ```lm2
  net\lwip\altcp_sndqueuelen(input_conn)
  ```

  <a id="worked-capi_bad06242905a6e43"></a>
  **Пример на LMX · `altcp_sndqueuelen`**

  Соберём входные данные для `altcp_sndqueuelen` в одном описании метода.

  ```lm2
  ReadAltcpSndqueuelen:
      @net\lwip\struct_altcp_pcb: conn
      return: net\lwip\u16_t
      run:
          return: net\lwip\altcp_sndqueuelen(conn)
  ```

  При вызове `run` получим значение типа `u16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [altcp.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-432)

  Источник: [altcp.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bad06242905a6e43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:122 (lwip: altcp_sndqueuelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

- [`net\altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19949)

  function allocator altcp_tcp соответствует `altcp_allocator_t` / `altcp_new`.

  **Форма вызова [`altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19949):**

  ```lm2
  net\lwip\altcp_tcp_alloc(input_arg input_ip_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pointer arg не используется для TCP.

  </details>

  **Реализация C:** [altcp_tcp.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-218)

  Источник: [altcp_tcp.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-213) · [altcp_tcp.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:19941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19941)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a0d65f43bbf912e9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24633)

  **Форма вызова [`altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24633):**

  ```lm2
  net\lwip\altcp_tcp_wrap(input_tpcb)
  ```

  **Реализация C:** [altcp_tcp.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-225)

  Источник: [altcp_tcp.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=ru#line-64) · [Адаптер LMX: net.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24628)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e51a3601d56b689a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L19917)

  **Форма вызова [`lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L19917):**

  ```lm2
  net\lwip\lwip_tcp_event(input_arg input_pcb input_arg3 input_p input_size input_err)
  ```

  Источник: [tcp.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-402) · [Адаптер LMX: net.lm2:19902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19902)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9706fc665dbc48fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22605)

  **Форма вызова [`tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22605):**

  ```lm2
  net\lwip\tcp_arg(input_pcb input_arg)
  ```

  **Реализация C:** [tcp.c:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1997)

  Источник: [tcp.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1986) · [tcp.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-414) · [Адаптер LMX: net.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2fe60f7cb5be5ca6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24624)

  **Форма вызова [`tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24624):**

  ```lm2
  net\lwip\tcp_backlog_delayed(input_pcb)
  ```

  **Реализация C:** [tcp.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-294)

  Источник: [tcp.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-283) · [tcp.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-448) · [Адаптер LMX: net.lm2:24610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24610)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f73c96ea6e68a8de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L18963)

  flag для parameter "apiflags" в tcp_write

  **Форма вызова [`tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L18963):**

  ```lm2
  net\lwip\tcp_debug_state_str(input_s)
  ```

  **Реализация C:** [tcp.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2364)

  Источник: [tcpbase.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18957) · [tcpbase.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18957)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ee8c62a023e6f0af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_err`](../../docs/core_catalog/bindings/net.lm2#L22674)

  **Форма вызова [`tcp_err`](../../docs/core_catalog/bindings/net.lm2#L22674):**

  ```lm2
  net\lwip\tcp_err(input_pcb input_err)
  ```

  **Реализация C:** [tcp.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2066)

  Источник: [tcp.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2049) · [tcp.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:22668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22668)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_53e0eeedae030c18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L23581)

  для совместимости со старой реализацией

  **Форма вызова [`tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L23581):**

  ```lm2
  net\lwip\tcp_ext_arg_alloc_id()
  ```

  **Реализация C:** [tcp.c:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2581)

  Источник: [tcp.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-484) · [Адаптер LMX: net.lm2:23570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23570) · [tcp.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-488) · [Адаптер LMX: net.lm2:23570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23570)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e0a3063fa1672ab5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L20214)

  **Результат:** pointer данных по данному index

  **Форма вызова [`tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L20214):**

  ```lm2
  net\lwip\tcp_ext_arg_get(input_pcb input_id)
  ```

  **Реализация C:** [tcp.c:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2641)

  Источник: [tcp.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2633) · [tcp.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:20206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20206)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f04e05a435d854d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22770)

  **Форма вызова [`tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22770):**

  ```lm2
  net\lwip\tcp_ext_arg_set(input_pcb input_id input_arg)
  ```

  **Реализация C:** [tcp.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2623)

  Источник: [tcp.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2615) · [tcp.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:22762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22762)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2cfddc7b0fb2aec2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L22687)

  **Форма вызова [`tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L22687):**

  ```lm2
  net\lwip\tcp_poll(input_pcb input_poll input_interval)
  ```

  **Реализация C:** [tcp.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2115)

  Источник: [tcp.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-421) · [Адаптер LMX: net.lm2:22679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22679)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e175607d83e8ae11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L22709)

  **Форма вызова [`tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L22709):**

  ```lm2
  net\lwip\tcp_sent(input_pcb input_sent)
  ```

  **Реализация C:** [tcp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2040)

  Источник: [tcp.c:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2029) · [tcp.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-417) · [Адаптер LMX: net.lm2:22703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22703)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a7bb5ac05d45f76e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22743)

  **Форма вызова [`tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22743):**

  ```lm2
  net\lwip\tcp_setprio(input_pcb input_prio)
  ```

  **Реализация C:** [tcp.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1648)

  Источник: [tcp.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1640) · [tcp.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22737)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_459e094c3f7a434c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22578)

  **Результат:** ERR_OK, если завершение работы прошло успешно (или PCB уже выключен), еще один err_t при ошибке.

  **Форма вызова [`tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22578):**

  ```lm2
  net\lwip\tcp_shutdown(input_pcb input_shut_rx input_shut_tx)
  ```

  **Реализация C:** [tcp.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-515)

  Источник: [tcp.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-501) · [tcp.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-471) · [Адаптер LMX: net.lm2:22568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22568)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3642fe0ea01851e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `recv` | Conn/pcb выбирает соединение; recv устанавливает callback входящих данных. |
| `dataptr`, `len`, `apiflags` | Write ставит len байтов из dataptr в очередь отправки; apiflags задаёт копирование данных и признак продолжения. Recved/tcp_recvd получает число байтов, уже обработанных приложением, и освобождает место в окне приёма. |

- [`net\altcp_output`](../../docs/core_catalog/bindings/net.lm2#L24081)

  **Форма вызова [`altcp_output`](../../docs/core_catalog/bindings/net.lm2#L24081):**

  ```lm2
  net\lwip\altcp_output(input_conn)
  ```

  **Реализация C:** [altcp.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-393)

  Источник: [altcp.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:24071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24071)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b346c0c084de2565).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:118 (lwip: altcp_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:24071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24071)

- [`net\altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20332)

  **Форма вызова [`altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20332):**

  ```lm2
  net\lwip\altcp_recv(input_conn input_recv)
  ```

  **Реализация C:** [altcp.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-237)

  Источник: [altcp.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:20326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20326)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e316a7508634b75e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:98 (lwip: altcp_recv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:20326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20326)

- [`net\altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L20489)

  **Форма вызова [`altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L20489):**

  ```lm2
  net\lwip\altcp_recved(input_conn input_len)
  ```

  **Реализация C:** [altcp.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-291)

  Источник: [altcp.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:20483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20483)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3f201bac1556e16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:103 (lwip: altcp_recved)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:20483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20483)

- [`net\altcp_write`](../../docs/core_catalog/bindings/net.lm2#L20360)

  **Форма вызова [`altcp_write`](../../docs/core_catalog/bindings/net.lm2#L20360):**

  ```lm2
  net\lwip\altcp_write(input_conn input_dataptr input_len input_apiflags)
  ```

  **Реализация C:** [altcp.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-380)

  Источник: [altcp.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:20348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20348)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f11f601de3e57b6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:117 (lwip: altcp_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:20348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20348)

- [`net\netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L20855)

  **Форма вызова [`netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L20855):**

  ```lm2
  net\lwip\netconn_tcp_recvd(input_conn input_len)
  ```

  Источник: [api.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:20848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20848)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_41efdedaa1c19776).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24606)

  **Результат:** ERR_OK, если данные были отправлены или нечего отправить другой err_t при ошибке

  **Форма вызова [`tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24606):**

  ```lm2
  net\lwip\tcp_output(input_pcb)
  ```

  <a id="worked-capi_d34d9d4475a2cdf1"></a>
  **Пример на LMX · `tcp_output`**

  Вызовем `tcp_output` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\lwip\err_t: observed := net\lwip\tcp_output(pcb)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [tcp_out.c:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-1241)

  Источник: [tcp_out.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-1232) · [tcp.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:24594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24594)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d34d9d4475a2cdf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L22698)

  **Форма вызова [`tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L22698):**

  ```lm2
  net\lwip\tcp_recv(input_pcb input_recv)
  ```

  **Реализация C:** [tcp.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2020)

  Источник: [tcp.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2008) · [tcp.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-416) · [Адаптер LMX: net.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22692)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_121d8810588f7bc0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L22720)

  **Форма вызова [`tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L22720):**

  ```lm2
  net\lwip\tcp_recved(input_pcb input_len)
  ```

  **Реализация C:** [tcp.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-972)

  Источник: [tcp.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-962) · [tcp.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-457) · [Адаптер LMX: net.lm2:22714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22714)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f6e28d3724b87d40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_write`](../../docs/core_catalog/bindings/net.lm2#L22563)

  **Результат:** ERR_OK, если поставлен в очередь, другой err_t при ошибке

  **Форма вызова [`tcp_write`](../../docs/core_catalog/bindings/net.lm2#L22563):**

  ```lm2
  net\lwip\tcp_write(input_pcb input_dataptr input_len input_apiflags)
  ```

  **Реализация C:** [tcp_out.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-393)

  Источник: [tcp_out.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-353) · [tcp.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-473) · [Адаптер LMX: net.lm2:22549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22549)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_200d2735f0353561).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `function`, `ctx`, `msg`, `tcpip_init_done`, `arg` | Function вызывается с ctx в TCP/IP-контексте; msg хранит подготовленный callback. Tcpip_init_done получает arg после инициализации стека. |
| `pcb`, `id`, `callbacks` | Pcb и id выбирают слот дополнительных данных; callbacks обслуживают его жизненный цикл. |
| `p`, `inp`, `input_fn` | P — входящий пакет, inp — интерфейс приёма; input_fn выбирает обработчик пакета. |
| `msecs`, `h`, `arg` | Timeout назначает h(arg) через msecs миллисекунд; untimeout отменяет таймер по той же паре h/arg. |

- [`net\tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22757)

  **Форма вызова [`tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22757):**

  ```lm2
  net\lwip\tcp_ext_arg_set_callbacks(input_pcb input_id input_callbacks)
  ```

  **Реализация C:** [tcp.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2604)

  Источник: [tcp.c:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2595) · [tcp.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-489) · [Адаптер LMX: net.lm2:22748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22748)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4c9c6a82ccf13d45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L23186)

  **Форма вызова [`tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L23186):**

  ```lm2
  net\lwip\tcpip_callback(input_function input_ctx)
  ```

  Источник: [tcpip.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:23179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23179)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_97c687909e454ebe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L23192)

  **Форма вызова [`tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L23192):**

  ```lm2
  net\lwip\tcpip_callback_wait(input_function input_ctx)
  ```

  Источник: [tcpip.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:23179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23179)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7eeb8d0175e69dcc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L24659)

  **Форма вызова [`tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L24659):**

  ```lm2
  net\lwip\tcpip_callbackmsg_delete(input_msg)
  ```

  Источник: [tcpip.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:24654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24654)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b5450246626f5604).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L23209)

  **Форма вызова [`tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L23209):**

  ```lm2
  net\lwip\tcpip_callbackmsg_new(input_function input_ctx)
  ```

  Источник: [tcpip.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:23202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23202) · [tcpip.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:23202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23202)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4ebf2366a2ed6f51).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L24644)

  **Форма вызова [`tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L24644):**

  ```lm2
  net\lwip\tcpip_callbackmsg_trycallback(input_msg)
  ```

  <a id="worked-capi_b1664999002c8d07"></a>
  **Пример на LMX · `tcpip_callbackmsg_trycallback`**

  Вызовем `tcpip_callbackmsg_trycallback` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\lwip\err_t: observed := net\lwip\tcpip_callbackmsg_trycallback(msg)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  Источник: [tcpip.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:24638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24638)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b1664999002c8d07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L24650)

  **Форма вызова [`tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L24650):**

  ```lm2
  net\lwip\tcpip_callbackmsg_trycallback_fromisr(input_msg)
  ```

  Источник: [tcpip.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:24638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24638)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c4b46606192038a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L23220)

  **Форма вызова [`tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L23220):**

  ```lm2
  net\lwip\tcpip_init(input_tcpip_init_done input_arg)
  ```

  Источник: [tcpip.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23214)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f68dc1be4a66a60b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L22054)

  **Форма вызова [`tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L22054):**

  ```lm2
  net\lwip\tcpip_inpkt(input_p input_inp input_input_fn)
  ```

  Источник: [tcpip.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:22045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22045)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_19b3ed0674de7be7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L21989)

  **Форма вызова [`tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L21989):**

  ```lm2
  net\lwip\tcpip_input(input_p input_inp)
  ```

  Источник: [tcpip.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bda3b1df7294631d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L23494)

  **Форма вызова [`tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L23494):**

  ```lm2
  net\lwip\tcpip_thread_poll_one()
  ```

  Источник: [tcpip.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:23489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23489)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9859ac853f6c40cc).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L23248)

  **Форма вызова [`tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L23248):**

  ```lm2
  net\lwip\tcpip_timeout(input_msecs input_h input_arg)
  ```

  Источник: [tcpip.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:23239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23239)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6f0ece683c4ee7c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L23198)

  **Форма вызова [`tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L23198):**

  ```lm2
  net\lwip\tcpip_try_callback(input_function input_ctx)
  ```

  Источник: [tcpip.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:23179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23179)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d9f2bd5d0cbf65b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L23162)

  **Форма вызова [`tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L23162):**

  ```lm2
  net\lwip\tcpip_untimeout(input_h input_arg)
  ```

  Источник: [tcpip.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:23155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23155)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f6bca1d424d8f75a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
