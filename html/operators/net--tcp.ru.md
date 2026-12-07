# Соединения TCP

Соединения TCP — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

TCP предоставляет упорядоченный поток байтов. Клиент устанавливает соединение, сервер принимает его через слушающий endpoint; затем обработчики передают данные и подтверждают их потребление. Закрытие соединения и аварийный abort имеют разные последствия для незавершённого обмена.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L15240) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-tcp"></a>
## Соединения TCP

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `allocator` | Conn/pcb хранит состояние TCP-соединения; allocator создаёт слои ALTCP. |
| `ipaddr`, `port`, `backlog` | Bind задаёт локальный адрес/порт, connect — удалённый. Backlog ограничивает очередь ещё не принятых соединений. |
| `accept`, `connected`, `err` | Accept и connected — callbacks принятия и завершения подключения. В listen_with_backlog_and_err err получает код ошибки. |

- [`net\altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L15605)

  **Форма вызова [`altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L15605):**

  ```lm2
  net\lwip\altcp_abort(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L110) · [altcp.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_167970078aaf6999).

- [`net\altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L17038)

  **Форма вызова [`altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L17038):**

  ```lm2
  net\lwip\altcp_accept(input_conn input_accept)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4f020501eaabe05d).

- [`net\altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L17137)

  **Форма вызова [`altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L17137):**

  ```lm2
  net\lwip\altcp_bind(input_conn input_ipaddr input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fdadd654df4e5d43).

- [`net\altcp_close`](../../docs/core_catalog/bindings/net.lm2#L15546)

  **Форма вызова [`altcp_close`](../../docs/core_catalog/bindings/net.lm2#L15546):**

  ```lm2
  net\lwip\altcp_close(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2dcb09b6ef6eac08).

- [`net\altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L17123)

  **Форма вызова [`altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L17123):**

  ```lm2
  net\lwip\altcp_connect(input_conn input_ipaddr input_port input_connected)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_51a31c8238bd0213).

- [`net\altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L17205)

  вернуть conn для совместимости исходного кода только с callback tcp API

  **Форма вызова [`altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L17205):**

  ```lm2
  net\lwip\altcp_listen_with_backlog_and_err(input_conn input_backlog input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L107) · [altcp.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1680056830f5a33b).

- [`net\altcp_new`](../../docs/core_catalog/bindings/net.lm2#L20935)

  **Форма вызова [`altcp_new`](../../docs/core_catalog/bindings/net.lm2#L20935):**

  ```lm2
  net\lwip\altcp_new(input_allocator)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b5bb4ba2351bcba2).

- [`net\altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L20940)

  **Форма вызова [`altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L20940):**

  ```lm2
  net\lwip\altcp_new_ip6(input_allocator)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ced041dcf99e7942).

- [`net\tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L16090)

  **Форма вызова [`tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L16090):**

  ```lm2
  net\lwip\tcp_abort(input_pcb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:626](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L626) · [tcp.h:466](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_921dcc2562d70518).

- [`net\tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L19342)

  **Форма вызова [`tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L19342):**

  ```lm2
  net\lwip\tcp_accept(input_pcb input_accept)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:2075](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2075) · [tcp.h:419](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d2be99586b60472).

- [`net\tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L16095)

  **Форма вызова [`tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L16095):**

  ```lm2
  net\lwip\tcp_backlog_accepted(input_pcb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:307](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L307) · [tcp.h:449](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_83a063b15dbf558e).

- [`net\tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L19292)

  **Результат:** ERR_USE, если порт уже используется. ERR_VAL, если привязка не удалась, поскольку PCB не находится в допустимом состоянии. ERR_OK, если привязка.

  **Форма вызова [`tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L19292):**

  ```lm2
  net\lwip\tcp_bind(input_pcb input_ipaddr input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:643](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L643) · [tcp.h:458](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dddf693fb50c4884).

- [`net\tcp_close`](../../docs/core_catalog/bindings/net.lm2#L16076)

  **Результат:** ERR_OK, если соединение было закрыто, другой err_t, если закрытие не удалось и плата не освобождена

  **Форма вызова [`tcp_close`](../../docs/core_catalog/bindings/net.lm2#L16076):**

  ```lm2
  net\lwip\tcp_close(input_pcb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:462](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L462) · [tcp.h:470](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79c1d9205fc4c646).

- [`net\tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L19330)

  **Результат:** ERR_VAL, если указаны недопустимые argument. ERR_OK, если запрос на соединение отправлен. Другие значения err_t, если запрос на соединение не может быть отправлен.

  **Форма вызова [`tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L19330):**

  ```lm2
  net\lwip\tcp_connect(input_pcb input_ipaddr input_port input_connected)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:1041](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1041) · [tcp.h:461](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79d6cadf5474cbf2).

- [`net\tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L19412)

  **Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

  **Форма вызова [`tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L19412):**

  ```lm2
  net\lwip\tcp_listen_with_backlog(input_pcb input_backlog)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:792](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L792) · [tcp.h:465](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3c5bd93c93594f9).

- [`net\tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L19464)

  **Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

  **Форма вызова [`tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L19464):**

  ```lm2
  net\lwip\tcp_listen_with_backlog_and_err(input_pcb input_backlog input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:832](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L832) · [tcp.h:464](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e7c9200156bce560).

- [`net\tcp_new`](../../docs/core_catalog/bindings/net.lm2#L20648)

  Интерфейс прикладной программы:

  **Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

  **Форма вызова [`tcp_new`](../../docs/core_catalog/bindings/net.lm2#L20648):**

  ```lm2
  net\lwip\tcp_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tcp.c:1937](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1937) · [tcp.h:410](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed342546807edecb).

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

- [`net\altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L17269)

  **Форма вызова [`altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L17269):**

  ```lm2
  net\lwip\altcp_arg(input_conn input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0f97c9adcfdb664f).

- [`net\altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L15560)

  **Форма вызова [`altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L15560):**

  ```lm2
  net\lwip\altcp_dbg_get_tcp_state(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:139](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_04a861666ad9b0a6).

- [`net\altcp_err`](../../docs/core_catalog/bindings/net.lm2#L17049)

  **Форма вызова [`altcp_err`](../../docs/core_catalog/bindings/net.lm2#L17049):**

  ```lm2
  net\lwip\altcp_err(input_conn input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f16ba25514e1c52c).

- [`net\altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L17228)

  **Форма вызова [`altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L17228):**

  ```lm2
  net\lwip\altcp_get_ip(input_conn input_local)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7c2db486cf08a3d6).

- [`net\altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L17217)

  **Форма вызова [`altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L17217):**

  ```lm2
  net\lwip\altcp_get_port(input_conn input_local)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:131](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8942f3793bee5799).

- [`net\altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L15610)

  **Форма вызова [`altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L15610):**

  ```lm2
  net\lwip\altcp_keepalive_disable(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1ba2dc85393650ee).

- [`net\altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L17179)

  **Форма вызова [`altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L17179):**

  ```lm2
  net\lwip\altcp_keepalive_enable(input_conn input_idle input_intvl input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_79dea38efad403ff).

- [`net\altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L15569)

  **Форма вызова [`altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L15569):**

  ```lm2
  net\lwip\altcp_mss(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5a1247b9785f4a26).

- [`net\altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L15615)

  **Форма вызова [`altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L15615):**

  ```lm2
  net\lwip\altcp_nagle_disable(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5d8102c8048c13c5).

- [`net\altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L15588)

  **Форма вызова [`altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L15588):**

  ```lm2
  net\lwip\altcp_nagle_disabled(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_46f0d3c5cfa264c9).

- [`net\altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L15620)

  **Форма вызова [`altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L15620):**

  ```lm2
  net\lwip\altcp_nagle_enable(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c2bc8e6992499cee).

- [`net\altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L17062)

  **Форма вызова [`altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L17062):**

  ```lm2
  net\lwip\altcp_poll(input_conn input_poll input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_63952b9367d7a40f).

- [`net\altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L17084)

  **Форма вызова [`altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L17084):**

  ```lm2
  net\lwip\altcp_sent(input_conn input_sent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dadb840479cc1027).

- [`net\altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L17190)

  **Форма вызова [`altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L17190):**

  ```lm2
  net\lwip\altcp_setprio(input_conn input_prio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9bfef7abf43a54bc).

- [`net\altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L17242)

  **Форма вызова [`altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L17242):**

  ```lm2
  net\lwip\altcp_shutdown(input_conn input_shut_rx input_shut_tx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:115](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cfb052e9019c2c0a).

- [`net\altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L15574)

  **Форма вызова [`altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L15574):**

  ```lm2
  net\lwip\altcp_sndbuf(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1f656585165371d2).

- [`net\altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L15579)

  **Форма вызова [`altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L15579):**

  ```lm2
  net\lwip\altcp_sndqueuelen(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bad06242905a6e43).

- [`net\altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L20441)

  function allocator altcp_tcp соответствует `altcp_allocator_t` / `altcp_new`.

  **Форма вызова [`altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L20441):**

  ```lm2
  net\lwip\altcp_tcp_alloc(input_arg input_ip_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp_tcp.c:213](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_tcp.c#L213) · [altcp_tcp.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a0d65f43bbf912e9).

- [`net\altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L16109)

  **Форма вызова [`altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L16109):**

  ```lm2
  net\lwip\altcp_tcp_wrap(input_tpcb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp_tcp.h:64](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e51a3601d56b689a).

- [`net\lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L20397)

  **Форма вызова [`lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L20397):**

  ```lm2
  net\lwip\lwip_tcp_event(input_arg input_pcb input_arg3 input_p input_size input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.h:402](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9706fc665dbc48fd).

- [`net\tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L19506)

  **Форма вызова [`tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L19506):**

  ```lm2
  net\lwip\tcp_arg(input_pcb input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:1986](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1986) · [tcp.h:414](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2fe60f7cb5be5ca6).

- [`net\tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L16100)

  **Форма вызова [`tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L16100):**

  ```lm2
  net\lwip\tcp_backlog_delayed(input_pcb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:283](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L283) · [tcp.h:448](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f73c96ea6e68a8de).

- [`net\tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L15268)

  flag для parameter "apiflags" в tcp_write

  **Форма вызова [`tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L15268):**

  ```lm2
  net\lwip\tcp_debug_state_str(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpbase.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpbase.h#L72) · [tcpbase.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpbase.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ee8c62a023e6f0af).

- [`net\tcp_err`](../../docs/core_catalog/bindings/net.lm2#L19353)

  **Форма вызова [`tcp_err`](../../docs/core_catalog/bindings/net.lm2#L19353):**

  ```lm2
  net\lwip\tcp_err(input_pcb input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:2049](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2049) · [tcp.h:418](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_53e0eeedae030c18).

- [`net\tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L20700)

  для совместимости со старой реализацией

  **Форма вызова [`tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L20700):**

  ```lm2
  net\lwip\tcp_ext_arg_alloc_id()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tcp.h:484](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L484) · [tcp.h:488](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e0a3063fa1672ab5).

- [`net\tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L16939)

  **Результат:** pointer данных по данному index

  **Форма вызова [`tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L16939):**

  ```lm2
  net\lwip\tcp_ext_arg_get(input_pcb input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:2633](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2633) · [tcp.h:491](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f04e05a435d854d5).

- [`net\tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L19449)

  **Форма вызова [`tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L19449):**

  ```lm2
  net\lwip\tcp_ext_arg_set(input_pcb input_id input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:2615](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2615) · [tcp.h:490](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2cfddc7b0fb2aec2).

- [`net\tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L19366)

  **Форма вызова [`tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L19366):**

  ```lm2
  net\lwip\tcp_poll(input_pcb input_poll input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.h:421](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e175607d83e8ae11).

- [`net\tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L19388)

  **Форма вызова [`tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L19388):**

  ```lm2
  net\lwip\tcp_sent(input_pcb input_sent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:2029](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2029) · [tcp.h:417](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a7bb5ac05d45f76e).

- [`net\tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L19422)

  **Форма вызова [`tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L19422):**

  ```lm2
  net\lwip\tcp_setprio(input_pcb input_prio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:1640](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1640) · [tcp.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_459e094c3f7a434c).

- [`net\tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L19479)

  **Результат:** ERR_OK, если завершение работы прошло успешно (или PCB уже выключен), еще один err_t при ошибке.

  **Форма вызова [`tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L19479):**

  ```lm2
  net\lwip\tcp_shutdown(input_pcb input_shut_rx input_shut_tx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:501](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L501) · [tcp.h:471](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3642fe0ea01851e8).

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `recv` | Conn/pcb выбирает соединение; recv устанавливает callback входящих данных. |
| `dataptr`, `len`, `apiflags` | Write ставит len байтов из dataptr в очередь отправки; apiflags задаёт копирование данных и признак продолжения. Recved/tcp_recvd получает число байтов, уже обработанных приложением, и освобождает место в окне приёма. |

- [`net\altcp_output`](../../docs/core_catalog/bindings/net.lm2#L15551)

  **Форма вызова [`altcp_output`](../../docs/core_catalog/bindings/net.lm2#L15551):**

  ```lm2
  net\lwip\altcp_output(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b346c0c084de2565).

- [`net\altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L17073)

  **Форма вызова [`altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L17073):**

  ```lm2
  net\lwip\altcp_recv(input_conn input_recv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e316a7508634b75e).

- [`net\altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L17164)

  **Форма вызова [`altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L17164):**

  ```lm2
  net\lwip\altcp_recved(input_conn input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3f201bac1556e16).

- [`net\altcp_write`](../../docs/core_catalog/bindings/net.lm2#L17153)

  **Форма вызова [`altcp_write`](../../docs/core_catalog/bindings/net.lm2#L17153):**

  ```lm2
  net\lwip\altcp_write(input_conn input_dataptr input_len input_apiflags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [altcp.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f11f601de3e57b6c).

- [`net\netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L17621)

  **Форма вызова [`netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L17621):**

  ```lm2
  net\lwip\netconn_tcp_recvd(input_conn input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:339](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_41efdedaa1c19776).

- [`net\tcp_output`](../../docs/core_catalog/bindings/net.lm2#L16082)

  **Результат:** ERR_OK, если данные были отправлены или нечего отправить другой err_t при ошибке

  **Форма вызова [`tcp_output`](../../docs/core_catalog/bindings/net.lm2#L16082):**

  ```lm2
  net\lwip\tcp_output(input_pcb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp_out.c:1232](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp_out.c#L1232) · [tcp.h:478](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d34d9d4475a2cdf1).

- [`net\tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L19377)

  **Форма вызова [`tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L19377):**

  ```lm2
  net\lwip\tcp_recv(input_pcb input_recv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:2008](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2008) · [tcp.h:416](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_121d8810588f7bc0).

- [`net\tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L19399)

  **Форма вызова [`tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L19399):**

  ```lm2
  net\lwip\tcp_recved(input_pcb input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:962](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L962) · [tcp.h:457](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f6e28d3724b87d40).

- [`net\tcp_write`](../../docs/core_catalog/bindings/net.lm2#L19311)

  **Результат:** ERR_OK, если поставлен в очередь, другой err_t при ошибке

  **Форма вызова [`tcp_write`](../../docs/core_catalog/bindings/net.lm2#L19311):**

  ```lm2
  net\lwip\tcp_write(input_pcb input_dataptr input_len input_apiflags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp_out.c:353](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp_out.c#L353) · [tcp.h:473](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_200d2735f0353561).

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `function`, `ctx`, `msg`, `tcpip_init_done`, `arg` | Function вызывается с ctx в TCP/IP-контексте; msg хранит подготовленный callback. Tcpip_init_done получает arg после инициализации стека. |
| `pcb`, `id`, `callbacks` | Pcb и id выбирают слот дополнительных данных; callbacks обслуживают его жизненный цикл. |
| `p`, `inp`, `input_fn` | P — входящий пакет, inp — интерфейс приёма; input_fn выбирает обработчик пакета. |
| `msecs`, `h`, `arg` | Timeout назначает h(arg) через msecs миллисекунд; untimeout отменяет таймер по той же паре h/arg. |

- [`net\tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L19436)

  **Форма вызова [`tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L19436):**

  ```lm2
  net\lwip\tcp_ext_arg_set_callbacks(input_pcb input_id input_callbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcp.c:2595](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2595) · [tcp.h:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4c9c6a82ccf13d45).

- [`net\tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L19882)

  **Форма вызова [`tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L19882):**

  ```lm2
  net\lwip\tcpip_callback(input_function input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_97c687909e454ebe).

- [`net\tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L19888)

  **Форма вызова [`tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L19888):**

  ```lm2
  net\lwip\tcpip_callback_wait(input_function input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7eeb8d0175e69dcc).

- [`net\tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L16132)

  **Форма вызова [`tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L16132):**

  ```lm2
  net\lwip\tcpip_callbackmsg_delete(input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b5450246626f5604).

- [`net\tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L19905)

  **Форма вызова [`tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L19905):**

  ```lm2
  net\lwip\tcpip_callbackmsg_new(input_function input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L85) · [tcpip.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4ebf2366a2ed6f51).

- [`net\tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L16119)

  **Форма вызова [`tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L16119):**

  ```lm2
  net\lwip\tcpip_callbackmsg_trycallback(input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b1664999002c8d07).

- [`net\tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L16124)

  **Форма вызова [`tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L16124):**

  ```lm2
  net\lwip\tcpip_callbackmsg_trycallback_fromisr(input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c4b46606192038a3).

- [`net\tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L19916)

  **Форма вызова [`tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L19916):**

  ```lm2
  net\lwip\tcpip_init(input_tcpip_init_done input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f68dc1be4a66a60b).

- [`net\tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L18451)

  **Форма вызова [`tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L18451):**

  ```lm2
  net\lwip\tcpip_inpkt(input_p input_inp input_input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_19b3ed0674de7be7).

- [`net\tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L18757)

  **Форма вызова [`tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L18757):**

  ```lm2
  net\lwip\tcpip_input(input_p input_inp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bda3b1df7294631d).

- [`net\tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L20708)

  **Форма вызова [`tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L20708):**

  ```lm2
  net\lwip\tcpip_thread_poll_one()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tcpip.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_9859ac853f6c40cc).

- [`net\tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L19944)

  **Форма вызова [`tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L19944):**

  ```lm2
  net\lwip\tcpip_timeout(input_msecs input_h input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6f0ece683c4ee7c7).

- [`net\tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L19894)

  **Форма вызова [`tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L19894):**

  ```lm2
  net\lwip\tcpip_try_callback(input_function input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d9f2bd5d0cbf65b7).

- [`net\tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L19858)

  **Форма вызова [`tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L19858):**

  ```lm2
  net\lwip\tcpip_untimeout(input_h input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tcpip.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f6bca1d424d8f75a).

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
