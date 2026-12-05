# Сокеты и операции соединения

Сокеты и операции соединения — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `thesocket`, `socket`, `s`, `stream`, `conn`, `pcb`, `new_sock`, `new_conn` | Сокет/stream/PCB задаёт соединение. APR create/accept записывает новый сокет через new_sock; netconn accept — через new_conn. |
| `sa`, `address`, `addr`, `addrlen`, `host`, `port`, `name`, `namelen`, `ipaddr` | Bind читает локальный адрес, connect — удалённый. Accept возвращает адрес клиента; у lwIP addrlen задаёт ёмкость sockaddr и получает фактическую длину в байтах. В accept_filter name/args задают имя и параметры фильтра. |
| `family`, `domain`, `type`, `protocol`, `t`, `proto`, `backlog`, `how`, `shut_rx`, `shut_tx`, `if_idx`, `devnum` | Family/domain выбирает семейство адресов, type/t — вид сокета, protocol/proto — протокол. Backlog ограничивает очередь accept; how или shut_rx/shut_tx выбирает направление shutdown. If_idx выбирает интерфейс, devnum — последовательное устройство. |
| `event`, `callback`, `udata`, `connection_pool`, `cont`, `args` | Dyad удаляет callback для event с указанным udata; netconn получает callback событий при создании. Connection_pool/cont задаёт APR pool для нового сокета. |
| `application_id`, `client_id`, `creation_timestamp`, `expiration_timestamp`, `handshake_timeout` | Connect token содержит ID приложения/клиента. Timestamps — Unix time в секундах; handshake_timeout — срок ожидания handshake в секундах. |
| `address_list`, `address_count`, `client_to_server_key`, `server_to_client_key`, `shared_secret_key`, `user_data`, `token_ptr_out` | Address_list содержит address_count адресов серверов. Ключи направлений шифруют обмен; shared_secret_key подписывает token. User_data — данные клиента; token_ptr_out должен вмещать CN_CONNECT_TOKEN_SIZE байтов. |

- [`net\apr_socket_accept`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10972) — Принять новый запрос соединения.
- [`net\apr_socket_accept_filter`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10986) — Задать фильтр приёма соединений уровня ОС.
- [`net\apr_socket_bind`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11040) — Привязать сокет к его порту.
- [`net\apr_socket_close`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11053)
- [`net\apr_socket_connect`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11065) — Запросить соединение с сокетом на этой или другой машине.
- [`net\apr_socket_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11078)
- [`net\apr_socket_listen`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11123) — Прослушивать привязанный сокет для приёма соединений.
- [`net\apr_socket_shutdown`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11269) — Закрыть чтение, запись или оба направления сокета.
- [`net\cn_generate_connect_token`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L684) — Создать токен соединения для аутентификации клиента и безопасного подключения к серверу.
- [`net\dyad_close`](../../docs/core_catalog/bindings/systems_dyad.lm3#L278)
- [`net\dyad_connect`](../../docs/core_catalog/bindings/systems_dyad.lm3#L290)
- [`net\dyad_listen`](../../docs/core_catalog/bindings/systems_dyad.lm3#L399)
- [`net\dyad_listenEx`](../../docs/core_catalog/bindings/systems_dyad.lm3#L412)
- [`net\dyad_newStream`](../../docs/core_catalog/bindings/systems_dyad.lm3#L427)
- [`net\dyad_removeAllListeners`](../../docs/core_catalog/bindings/systems_dyad.lm3#L438)
- [`net\dyad_removeListener`](../../docs/core_catalog/bindings/systems_dyad.lm3#L451)
- [`net\dyad_shutdown`](../../docs/core_catalog/bindings/systems_dyad.lm3#L239)
- [`net\enet_socket_accept`](../../docs/core_catalog/bindings/systems_enet.lm3#L1430)
- [`net\enet_socket_bind`](../../docs/core_catalog/bindings/systems_enet.lm3#L1443)
- [`net\enet_socket_connect`](../../docs/core_catalog/bindings/systems_enet.lm3#L1456)
- [`net\enet_socket_create`](../../docs/core_catalog/bindings/systems_enet.lm3#L1469)
- [`net\enet_socket_listen`](../../docs/core_catalog/bindings/systems_enet.lm3#L1520)
- [`net\enet_socket_shutdown`](../../docs/core_catalog/bindings/systems_enet.lm3#L1577)
- [`net\lwip_accept`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6727)
- [`net\lwip_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6741)
- [`net\lwip_close`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6769)
- [`net\lwip_connect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6781)
- [`net\lwip_listen`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7038)
- [`net\lwip_shutdown`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7231)
- [`net\lwip_socket`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7244)
- [`net\netconn_accept`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7935)
- [`net\netconn_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7948)
- [`net\netconn_bind_if`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7962)
- [`net\netconn_close`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7975)
- [`net\netconn_connect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7987)
- [`net\netconn_delete`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8001)
- [`net\netconn_disconnect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8013)
- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8109)
- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8122)
- [`net\netconn_prepare_delete`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8136)
- [`net\netconn_shutdown`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8243)
- [`net\raw_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9329)
- [`net\raw_connect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9355)
- [`net\raw_disconnect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9368)
- [`net\raw_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9380)
- [`net\raw_remove`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9419)
- [`net\sio_open`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9474) — Открыть последовательное устройство для обмена данными.

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `socket`, `s`, `stream`, `conn` | Существующее соединение для запроса или изменения состояния. |
| `opt`, `option`, `on`, `value`, `level`, `optname`, `optval`, `optlen`, `cmd`, `argp`, `val`, `varargs` | Set читает значение выбранной option; get записывает его. Optlen у getsockopt задаёт ёмкость и получает длину в байтах. Cmd определяет смысл argp/val/дополнительных аргументов ioctl/fcntl. |
| `atmark`, `protocol`, `type`, `t`, `seconds`, `timeout` | Atmark/protocol/type — выходные свойства APR. Timeout t измеряется в микросекундах, Dyad seconds — в секундах. ENet и lwip_poll используют миллисекунды; lwip_select получает timeval. |
| `fds`, `nfds`, `maxfdp1`, `maxSocket`, `readset`, `writeset`, `exceptset`, `readSet`, `writeSet`, `condition` | Poll обрабатывает nfds элементов fds. Select получает наборы дескрипторов и возвращает готовые; maxfdp1 на единицу больше максимального lwIP-дескриптора. ENet wait получает и обновляет маску condition. |
| `callback`, `udata`, `func`, `data`, `key`, `cleanup`, `event` | Dyad регистрирует callback(event, udata) и обработчик panic func. APR data_set сохраняет data под key с cleanup; data_get возвращает сохранённый указатель через data. |
| `address`, `buffers`, `bufferCount`, `name`, `namelen` | ENet receive заполняет bufferCount участков buffers и адрес отправителя address. Getpeername/getsockname записывает name; namelen передаёт ёмкость и возвращает размер адреса. |

- [`net\apr_socket_atmark`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11014) — Проверить, находится ли сокет у отметки срочных данных OOB/Urgent.
- [`net\apr_socket_data_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11094)
- [`net\apr_socket_data_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11108) — Задать данные, связанные с текущим сокетом.
- [`net\apr_socket_opt_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11136) — Получить параметры указанного сокета.
- [`net\apr_socket_opt_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11150) — Настроить параметры указанного сокета.
- [`net\apr_socket_protocol_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11164)
- [`net\apr_socket_timeout_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11282) — Получить тайм-аут указанного сокета.
- [`net\apr_socket_timeout_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11295) — Задать тайм-аут указанного сокета.
- [`net\apr_socket_type_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11308)
- [`net\dyad_addListener`](../../docs/core_catalog/bindings/systems_dyad.lm3#L251)
- [`net\dyad_atPanic`](../../docs/core_catalog/bindings/systems_dyad.lm3#L266)
- [`net\dyad_end`](../../docs/core_catalog/bindings/systems_dyad.lm3#L304)
- [`net\dyad_getBytesReceived`](../../docs/core_catalog/bindings/systems_dyad.lm3#L328)
- [`net\dyad_getBytesSent`](../../docs/core_catalog/bindings/systems_dyad.lm3#L340)
- [`net\dyad_getPort`](../../docs/core_catalog/bindings/systems_dyad.lm3#L352)
- [`net\dyad_getSocket`](../../docs/core_catalog/bindings/systems_dyad.lm3#L364)
- [`net\dyad_getState`](../../docs/core_catalog/bindings/systems_dyad.lm3#L376)
- [`net\dyad_getStreamCount`](../../docs/core_catalog/bindings/systems_dyad.lm3#L208)
- [`net\dyad_getTime`](../../docs/core_catalog/bindings/systems_dyad.lm3#L214)
- [`net\dyad_getVersion`](../../docs/core_catalog/bindings/systems_dyad.lm3#L388)
- [`net\dyad_init`](../../docs/core_catalog/bindings/systems_dyad.lm3#L220)
- [`net\dyad_setNoDelay`](../../docs/core_catalog/bindings/systems_dyad.lm3#L466)
- [`net\dyad_setTickInterval`](../../docs/core_catalog/bindings/systems_dyad.lm3#L225)
- [`net\dyad_setTimeout`](../../docs/core_catalog/bindings/systems_dyad.lm3#L479)
- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/systems_dyad.lm3#L232)
- [`net\dyad_update`](../../docs/core_catalog/bindings/systems_dyad.lm3#L244)
- [`net\enet_socket_destroy`](../../docs/core_catalog/bindings/systems_enet.lm3#L1481)
- [`net\enet_socket_get_option`](../../docs/core_catalog/bindings/systems_enet.lm3#L1506)
- [`net\enet_socket_receive`](../../docs/core_catalog/bindings/systems_enet.lm3#L1533)
- [`net\enet_socket_set_option`](../../docs/core_catalog/bindings/systems_enet.lm3#L1563)
- [`net\enet_socket_wait`](../../docs/core_catalog/bindings/systems_enet.lm3#L1590)
- [`net\enet_socketset_select`](../../docs/core_catalog/bindings/systems_enet.lm3#L1604)
- [`net\fcntl`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5826)
- [`net\lwip_fcntl`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6807)
- [`net\lwip_getpeername`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6888)
- [`net\lwip_getsockname`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6902)
- [`net\lwip_getsockopt`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6916)
- [`net\lwip_ioctl`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7010)
- [`net\lwip_poll`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7065)
- [`net\lwip_select`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7153)
- [`net\lwip_setsockopt`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7215)
- [`net\netconn_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8025)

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

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `socket`, `s`, `stream`, `conn`, `pcb`, `fd` | Сокет, stream, PCB или последовательный интерфейс, через который передают данные. |
| `buf`, `mem`, `data`, `dataptr`, `size`, `len`, `p`, `c` | Send/write читает байты, recv/read записывает их; size/len — число байтов. У APR send/recv len передаёт запрошенную длину и возвращает фактическую; результат функции — status. Raw p и netconn buf — пакетные объекты; sio_send передаёт один байт c. |
| `vec`, `nvec`, `iov`, `iovcnt`, `vectors`, `vectorcnt`, `buffers`, `bufferCount`, `message` | Vectored I/O получает массив участков и число элементов. Readv заполняет участки, writev/sendv читает их; APR sendv возвращает общий объём в len. Message хранит адрес и участки sendmsg/recvmsg. |
| `from`, `fromlen`, `to`, `tolen`, `addr`, `address`, `port`, `netif`, `where`, `ipaddr`, `dst_ip`, `src_ip` | Sendto читает адрес назначения; recvfrom заполняет from и его длину fromlen. Netif/src_ip явно выбирает интерфейс/адрес отправителя raw-пакета. |
| `file`, `hdtr`, `offset`, `new_buf`, `bytes_written` | Sendfile читает файл с байтового offset, добавляя hdtr, и сообщает переданный объём через len. Netconn recv возвращает netbuf через new_buf; partial write возвращает bytes_written. |
| `flags`, `apiflags`, `fmt`, `args`, `varargs`, `atreadeof` | Flags/apiflags задаёт режим передачи; fmt и аргументы задают форматируемый текст. Atreadeof получает признак конца приёма APR. |
| `recv`, `recv_arg`, `name`, `thread`, `arg`, `stacksize`, `prio` | Raw recv регистрирует callback с recv_arg. Sys_thread_new создаёт thread(arg) с именем name, размером стека stacksize и приоритетом prio. |

- [`net\apr_socket_atreadeof`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11027) — При пустом буфере приёма сокета проверить, закрыл ли удалённый узел свою сторону передачи, так что следующий `apr_socket_read` вернёт `APR_EOF`.
- [`net\apr_socket_recv`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11177) — Прочитать данные из сети.
- [`net\apr_socket_recvfrom`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11191) — Прочитать данные из сокета.
- [`net\apr_socket_send`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11207) — Отправить данные по сети.
- [`net\apr_socket_sendfile`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11221) — Отправить файл из открытого дескриптора в сокет с необязательными заголовками и завершающими данными.
- [`net\apr_socket_sendto`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11238)
- [`net\apr_socket_sendv`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11254) — Отправить несколько буферов по сети.
- [`net\dyad_vwritef`](../../docs/core_catalog/bindings/systems_dyad.lm3#L492)
- [`net\dyad_write`](../../docs/core_catalog/bindings/systems_dyad.lm3#L506)
- [`net\dyad_writef`](../../docs/core_catalog/bindings/systems_dyad.lm3#L520)
- [`net\enet_socket_send`](../../docs/core_catalog/bindings/systems_enet.lm3#L1548)
- [`net\lwip_read`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7079)
- [`net\lwip_readv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7093)
- [`net\lwip_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7107)
- [`net\lwip_recvfrom`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7122)
- [`net\lwip_recvmsg`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7139)
- [`net\lwip_send`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7169)
- [`net\lwip_sendmsg`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7184)
- [`net\lwip_sendto`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7198)
- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7258)
- [`net\lwip_socket_thread_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7269)
- [`net\lwip_write`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7364)
- [`net\lwip_writev`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7378)
- [`net\netconn_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8148)
- [`net\netconn_send`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8215)
- [`net\netconn_sendto`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8228)
- [`net\netconn_thread_cleanup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8270)
- [`net\netconn_thread_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8281)
- [`net\netconn_write_partly`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8292)
- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8308)
- [`net\raw_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9405)
- [`net\raw_send`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9431)
- [`net\raw_sendto`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9444)
- [`net\raw_sendto_if_src`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9458)
- [`net\sio_read`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9486) — Прочитать данные из последовательного устройства.
- [`net\sio_read_abort`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9500) — Прервать блокирующий вызов `sio_read()`.
- [`net\sio_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9512) — Принять один символ из последовательного устройства.
- [`net\sio_send`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9524) — Отправить один символ последовательному устройству.
- [`net\sio_tryread`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9537) — Попытаться прочитать данные из последовательного устройства.
- [`net\sio_write`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9551) — Записать данные в последовательное устройство.
- [`net\sys_thread_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9980) — Запустить поток с именем `name` и приоритетом `prio`, начиная с функции `thread()`.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
