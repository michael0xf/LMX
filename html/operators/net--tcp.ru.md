# Соединения TCP

Соединения TCP — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `net`.

TCP предоставляет упорядоченный поток байтов. Клиент устанавливает соединение, сервер принимает его через слушающий endpoint; затем обработчики передают данные и подтверждают их потребление. Закрытие соединения и аварийный abort имеют разные последствия для незавершённого обмена.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18605) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-tcp"></a>
## Соединения TCP

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `allocator` | Conn/pcb хранит состояние TCP-соединения; allocator создаёт слои ALTCP. |
| `ipaddr`, `port`, `backlog` | Bind задаёт локальный адрес/порт, connect — удалённый. Backlog ограничивает очередь ещё не принятых соединений. |
| `accept`, `connected`, `err` | Accept и connected — callbacks принятия и завершения подключения. В listen_with_backlog_and_err err получает код ошибки. |

- [`net.altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L23621)

  **Форма вызова [`altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L23621):**

  ```lm2
  net.lwip\altcp_abort(input_conn)
  ```

  **Реализация C:** [altcp.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-342)

  Источник: [altcp.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-110) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23617) · [altcp.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-113) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23617)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_167970078aaf6999).

  <a id="reading-method-capi_167970078aaf6999"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L19990)

  **Форма вызова [`altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L19990):**

  ```lm2
  net.lwip\altcp_accept(input_conn input_accept)
  ```

  **Реализация C:** [altcp.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-225)

  Источник: [altcp.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-97) · [LMX adapter: net.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19984)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4f020501eaabe05d).

  <a id="reading-method-capi_4f020501eaabe05d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L20130)

  **Форма вызова [`altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L20130):**

  ```lm2
  net.lwip\altcp_bind(input_conn input_ipaddr input_port)
  ```

  **Реализация C:** [altcp.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-303)

  Источник: [altcp.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-104) · [LMX adapter: net.lm2:20121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20121)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fdadd654df4e5d43).

  <a id="reading-method-capi_fdadd654df4e5d43"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_close`](../../docs/core_catalog/bindings/net.lm2#L23571)

  **Форма вызова [`altcp_close`](../../docs/core_catalog/bindings/net.lm2#L23571):**

  ```lm2
  net.lwip\altcp_close(input_conn)
  ```

  **Реализация C:** [altcp.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-354)

  Источник: [altcp.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-114) · [LMX adapter: net.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23566)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2dcb09b6ef6eac08).

  <a id="reading-method-capi_2dcb09b6ef6eac08"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L20146)

  **Форма вызова [`altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L20146):**

  ```lm2
  net.lwip\altcp_connect(input_conn input_ipaddr input_port input_connected)
  ```

  **Реализация C:** [altcp.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-316)

  Источник: [altcp.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-105) · [LMX adapter: net.lm2:20135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20135)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_51a31c8238bd0213).

  <a id="reading-method-capi_51a31c8238bd0213"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L20220)

  вернуть conn для совместимости исходного кода только с callback tcp API

  **Форма вызова [`altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L20220):**

  ```lm2
  net.lwip\altcp_listen_with_backlog_and_err(input_conn input_backlog input_err)
  ```

  **Реализация C:** [altcp.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-329)

  Источник: [altcp.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-107) · [LMX adapter: net.lm2:20210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20210) · [altcp.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-108) · [LMX adapter: net.lm2:20210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20210)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1680056830f5a33b).

  <a id="reading-method-capi_1680056830f5a33b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_new`](../../docs/core_catalog/bindings/net.lm2#L23338)

  **Форма вызова [`altcp_new`](../../docs/core_catalog/bindings/net.lm2#L23338):**

  ```lm2
  net.lwip\altcp_new(input_allocator)
  ```

  **Реализация C:** [altcp.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-174)

  Источник: [altcp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-92) · [LMX adapter: net.lm2:23333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23333)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b5bb4ba2351bcba2).

  <a id="reading-method-capi_b5bb4ba2351bcba2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L23343)

  **Форма вызова [`altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L23343):**

  ```lm2
  net.lwip\altcp_new_ip6(input_allocator)
  ```

  **Реализация C:** [altcp.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-164)

  Источник: [altcp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-93) · [LMX adapter: net.lm2:23333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23333)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ced041dcf99e7942).

  <a id="reading-method-capi_ced041dcf99e7942"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24107)

  **Форма вызова [`tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24107):**

  ```lm2
  net.lwip\tcp_abort(input_pcb)
  ```

  **Реализация C:** [tcp.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-638)

  Источник: [tcp.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-626) · [tcp.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-466) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_921dcc2562d70518).

  <a id="reading-method-capi_921dcc2562d70518"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L22303)

  **Форма вызова [`tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L22303):**

  ```lm2
  net.lwip\tcp_accept(input_pcb input_accept)
  ```

  **Реализация C:** [tcp.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2086)

  Источник: [tcp.c:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2075) · [tcp.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-419) · [LMX adapter: net.lm2:22296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22296)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d2be99586b60472).

  <a id="reading-method-capi_5d2be99586b60472"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24112)

  **Форма вызова [`tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24112):**

  ```lm2
  net.lwip\tcp_backlog_accepted(input_pcb)
  ```

  **Реализация C:** [tcp.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-317)

  Источник: [tcp.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-307) · [tcp.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-449) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_83a063b15dbf558e).

  <a id="reading-method-capi_83a063b15dbf558e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L22261)

  **Результат:** ERR_USE, если порт уже используется. ERR_VAL, если привязка не удалась, поскольку PCB не находится в допустимом состоянии. ERR_OK, если привязка.

  **Форма вызова [`tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L22261):**

  ```lm2
  net.lwip\tcp_bind(input_pcb input_ipaddr input_port)
  ```

  **Реализация C:** [tcp.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-662)

  Источник: [tcp.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-643) · [tcp.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-458) · [LMX adapter: net.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22250)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dddf693fb50c4884).

  <a id="reading-method-capi_dddf693fb50c4884"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24093)

  **Результат:** ERR_OK, если соединение было закрыто, другой err_t, если закрытие не удалось и плата не освобождена

  **Форма вызова [`tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24093):**

  ```lm2
  net.lwip\tcp_close(input_pcb)
  ```

  **Реализация C:** [tcp.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-484)

  Источник: [tcp.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-462) · [tcp.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-470) · [LMX adapter: net.lm2:24087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24087)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79c1d9205fc4c646).

  <a id="reading-method-capi_79c1d9205fc4c646"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L22280)

  **Результат:** ERR_VAL, если указаны недопустимые argument. ERR_OK, если запрос на соединение отправлен. Другие значения err_t, если запрос на соединение не может быть отправлен.

  **Форма вызова [`tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L22280):**

  ```lm2
  net.lwip\tcp_connect(input_pcb input_ipaddr input_port input_connected)
  ```

  **Реализация C:** [tcp.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1071)

  Источник: [tcp.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1041) · [tcp.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-461) · [LMX adapter: net.lm2:22266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22266)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79d6cadf5474cbf2).

  <a id="reading-method-capi_79d6cadf5474cbf2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22373)

  **Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

  **Форма вызова [`tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22373):**

  ```lm2
  net.lwip\tcp_listen_with_backlog(input_pcb input_backlog)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: исходный tcp_pcb освобожден. Поэтому эту function следует вызывать следующим образом:
  tpcb = tcp_listen_with_backlog(tpcb, отставание);

  </details>

  **Реализация C:** [tcp.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-826)

  Источник: [tcp.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-792) · [tcp.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-465) · [LMX adapter: net.lm2:22365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22365)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3c5bd93c93594f9).

  <a id="reading-method-capi_b3c5bd93c93594f9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22425)

  **Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

  **Форма вызова [`tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22425):**

  ```lm2
  net.lwip\tcp_listen_with_backlog_and_err(input_pcb input_backlog input_err)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: исходный tcp_pcb освобожден. Поэтому эту function следует вызывать следующим образом:
  tpcb = tcp_listen_with_backlog_and_err(tpcb, отставание, &err);

  </details>

  **Реализация C:** [tcp.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-849)

  Источник: [tcp.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-832) · [tcp.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-464) · [LMX adapter: net.lm2:22415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22415)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e7c9200156bce560).

  <a id="reading-method-capi_e7c9200156bce560"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_new`](../../docs/core_catalog/bindings/net.lm2#L23059)

  Интерфейс прикладной программы:

  **Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

  **Форма вызова [`tcp_new`](../../docs/core_catalog/bindings/net.lm2#L23059):**

  ```lm2
  net.lwip\tcp_new()
  ```

  <a id="worked-capi_ed342546807edecb"></a>
  **Пример на LMX · `tcp_new`**

  Сохраним адрес, возвращённый `tcp_new`, и проверим его перед обращением к данным.

  ```lm2
  address :@net.lwip\struct_tcp_pcb net.lwip\tcp_new()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [tcp.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1953)

  Источник: [tcp.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1937) · [tcp.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-410) · [LMX adapter: net.lm2:23052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23052)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed342546807edecb).

  <a id="reading-method-capi_ed342546807edecb"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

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

- [`net.altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L20116)

  **Форма вызова [`altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L20116):**

  ```lm2
  net.lwip\altcp_arg(input_conn input_arg)
  ```

  **Реализация C:** [altcp.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-213)

  Источник: [altcp.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-96) · [LMX adapter: net.lm2:20110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20110)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0f97c9adcfdb664f).

  <a id="reading-method-capi_0f97c9adcfdb664f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L23562)

  **Форма вызова [`altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L23562):**

  ```lm2
  net.lwip\altcp_dbg_get_tcp_state(input_conn)
  ```

  **Реализация C:** [altcp.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-524)

  Источник: [altcp.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-139) · [LMX adapter: net.lm2:23557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23557)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_04a861666ad9b0a6).

  <a id="reading-method-capi_04a861666ad9b0a6"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20001)

  **Форма вызова [`altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20001):**

  ```lm2
  net.lwip\altcp_err(input_conn input_err)
  ```

  **Реализация C:** [altcp.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-277)

  Источник: [altcp.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-101) · [LMX adapter: net.lm2:19995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19995)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f16ba25514e1c52c).

  <a id="reading-method-capi_f16ba25514e1c52c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20065)

  **Форма вызова [`altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20065):**

  ```lm2
  net.lwip\altcp_get_ip(input_conn input_local)
  ```

  **Реализация C:** [altcp.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-487)

  Источник: [altcp.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-130) · [LMX adapter: net.lm2:20058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20058)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7c2db486cf08a3d6).

  <a id="reading-method-capi_7c2db486cf08a3d6"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20076)

  **Форма вызова [`altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20076):**

  ```lm2
  net.lwip\altcp_get_port(input_conn input_local)
  ```

  **Реализация C:** [altcp.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-496)

  Источник: [altcp.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-131) · [LMX adapter: net.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20069)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8942f3793bee5799).

  <a id="reading-method-capi_8942f3793bee5799"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L23626)

  **Форма вызова [`altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L23626):**

  ```lm2
  net.lwip\altcp_keepalive_disable(input_conn)
  ```

  **Реализация C:** [altcp.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-506)

  Источник: [altcp.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-134) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23617)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1ba2dc85393650ee).

  <a id="reading-method-capi_1ba2dc85393650ee"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L20194)

  **Форма вызова [`altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L20194):**

  ```lm2
  net.lwip\altcp_keepalive_enable(input_conn input_idle input_intvl input_count)
  ```

  **Реализация C:** [altcp.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-514)

  Источник: [altcp.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-135) · [LMX adapter: net.lm2:20186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20186)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79dea38efad403ff).

  <a id="reading-method-capi_79dea38efad403ff"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L23603)

  **Форма вызова [`altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L23603):**

  ```lm2
  net.lwip\altcp_mss(input_conn)
  ```

  **Реализация C:** [altcp.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-406)

  Источник: [altcp.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-120) · [LMX adapter: net.lm2:23598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23598)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5a1247b9785f4a26).

  <a id="reading-method-capi_5a1247b9785f4a26"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L23631)

  **Форма вызова [`altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L23631):**

  ```lm2
  net.lwip\altcp_nagle_disable(input_conn)
  ```

  **Реализация C:** [altcp.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-441)

  Источник: [altcp.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-123) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23617)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d8102c8048c13c5).

  <a id="reading-method-capi_5d8102c8048c13c5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L23585)

  **Форма вызова [`altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L23585):**

  ```lm2
  net.lwip\altcp_nagle_disabled(input_conn)
  ```

  **Реализация C:** [altcp.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-457)

  Источник: [altcp.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-125) · [LMX adapter: net.lm2:23580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23580)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_46f0d3c5cfa264c9).

  <a id="reading-method-capi_46f0d3c5cfa264c9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L23636)

  **Форма вызова [`altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L23636):**

  ```lm2
  net.lwip\altcp_nagle_enable(input_conn)
  ```

  **Реализация C:** [altcp.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-449)

  Источник: [altcp.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-124) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23617)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c2bc8e6992499cee).

  <a id="reading-method-capi_c2bc8e6992499cee"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20014)

  **Форма вызова [`altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20014):**

  ```lm2
  net.lwip\altcp_poll(input_conn input_poll input_interval)
  ```

  **Реализация C:** [altcp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-261)

  Источник: [altcp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-100) · [LMX adapter: net.lm2:20006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20006)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_63952b9367d7a40f).

  <a id="reading-method-capi_63952b9367d7a40f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20036)

  **Форма вызова [`altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20036):**

  ```lm2
  net.lwip\altcp_sent(input_conn input_sent)
  ```

  **Реализация C:** [altcp.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-249)

  Источник: [altcp.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-99) · [LMX adapter: net.lm2:20030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20030)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dadb840479cc1027).

  <a id="reading-method-capi_dadb840479cc1027"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L20205)

  **Форма вызова [`altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L20205):**

  ```lm2
  net.lwip\altcp_setprio(input_conn input_prio)
  ```

  **Реализация C:** [altcp.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-470)

  Источник: [altcp.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-127) · [LMX adapter: net.lm2:20199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20199)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9bfef7abf43a54bc).

  <a id="reading-method-capi_9bfef7abf43a54bc"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20089)

  **Форма вызова [`altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20089):**

  ```lm2
  net.lwip\altcp_shutdown(input_conn input_shut_rx input_shut_tx)
  ```

  **Реализация C:** [altcp.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-367)

  Источник: [altcp.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-115) · [LMX adapter: net.lm2:20081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20081)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cfb052e9019c2c0a).

  <a id="reading-method-capi_cfb052e9019c2c0a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L23608)

  **Форма вызова [`altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L23608):**

  ```lm2
  net.lwip\altcp_sndbuf(input_conn)
  ```

  **Реализация C:** [altcp.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-419)

  Источник: [altcp.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-121) · [LMX adapter: net.lm2:23598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23598)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1f656585165371d2).

  <a id="reading-method-capi_1f656585165371d2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L23613)

  **Форма вызова [`altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L23613):**

  ```lm2
  net.lwip\altcp_sndqueuelen(input_conn)
  ```

  <a id="worked-capi_bad06242905a6e43"></a>
  **Пример на LMX · `altcp_sndqueuelen`**

  Соберём входные данные для `altcp_sndqueuelen` в одном описании метода.

  ```lm2
  ReadAltcpSndqueuelen:
      conn :@net.lwip\struct_altcp_pcb
      return: net.lwip\u16_t
      run:
          return: net.lwip\altcp_sndqueuelen(conn)
  ```

  При вызове `run` получим значение типа `u16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [altcp.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-432)

  Источник: [altcp.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-122) · [LMX adapter: net.lm2:23598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23598)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bad06242905a6e43).

  <a id="reading-method-capi_bad06242905a6e43"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19645)

  function allocator altcp_tcp соответствует `altcp_allocator_t` / `altcp_new`.

  **Форма вызова [`altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19645):**

  ```lm2
  net.lwip\altcp_tcp_alloc(input_arg input_ip_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pointer arg не используется для TCP.

  </details>

  **Реализация C:** [altcp_tcp.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-218)

  Источник: [altcp_tcp.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-213) · [altcp_tcp.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=ru#line-61) · [LMX adapter: net.lm2:19637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19637)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a0d65f43bbf912e9).

  <a id="reading-method-capi_a0d65f43bbf912e9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24126)

  **Форма вызова [`altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24126):**

  ```lm2
  net.lwip\altcp_tcp_wrap(input_tpcb)
  ```

  **Реализация C:** [altcp_tcp.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-225)

  Источник: [altcp_tcp.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=ru#line-64) · [LMX adapter: net.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24121)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e51a3601d56b689a).

  <a id="reading-method-capi_e51a3601d56b689a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L19613)

  **Форма вызова [`lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L19613):**

  ```lm2
  net.lwip\lwip_tcp_event(input_arg input_pcb input_arg3 input_p input_size input_err)
  ```

  Источник: [tcp.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-402) · [LMX adapter: net.lm2:19598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19598)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9706fc665dbc48fd).

  <a id="reading-method-capi_9706fc665dbc48fd"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22245)

  **Форма вызова [`tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22245):**

  ```lm2
  net.lwip\tcp_arg(input_pcb input_arg)
  ```

  **Реализация C:** [tcp.c:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1997)

  Источник: [tcp.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1986) · [tcp.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-414) · [LMX adapter: net.lm2:22239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22239)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2fe60f7cb5be5ca6).

  <a id="reading-method-capi_2fe60f7cb5be5ca6"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24117)

  **Форма вызова [`tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24117):**

  ```lm2
  net.lwip\tcp_backlog_delayed(input_pcb)
  ```

  **Реализация C:** [tcp.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-294)

  Источник: [tcp.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-283) · [tcp.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-448) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f73c96ea6e68a8de).

  <a id="reading-method-capi_f73c96ea6e68a8de"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L18757)

  flag для parameter "apiflags" в tcp_write

  **Форма вызова [`tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L18757):**

  ```lm2
  net.lwip\tcp_debug_state_str(input_s)
  ```

  **Реализация C:** [tcp.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2364)

  Источник: [tcpbase.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=ru#line-72) · [LMX adapter: net.lm2:18751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18751) · [tcpbase.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=ru#line-80) · [LMX adapter: net.lm2:18751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18751)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ee8c62a023e6f0af).

  <a id="reading-method-capi_ee8c62a023e6f0af"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_err`](../../docs/core_catalog/bindings/net.lm2#L22314)

  **Форма вызова [`tcp_err`](../../docs/core_catalog/bindings/net.lm2#L22314):**

  ```lm2
  net.lwip\tcp_err(input_pcb input_err)
  ```

  **Реализация C:** [tcp.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2066)

  Источник: [tcp.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2049) · [tcp.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-418) · [LMX adapter: net.lm2:22308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22308)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_53e0eeedae030c18).

  <a id="reading-method-capi_53e0eeedae030c18"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L23111)

  для совместимости со старой реализацией

  **Форма вызова [`tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L23111):**

  ```lm2
  net.lwip\tcp_ext_arg_alloc_id()
  ```

  **Реализация C:** [tcp.c:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2581)

  Источник: [tcp.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-484) · [LMX adapter: net.lm2:23100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23100) · [tcp.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-488) · [LMX adapter: net.lm2:23100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23100)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e0a3063fa1672ab5).

  <a id="reading-method-capi_e0a3063fa1672ab5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L19907)

  **Результат:** pointer данных по данному index

  **Форма вызова [`tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L19907):**

  ```lm2
  net.lwip\tcp_ext_arg_get(input_pcb input_id)
  ```

  **Реализация C:** [tcp.c:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2641)

  Источник: [tcp.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2633) · [tcp.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-491) · [LMX adapter: net.lm2:19899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19899)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f04e05a435d854d5).

  <a id="reading-method-capi_f04e05a435d854d5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22410)

  **Форма вызова [`tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22410):**

  ```lm2
  net.lwip\tcp_ext_arg_set(input_pcb input_id input_arg)
  ```

  **Реализация C:** [tcp.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2623)

  Источник: [tcp.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2615) · [tcp.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-490) · [LMX adapter: net.lm2:22402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22402)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2cfddc7b0fb2aec2).

  <a id="reading-method-capi_2cfddc7b0fb2aec2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L22327)

  **Форма вызова [`tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L22327):**

  ```lm2
  net.lwip\tcp_poll(input_pcb input_poll input_interval)
  ```

  **Реализация C:** [tcp.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2115)

  Источник: [tcp.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-421) · [LMX adapter: net.lm2:22319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22319)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e175607d83e8ae11).

  <a id="reading-method-capi_e175607d83e8ae11"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L22349)

  **Форма вызова [`tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L22349):**

  ```lm2
  net.lwip\tcp_sent(input_pcb input_sent)
  ```

  **Реализация C:** [tcp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2040)

  Источник: [tcp.c:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2029) · [tcp.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-417) · [LMX adapter: net.lm2:22343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22343)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a7bb5ac05d45f76e).

  <a id="reading-method-capi_a7bb5ac05d45f76e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22383)

  **Форма вызова [`tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22383):**

  ```lm2
  net.lwip\tcp_setprio(input_pcb input_prio)
  ```

  **Реализация C:** [tcp.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1648)

  Источник: [tcp.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1640) · [tcp.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-476) · [LMX adapter: net.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22377)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_459e094c3f7a434c).

  <a id="reading-method-capi_459e094c3f7a434c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22218)

  **Результат:** ERR_OK, если завершение работы прошло успешно (или PCB уже выключен), еще один err_t при ошибке.

  **Форма вызова [`tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22218):**

  ```lm2
  net.lwip\tcp_shutdown(input_pcb input_shut_rx input_shut_tx)
  ```

  **Реализация C:** [tcp.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-515)

  Источник: [tcp.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-501) · [tcp.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-471) · [LMX adapter: net.lm2:22209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22209)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3642fe0ea01851e8).

  <a id="reading-method-capi_3642fe0ea01851e8"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `recv` | Conn/pcb выбирает соединение; recv устанавливает callback входящих данных. |
| `dataptr`, `len`, `apiflags` | Write ставит len байтов из dataptr в очередь отправки; apiflags задаёт копирование данных и признак продолжения. Recved/tcp_recvd получает число байтов, уже обработанных приложением, и освобождает место в окне приёма. |

- [`net.altcp_output`](../../docs/core_catalog/bindings/net.lm2#L23576)

  **Форма вызова [`altcp_output`](../../docs/core_catalog/bindings/net.lm2#L23576):**

  ```lm2
  net.lwip\altcp_output(input_conn)
  ```

  **Реализация C:** [altcp.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-393)

  Источник: [altcp.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-118) · [LMX adapter: net.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23566)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b346c0c084de2565).

  <a id="reading-method-capi_b346c0c084de2565"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20025)

  **Форма вызова [`altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20025):**

  ```lm2
  net.lwip\altcp_recv(input_conn input_recv)
  ```

  **Реализация C:** [altcp.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-237)

  Источник: [altcp.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-98) · [LMX adapter: net.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20019)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e316a7508634b75e).

  <a id="reading-method-capi_e316a7508634b75e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L20181)

  **Форма вызова [`altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L20181):**

  ```lm2
  net.lwip\altcp_recved(input_conn input_len)
  ```

  **Реализация C:** [altcp.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-291)

  Источник: [altcp.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-103) · [LMX adapter: net.lm2:20175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20175)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3f201bac1556e16).

  <a id="reading-method-capi_b3f201bac1556e16"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.altcp_write`](../../docs/core_catalog/bindings/net.lm2#L20053)

  **Форма вызова [`altcp_write`](../../docs/core_catalog/bindings/net.lm2#L20053):**

  ```lm2
  net.lwip\altcp_write(input_conn input_dataptr input_len input_apiflags)
  ```

  **Реализация C:** [altcp.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-380)

  Источник: [altcp.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-117) · [LMX adapter: net.lm2:20041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20041)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f11f601de3e57b6c).

  <a id="reading-method-capi_f11f601de3e57b6c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L20544)

  **Форма вызова [`netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L20544):**

  ```lm2
  net.lwip\netconn_tcp_recvd(input_conn input_len)
  ```

  Источник: [api.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-339) · [LMX adapter: net.lm2:20537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20537)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_41efdedaa1c19776).

  <a id="reading-method-capi_41efdedaa1c19776"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24099)

  **Результат:** ERR_OK, если данные были отправлены или нечего отправить другой err_t при ошибке

  **Форма вызова [`tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24099):**

  ```lm2
  net.lwip\tcp_output(input_pcb)
  ```

  <a id="worked-capi_d34d9d4475a2cdf1"></a>
  **Пример на LMX · `tcp_output`**

  Вызовем `tcp_output` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :net.lwip\err_t net.lwip\tcp_output(pcb)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [tcp_out.c:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-1241)

  Источник: [tcp_out.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-1232) · [tcp.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-478) · [LMX adapter: net.lm2:24087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24087)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d34d9d4475a2cdf1).

  <a id="reading-method-capi_d34d9d4475a2cdf1"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L22338)

  **Форма вызова [`tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L22338):**

  ```lm2
  net.lwip\tcp_recv(input_pcb input_recv)
  ```

  **Реализация C:** [tcp.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2020)

  Источник: [tcp.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2008) · [tcp.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-416) · [LMX adapter: net.lm2:22332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22332)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_121d8810588f7bc0).

  <a id="reading-method-capi_121d8810588f7bc0"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L22360)

  **Форма вызова [`tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L22360):**

  ```lm2
  net.lwip\tcp_recved(input_pcb input_len)
  ```

  **Реализация C:** [tcp.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-972)

  Источник: [tcp.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-962) · [tcp.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-457) · [LMX adapter: net.lm2:22354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22354)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f6e28d3724b87d40).

  <a id="reading-method-capi_f6e28d3724b87d40"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcp_write`](../../docs/core_catalog/bindings/net.lm2#L22204)

  **Результат:** ERR_OK, если поставлен в очередь, другой err_t при ошибке

  **Форма вызова [`tcp_write`](../../docs/core_catalog/bindings/net.lm2#L22204):**

  ```lm2
  net.lwip\tcp_write(input_pcb input_dataptr input_len input_apiflags)
  ```

  **Реализация C:** [tcp_out.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-393)

  Источник: [tcp_out.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-353) · [tcp.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-473) · [LMX adapter: net.lm2:22190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22190)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_200d2735f0353561).

  <a id="reading-method-capi_200d2735f0353561"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `function`, `ctx`, `msg`, `tcpip_init_done`, `arg` | Function вызывается с ctx в TCP/IP-контексте; msg хранит подготовленный callback. Tcpip_init_done получает arg после инициализации стека. |
| `pcb`, `id`, `callbacks` | Pcb и id выбирают слот дополнительных данных; callbacks обслуживают его жизненный цикл. |
| `p`, `inp`, `input_fn` | P — входящий пакет, inp — интерфейс приёма; input_fn выбирает обработчик пакета. |
| `msecs`, `h`, `arg` | Timeout назначает h(arg) через msecs миллисекунд; untimeout отменяет таймер по той же паре h/arg. |

- [`net.tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22397)

  **Форма вызова [`tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22397):**

  ```lm2
  net.lwip\tcp_ext_arg_set_callbacks(input_pcb input_id input_callbacks)
  ```

  **Реализация C:** [tcp.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2604)

  Источник: [tcp.c:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2595) · [tcp.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-489) · [LMX adapter: net.lm2:22388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22388)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4c9c6a82ccf13d45).

  <a id="reading-method-capi_4c9c6a82ccf13d45"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L22826)

  **Форма вызова [`tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L22826):**

  ```lm2
  net.lwip\tcpip_callback(input_function input_ctx)
  ```

  Источник: [tcpip.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-83) · [LMX adapter: net.lm2:22819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22819)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_97c687909e454ebe).

  <a id="reading-method-capi_97c687909e454ebe"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L22832)

  **Форма вызова [`tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L22832):**

  ```lm2
  net.lwip\tcpip_callback_wait(input_function input_ctx)
  ```

  Источник: [tcpip.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-84) · [LMX adapter: net.lm2:22819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22819)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7eeb8d0175e69dcc).

  <a id="reading-method-capi_7eeb8d0175e69dcc"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L24152)

  **Форма вызова [`tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L24152):**

  ```lm2
  net.lwip\tcpip_callbackmsg_delete(input_msg)
  ```

  Источник: [tcpip.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-91) · [LMX adapter: net.lm2:24147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24147)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b5450246626f5604).

  <a id="reading-method-capi_b5450246626f5604"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L22849)

  **Форма вызова [`tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L22849):**

  ```lm2
  net.lwip\tcpip_callbackmsg_new(input_function input_ctx)
  ```

  Источник: [tcpip.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-85) · [LMX adapter: net.lm2:22842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22842) · [tcpip.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-90) · [LMX adapter: net.lm2:22842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22842)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4ebf2366a2ed6f51).

  <a id="reading-method-capi_4ebf2366a2ed6f51"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L24137)

  **Форма вызова [`tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L24137):**

  ```lm2
  net.lwip\tcpip_callbackmsg_trycallback(input_msg)
  ```

  <a id="worked-capi_b1664999002c8d07"></a>
  **Пример на LMX · `tcpip_callbackmsg_trycallback`**

  Вызовем `tcpip_callbackmsg_trycallback` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :net.lwip\err_t net.lwip\tcpip_callbackmsg_trycallback(msg)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  Источник: [tcpip.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-92) · [LMX adapter: net.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24131)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b1664999002c8d07).

  <a id="reading-method-capi_b1664999002c8d07"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L24143)

  **Форма вызова [`tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L24143):**

  ```lm2
  net.lwip\tcpip_callbackmsg_trycallback_fromisr(input_msg)
  ```

  Источник: [tcpip.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-93) · [LMX adapter: net.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24131)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c4b46606192038a3).

  <a id="reading-method-capi_c4b46606192038a3"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L22860)

  **Форма вызова [`tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L22860):**

  ```lm2
  net.lwip\tcpip_init(input_tcpip_init_done input_arg)
  ```

  Источник: [tcpip.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-77) · [LMX adapter: net.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22854)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f68dc1be4a66a60b).

  <a id="reading-method-capi_f68dc1be4a66a60b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L21705)

  **Форма вызова [`tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L21705):**

  ```lm2
  net.lwip\tcpip_inpkt(input_p input_inp input_input_fn)
  ```

  Источник: [tcpip.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-79) · [LMX adapter: net.lm2:21696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21696)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_19b3ed0674de7be7).

  <a id="reading-method-capi_19b3ed0674de7be7"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L21640)

  **Форма вызова [`tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L21640):**

  ```lm2
  net.lwip\tcpip_input(input_p input_inp)
  ```

  Источник: [tcpip.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-80) · [LMX adapter: net.lm2:21599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bda3b1df7294631d).

  <a id="reading-method-capi_bda3b1df7294631d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L23024)

  **Форма вызова [`tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L23024):**

  ```lm2
  net.lwip\tcpip_thread_poll_one()
  ```

  Источник: [tcpip.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-105) · [LMX adapter: net.lm2:23019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23019)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9859ac853f6c40cc).

  <a id="reading-method-capi_9859ac853f6c40cc"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L22888)

  **Форма вызова [`tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L22888):**

  ```lm2
  net.lwip\tcpip_timeout(input_msecs input_h input_arg)
  ```

  Источник: [tcpip.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-100) · [LMX adapter: net.lm2:22879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22879)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6f0ece683c4ee7c7).

  <a id="reading-method-capi_6f0ece683c4ee7c7"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L22838)

  **Форма вызова [`tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L22838):**

  ```lm2
  net.lwip\tcpip_try_callback(input_function input_ctx)
  ```

  Источник: [tcpip.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-82) · [LMX adapter: net.lm2:22819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22819)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d9f2bd5d0cbf65b7).

  <a id="reading-method-capi_d9f2bd5d0cbf65b7"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L22802)

  **Форма вызова [`tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L22802):**

  ```lm2
  net.lwip\tcpip_untimeout(input_h input_arg)
  ```

  Источник: [tcpip.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-101) · [LMX adapter: net.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22795)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f6bca1d424d8f75a).

  <a id="reading-method-capi_f6bca1d424d8f75a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
