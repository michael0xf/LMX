# Сокеты и операции соединения

Сокеты и операции соединения — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

Сокет открывают, связывают с локальным адресом при необходимости, затем соединяют с узлом или переводят в режим ожидания подключений. Чтение и запись учитывают частичную передачу; параметры сокета управляют блокировкой, ожиданием и поведением соединения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_dyad.lm3) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-sockets"></a>
## Сокеты и операции соединения

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

- `net\apr_socket_accept` — Принять новый запрос соединения.
- `net\apr_socket_accept_filter` — Задать фильтр приёма соединений уровня ОС.
- `net\apr_socket_bind` — Привязать сокет к его порту.
- `net\apr_socket_close`
- `net\apr_socket_connect` — Запросить соединение с сокетом на этой или другой машине.
- `net\apr_socket_create`
- `net\apr_socket_listen` — Прослушивать привязанный сокет для приёма соединений.
- `net\apr_socket_shutdown` — Закрыть чтение, запись или оба направления сокета.
- `net\cn_generate_connect_token` — Создать токен соединения для аутентификации клиента и безопасного подключения к серверу.
- `net\dyad_close`
- `net\dyad_connect`
- `net\dyad_listen`
- `net\dyad_listenEx`
- `net\dyad_newStream`
- `net\dyad_removeAllListeners`
- `net\dyad_removeListener`
- `net\dyad_shutdown`
- `net\enet_socket_accept`
- `net\enet_socket_bind`
- `net\enet_socket_connect`
- `net\enet_socket_create`
- `net\enet_socket_listen`
- `net\enet_socket_shutdown`
- `net\lwip_accept`
- `net\lwip_bind`
- `net\lwip_close`
- `net\lwip_connect`
- `net\lwip_listen`
- `net\lwip_shutdown`
- `net\lwip_socket`
- `net\netconn_accept`
- `net\netconn_bind`
- `net\netconn_bind_if`
- `net\netconn_close`
- `net\netconn_connect`
- `net\netconn_delete`
- `net\netconn_disconnect`
- `net\netconn_listen_with_backlog`
- `net\netconn_new_with_proto_and_callback`
- `net\netconn_prepare_delete`
- `net\netconn_shutdown`
- `net\raw_bind`
- `net\raw_connect`
- `net\raw_disconnect`
- `net\raw_new`
- `net\raw_remove`
- `net\sio_open` — Открыть последовательное устройство для обмена данными.

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

- `net\apr_socket_atmark` — Проверить, находится ли сокет у отметки срочных данных OOB/Urgent.
- `net\apr_socket_data_get`
- `net\apr_socket_data_set` — Задать данные, связанные с текущим сокетом.
- `net\apr_socket_opt_get` — Получить параметры указанного сокета.
- `net\apr_socket_opt_set` — Настроить параметры указанного сокета.
- `net\apr_socket_protocol_get`
- `net\apr_socket_timeout_get` — Получить тайм-аут указанного сокета.
- `net\apr_socket_timeout_set` — Задать тайм-аут указанного сокета.
- `net\apr_socket_type_get`
- `net\dyad_addListener`
- `net\dyad_atPanic`
- `net\dyad_end`
- `net\dyad_getBytesReceived`
- `net\dyad_getBytesSent`
- `net\dyad_getPort`
- `net\dyad_getSocket`
- `net\dyad_getState`
- `net\dyad_getStreamCount`
- `net\dyad_getTime`
- `net\dyad_getVersion`
- `net\dyad_init`
- `net\dyad_setNoDelay`
- `net\dyad_setTickInterval`
- `net\dyad_setTimeout`
- `net\dyad_setUpdateTimeout`
- `net\dyad_update`
- `net\enet_socket_destroy`
- `net\enet_socket_get_option`
- `net\enet_socket_receive`
- `net\enet_socket_set_option`
- `net\enet_socket_wait`
- `net\enet_socketset_select`
- `net\fcntl`
- `net\lwip_fcntl`
- `net\lwip_getpeername`
- `net\lwip_getsockname`
- `net\lwip_getsockopt`
- `net\lwip_ioctl`
- `net\lwip_poll`
- `net\lwip_select`
- `net\lwip_setsockopt`
- `net\netconn_err`

<a id="example-capi_5d416440fd4f8901"></a>
#### Пример: `net\dyad_getBytesSent`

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

[Пример на LMX](../../docs/core_catalog/bindings/systems_dyad.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/systems_dyad.help.lmx#L62)


### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

- `net\apr_socket_atreadeof` — При пустом буфере приёма сокета проверить, закрыл ли удалённый узел свою сторону передачи, так что следующий `apr_socket_read` вернёт `APR_EOF`.
- `net\apr_socket_recv` — Прочитать данные из сети.
- `net\apr_socket_recvfrom` — Прочитать данные из сокета.
- `net\apr_socket_send` — Отправить данные по сети.
- `net\apr_socket_sendfile` — Отправить файл из открытого дескриптора в сокет с необязательными заголовками и завершающими данными.
- `net\apr_socket_sendto`
- `net\apr_socket_sendv` — Отправить несколько буферов по сети.
- `net\dyad_vwritef`
- `net\dyad_write`
- `net\dyad_writef`
- `net\enet_socket_send`
- `net\lwip_read`
- `net\lwip_readv`
- `net\lwip_recv`
- `net\lwip_recvfrom`
- `net\lwip_recvmsg`
- `net\lwip_send`
- `net\lwip_sendmsg`
- `net\lwip_sendto`
- `net\lwip_socket_thread_cleanup`
- `net\lwip_socket_thread_init`
- `net\lwip_write`
- `net\lwip_writev`
- `net\netconn_recv`
- `net\netconn_send`
- `net\netconn_sendto`
- `net\netconn_thread_cleanup`
- `net\netconn_thread_init`
- `net\netconn_write_partly`
- `net\netconn_write_vectors_partly`
- `net\raw_recv`
- `net\raw_send`
- `net\raw_sendto`
- `net\raw_sendto_if_src`
- `net\sio_read` — Прочитать данные из последовательного устройства.
- `net\sio_read_abort` — Прервать блокирующий вызов `sio_read()`.
- `net\sio_recv` — Принять один символ из последовательного устройства.
- `net\sio_send` — Отправить один символ последовательному устройству.
- `net\sio_tryread` — Попытаться прочитать данные из последовательного устройства.
- `net\sio_write` — Записать данные в последовательное устройство.
- `net\sys_thread_new` — Запустить поток с именем `name` и приоритетом `prio`, начиная с функции `thread()`.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
