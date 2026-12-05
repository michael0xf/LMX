# Сокеты и операции соединения

Сокеты и операции соединения — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx) |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | [Каталог](../../docs/core_catalog/catalog/control_extra_lwip.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_dyad.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_dyad.lmx) |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_enet.lmx) |

<a id="purpose-sockets"></a>
## Сокеты и операции соединения

- [`net\apr_socket_accept`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L736) — Принять новый запрос соединения.
- [`net\apr_socket_accept_filter`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L737) — Задать фильтр приёма соединений уровня ОС.
- [`net\apr_socket_atmark`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L739) — Проверить, находится ли сокет у отметки срочных данных OOB/Urgent.
- [`net\apr_socket_atreadeof`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L740) — При пустом буфере приёма сокета проверить, закрыл ли удалённый узел свою сторону передачи, так что следующий `apr_socket_read` вернёт `APR_EOF`.
- [`net\apr_socket_bind`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L741) — Привязать сокет к его порту.
- [`net\apr_socket_close`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L742)
- [`net\apr_socket_connect`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L743) — Запросить соединение с сокетом на этой или другой машине.
- [`net\apr_socket_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L744)
- [`net\apr_socket_data_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L745)
- [`net\apr_socket_data_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L746) — Задать данные, связанные с текущим сокетом.
- [`net\apr_socket_listen`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L747) — Прослушивать привязанный сокет для приёма соединений.
- [`net\apr_socket_opt_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L748) — Получить параметры указанного сокета.
- [`net\apr_socket_opt_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L749) — Настроить параметры указанного сокета.
- [`net\apr_socket_protocol_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L750)
- [`net\apr_socket_recv`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L751) — Прочитать данные из сети.
- [`net\apr_socket_recvfrom`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L752) — Прочитать данные из сокета.
- [`net\apr_socket_send`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L753) — Отправить данные по сети.
- [`net\apr_socket_sendfile`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L754) — Отправить файл из открытого дескриптора в сокет с необязательными заголовками и завершающими данными.
- [`net\apr_socket_sendto`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L755)
- [`net\apr_socket_sendv`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L756) — Отправить несколько буферов по сети.
- [`net\apr_socket_shutdown`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L757) — Закрыть чтение, запись или оба направления сокета.
- [`net\apr_socket_timeout_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L758) — Получить тайм-аут указанного сокета.
- [`net\apr_socket_timeout_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L759) — Задать тайм-аут указанного сокета.
- [`net\apr_socket_type_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L760)
- [`net\cn_generate_connect_token`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L195) — Создать токен соединения для аутентификации клиента и безопасного подключения к серверу.
- [`net\dyad_addListener`](../../docs/core_catalog/catalog/systems_dyad.lmx#L43)
- [`net\dyad_atPanic`](../../docs/core_catalog/catalog/systems_dyad.lmx#L44)
- [`net\dyad_close`](../../docs/core_catalog/catalog/systems_dyad.lmx#L45)
- [`net\dyad_connect`](../../docs/core_catalog/catalog/systems_dyad.lmx#L46)
- [`net\dyad_end`](../../docs/core_catalog/catalog/systems_dyad.lmx#L47)
- [`net\dyad_getBytesReceived`](../../docs/core_catalog/catalog/systems_dyad.lmx#L49)
- [`net\dyad_getBytesSent`](../../docs/core_catalog/catalog/systems_dyad.lmx#L50)
- [`net\dyad_getPort`](../../docs/core_catalog/catalog/systems_dyad.lmx#L51)
- [`net\dyad_getSocket`](../../docs/core_catalog/catalog/systems_dyad.lmx#L52)
- [`net\dyad_getState`](../../docs/core_catalog/catalog/systems_dyad.lmx#L53)
- [`net\dyad_getStreamCount`](../../docs/core_catalog/catalog/systems_dyad.lmx#L54)
- [`net\dyad_getTime`](../../docs/core_catalog/catalog/systems_dyad.lmx#L55)
- [`net\dyad_getVersion`](../../docs/core_catalog/catalog/systems_dyad.lmx#L56)
- [`net\dyad_init`](../../docs/core_catalog/catalog/systems_dyad.lmx#L57)
- [`net\dyad_listen`](../../docs/core_catalog/catalog/systems_dyad.lmx#L58)
- [`net\dyad_listenEx`](../../docs/core_catalog/catalog/systems_dyad.lmx#L59)
- [`net\dyad_newStream`](../../docs/core_catalog/catalog/systems_dyad.lmx#L60)
- [`net\dyad_removeAllListeners`](../../docs/core_catalog/catalog/systems_dyad.lmx#L61)
- [`net\dyad_removeListener`](../../docs/core_catalog/catalog/systems_dyad.lmx#L62)
- [`net\dyad_setNoDelay`](../../docs/core_catalog/catalog/systems_dyad.lmx#L63)
- [`net\dyad_setTickInterval`](../../docs/core_catalog/catalog/systems_dyad.lmx#L64)
- [`net\dyad_setTimeout`](../../docs/core_catalog/catalog/systems_dyad.lmx#L65)
- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/catalog/systems_dyad.lmx#L66)
- [`net\dyad_shutdown`](../../docs/core_catalog/catalog/systems_dyad.lmx#L67)
- [`net\dyad_update`](../../docs/core_catalog/catalog/systems_dyad.lmx#L68)
- [`net\dyad_vwritef`](../../docs/core_catalog/catalog/systems_dyad.lmx#L69)
- [`net\dyad_write`](../../docs/core_catalog/catalog/systems_dyad.lmx#L70)
- [`net\dyad_writef`](../../docs/core_catalog/catalog/systems_dyad.lmx#L71)
- [`net\enet_socket_accept`](../../docs/core_catalog/catalog/systems_enet.lmx#L142)
- [`net\enet_socket_bind`](../../docs/core_catalog/catalog/systems_enet.lmx#L143)
- [`net\enet_socket_connect`](../../docs/core_catalog/catalog/systems_enet.lmx#L144)
- [`net\enet_socket_create`](../../docs/core_catalog/catalog/systems_enet.lmx#L145)
- [`net\enet_socket_destroy`](../../docs/core_catalog/catalog/systems_enet.lmx#L146)
- [`net\enet_socket_get_option`](../../docs/core_catalog/catalog/systems_enet.lmx#L148)
- [`net\enet_socket_listen`](../../docs/core_catalog/catalog/systems_enet.lmx#L149)
- [`net\enet_socket_receive`](../../docs/core_catalog/catalog/systems_enet.lmx#L150)
- [`net\enet_socket_send`](../../docs/core_catalog/catalog/systems_enet.lmx#L151)
- [`net\enet_socket_set_option`](../../docs/core_catalog/catalog/systems_enet.lmx#L152)
- [`net\enet_socket_shutdown`](../../docs/core_catalog/catalog/systems_enet.lmx#L153)
- [`net\enet_socket_wait`](../../docs/core_catalog/catalog/systems_enet.lmx#L154)
- [`net\enet_socketset_select`](../../docs/core_catalog/catalog/systems_enet.lmx#L155)
- [`net\fcntl`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L555)
- [`net\lwip_accept`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L842)
- [`net\lwip_bind`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L843)
- [`net\lwip_close`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L845)
- [`net\lwip_connect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L846)
- [`net\lwip_fcntl`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L849)
- [`net\lwip_getpeername`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L855)
- [`net\lwip_getsockname`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L856)
- [`net\lwip_getsockopt`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L857)
- [`net\lwip_ioctl`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L868)
- [`net\lwip_listen`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L875)
- [`net\lwip_poll`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L879)
- [`net\lwip_read`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L880)
- [`net\lwip_readv`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L881)
- [`net\lwip_recv`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L882)
- [`net\lwip_recvfrom`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L883)
- [`net\lwip_recvmsg`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L884)
- [`net\lwip_select`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L885)
- [`net\lwip_send`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L886)
- [`net\lwip_sendmsg`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L887)
- [`net\lwip_sendto`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L888)
- [`net\lwip_setsockopt`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L889)
- [`net\lwip_shutdown`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L890)
- [`net\lwip_socket`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L891)
- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L893)
- [`net\lwip_socket_thread_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L894)
- [`net\lwip_write`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L905)
- [`net\lwip_writev`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L906)
- [`net\netconn_accept`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L977)
- [`net\netconn_bind`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L979)
- [`net\netconn_bind_if`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L980)
- [`net\netconn_close`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L983)
- [`net\netconn_connect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L984)
- [`net\netconn_delete`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L985)
- [`net\netconn_disconnect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L986)
- [`net\netconn_err`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L987)
- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1003)
- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1006)
- [`net\netconn_prepare_delete`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1008)
- [`net\netconn_recv`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1009)
- [`net\netconn_send`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1015)
- [`net\netconn_sendto`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1016)
- [`net\netconn_shutdown`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1024)
- [`net\netconn_thread_cleanup`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1026)
- [`net\netconn_thread_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1028)
- [`net\netconn_write_partly`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1032)
- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1033)
- [`net\raw_bind`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1187)
- [`net\raw_connect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1190)
- [`net\raw_disconnect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1191)
- [`net\raw_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1197)
- [`net\raw_recv`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1200)
- [`net\raw_remove`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1202)
- [`net\raw_send`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1203)
- [`net\raw_sendto`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1204)
- [`net\raw_sendto_if_src`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1205)
- [`net\sio_open`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1221) — Открыть последовательное устройство для обмена данными.
- [`net\sio_read`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1222) — Прочитать данные из последовательного устройства.
- [`net\sio_read_abort`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1223) — Прервать блокирующий вызов `sio_read()`.
- [`net\sio_recv`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1224) — Принять один символ из последовательного устройства.
- [`net\sio_send`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1225) — Отправить один символ последовательному устройству.
- [`net\sio_tryread`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1226) — Попытаться прочитать данные из последовательного устройства.
- [`net\sio_write`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1227) — Записать данные в последовательное устройство.
- [`net\sys_thread_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1309) — Запустить поток с именем `name` и приоритетом `prio`, начиная с функции `thread()`.

<a id="example-capi_5d416440fd4f8901"></a>
### Пример: `net\dyad_getBytesSent`

Чтение счётчика отправленных байтов нового потока до соединения или записи.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_dyad\capi_5d416440fd4f8901(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_stream` | Ненулевой поток, возвращённый `dyad_newStream` в инициализированном примере. Соединение, прослушивание и запись ещё не выполнялись. |

Условия примера:

- Выполните пример в изолированном жизненном цикле dyad и проверьте выделение потока.
- Пример закрывает поток и выполняет обычное завершение библиотеки. Метод чтения счётчика не получает владение.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/systems_dyad.help.lmx)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
