# Сокеты и операции соединения

Сокеты и операции соединения — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Сокет открывают, связывают с локальным адресом при необходимости, затем соединяют с узлом или переводят в режим ожидания подключений. Чтение и запись учитывают частичную передачу; параметры сокета управляют блокировкой, ожиданием и поведением соединения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4772) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L22088) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L34) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9708) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10193) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\socket_accept`](../../docs/core_catalog/bindings/net.lm2#L42691) — Принять новый запрос соединения.
- [`net\socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L42692) — Задать фильтр приёма соединений уровня ОС.
- [`net\socket_bind`](../../docs/core_catalog/bindings/net.lm2#L42696) — Привязать сокет к его порту.
- [`net\socket_close`](../../docs/core_catalog/bindings/net.lm2#L42697)
- [`net\socket_connect`](../../docs/core_catalog/bindings/net.lm2#L42698) — Запросить соединение с сокетом на этой или другой машине.
- [`net\socket_create`](../../docs/core_catalog/bindings/net.lm2#L42699)
- [`net\socket_listen`](../../docs/core_catalog/bindings/net.lm2#L42702) — Прослушивать привязанный сокет для приёма соединений.
- [`net\socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L42712) — Закрыть чтение, запись или оба направления сокета.
- [`net\cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L42099) — Создать токен соединения для аутентификации клиента и безопасного подключения к серверу.
- [`net\dyad_close`](../../docs/core_catalog/bindings/net.lm2#L42251)
- [`net\dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L42252)
- [`net\dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L42264)
- [`net\dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L42265)
- [`net\dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L42266)
- [`net\dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L42267)
- [`net\dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L42268)
- [`net\dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L42273)
- [`net\enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L42337)
- [`net\enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L42338)
- [`net\enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L42339)
- [`net\enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L42340)
- [`net\enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L42344)
- [`net\enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L42348)
- [`net\lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L42443)
- [`net\lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L42444)
- [`net\lwip_close`](../../docs/core_catalog/bindings/net.lm2#L42446)
- [`net\lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L42447)
- [`net\lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L42467)
- [`net\lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L42480)
- [`net\lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L42481)
- [`net\netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L42558)
- [`net\netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L42559)
- [`net\netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L42560)
- [`net\netconn_close`](../../docs/core_catalog/bindings/net.lm2#L42561)
- [`net\netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L42562)
- [`net\netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L42563)
- [`net\netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L42564)
- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L42571)
- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L42572)
- [`net\netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L42573)
- [`net\netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L42581)
- [`net\raw_bind`](../../docs/core_catalog/bindings/net.lm2#L42665)
- [`net\raw_connect`](../../docs/core_catalog/bindings/net.lm2#L42667)
- [`net\raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L42668)
- [`net\raw_new`](../../docs/core_catalog/bindings/net.lm2#L42669)
- [`net\raw_remove`](../../docs/core_catalog/bindings/net.lm2#L42672)
- [`net\sio_open`](../../docs/core_catalog/bindings/net.lm2#L42676) — Открыть последовательное устройство для обмена данными.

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

- [`net\socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L42694) — Проверить, находится ли сокет у отметки срочных данных OOB/Urgent.
- [`net\socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L42700)
- [`net\socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L42701) — Задать данные, связанные с текущим сокетом.
- [`net\socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L42703) — Получить параметры указанного сокета.
- [`net\socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L42704) — Настроить параметры указанного сокета.
- [`net\socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L42705)
- [`net\socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L42713) — Получить тайм-аут указанного сокета.
- [`net\socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L42714) — Задать тайм-аут указанного сокета.
- [`net\socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L42715)
- [`net\dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L42249)
- [`net\dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L42250)
- [`net\dyad_end`](../../docs/core_catalog/bindings/net.lm2#L42253)
- [`net\dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L42255)
- [`net\dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L42256)
- [`net\dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L42257)
- [`net\dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L42258)
- [`net\dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L42259)
- [`net\dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L42260)
- [`net\dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L42261)
- [`net\dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L42262)
- [`net\dyad_init`](../../docs/core_catalog/bindings/net.lm2#L42263)
- [`net\dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L42269)
- [`net\dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L42270)
- [`net\dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L42271)
- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L42272)
- [`net\dyad_update`](../../docs/core_catalog/bindings/net.lm2#L42274)
- [`net\enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L42341)
- [`net\enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L42343)
- [`net\enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L42345)
- [`net\enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L42347)
- [`net\enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L42349)
- [`net\enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L42350)
- [`net\fcntl`](../../docs/core_catalog/bindings/net.lm2#L42367)
- [`net\lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L42449)
- [`net\lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L42455)
- [`net\lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L42456)
- [`net\lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L42457)
- [`net\lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L42465)
- [`net\lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L42469)
- [`net\lwip_select`](../../docs/core_catalog/bindings/net.lm2#L42475)
- [`net\lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L42479)
- [`net\netconn_err`](../../docs/core_catalog/bindings/net.lm2#L42565)

<a id="example-capi_5d416440fd4f8901"></a>
#### Пример: `net\dyad_getBytesSent`

Чтение счётчика отправленных байтов нового потока до соединения или записи.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\dyad\prepared\dyad_getBytesSent(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_stream` | Ненулевой поток, возвращённый `dyad_newStream` в инициализированном примере. Соединение, прослушивание и запись ещё не выполнялись. |

Условия примера:

- Выполните пример в изолированном жизненном цикле dyad и проверьте выделение потока.
- Пример закрывает поток и выполняет обычное завершение библиотеки. Метод чтения счётчика не получает владение.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_dyad.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/systems_dyad.help.lmx#L63)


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

- [`net\socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L42695) — При пустом буфере приёма сокета проверить, закрыл ли удалённый узел свою сторону передачи, так что следующий `apr_socket_read` вернёт `APR_EOF`.
- [`net\socket_recv`](../../docs/core_catalog/bindings/net.lm2#L42706) — Прочитать данные из сети.
- [`net\socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L42707) — Прочитать данные из сокета.
- [`net\socket_send`](../../docs/core_catalog/bindings/net.lm2#L42708) — Отправить данные по сети.
- [`net\socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L42709) — Отправить файл из открытого дескриптора в сокет с необязательными заголовками и завершающими данными.
- [`net\socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L42710)
- [`net\socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L42711) — Отправить несколько буферов по сети.
- [`net\dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L42275)
- [`net\dyad_write`](../../docs/core_catalog/bindings/net.lm2#L42276)
- [`net\dyad_writef`](../../docs/core_catalog/bindings/net.lm2#L42277)
- [`net\enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L42346)
- [`net\lwip_read`](../../docs/core_catalog/bindings/net.lm2#L42470)
- [`net\lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L42471)
- [`net\lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L42472)
- [`net\lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L42473)
- [`net\lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L42474)
- [`net\lwip_send`](../../docs/core_catalog/bindings/net.lm2#L42476)
- [`net\lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L42477)
- [`net\lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L42478)
- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42482)
- [`net\lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L42483)
- [`net\lwip_write`](../../docs/core_catalog/bindings/net.lm2#L42490)
- [`net\lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L42491)
- [`net\netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L42574)
- [`net\netconn_send`](../../docs/core_catalog/bindings/net.lm2#L42579)
- [`net\netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L42580)
- [`net\netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42583)
- [`net\netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L42584)
- [`net\netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L42585)
- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L42586)
- [`net\raw_recv`](../../docs/core_catalog/bindings/net.lm2#L42671)
- [`net\raw_send`](../../docs/core_catalog/bindings/net.lm2#L42673)
- [`net\raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L42674)
- [`net\raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L42675)
- [`net\sio_read`](../../docs/core_catalog/bindings/net.lm2#L42677) — Прочитать данные из последовательного устройства.
- [`net\sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L42678) — Прервать блокирующий вызов `sio_read()`.
- [`net\sio_recv`](../../docs/core_catalog/bindings/net.lm2#L42679) — Принять один символ из последовательного устройства.
- [`net\sio_send`](../../docs/core_catalog/bindings/net.lm2#L42680) — Отправить один символ последовательному устройству.
- [`net\sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L42681) — Попытаться прочитать данные из последовательного устройства.
- [`net\sio_write`](../../docs/core_catalog/bindings/net.lm2#L42682) — Записать данные в последовательное устройство.
- [`net\sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L42754) — Запустить поток с именем `name` и приоритетом `prio`, начиная с функции `thread()`.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
