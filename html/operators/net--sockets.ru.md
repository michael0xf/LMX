# Сокеты и операции соединения

Сокеты и операции соединения — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Сокет открывают, связывают с локальным адресом при необходимости, затем соединяют с узлом или переводят в режим ожидания подключений. Чтение и запись учитывают частичную передачу; параметры сокета управляют блокировкой, ожиданием и поведением соединения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4310) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19968) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L31) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L8800) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9234) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\socket_accept`](../../docs/core_catalog/bindings/net.lm2#L369) — Принять новый запрос соединения.
- [`net\socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L481) — Задать фильтр приёма соединений уровня ОС.
- [`net\socket_bind`](../../docs/core_catalog/bindings/net.lm2#L503) — Привязать сокет к его порту.
- [`net\socket_close`](../../docs/core_catalog/bindings/net.lm2#L551)
- [`net\socket_connect`](../../docs/core_catalog/bindings/net.lm2#L508) — Запросить соединение с сокетом на этой или другой машине.
- [`net\socket_create`](../../docs/core_catalog/bindings/net.lm2#L41)
- [`net\socket_listen`](../../docs/core_catalog/bindings/net.lm2#L66) — Прослушивать привязанный сокет для приёма соединений.
- [`net\socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L110) — Закрыть чтение, запись или оба направления сокета.
- [`net\cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L4506) — Создать токен соединения для аутентификации клиента и безопасного подключения к серверу.
- [`net\dyad_close`](../../docs/core_catalog/bindings/net.lm2#L8962)
- [`net\dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L8898)
- [`net\dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L8841)
- [`net\dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L8912)
- [`net\dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L8940)
- [`net\dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L8819)
- [`net\dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L8860)
- [`net\dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L9025)
- [`net\enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L9284)
- [`net\enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L9289)
- [`net\enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L9294)
- [`net\enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L9663)
- [`net\enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L9241)
- [`net\enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L9679)
- [`net\lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L20136)
- [`net\lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L20279)
- [`net\lwip_close`](../../docs/core_catalog/bindings/net.lm2#L19986)
- [`net\lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L20284)
- [`net\lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L19997)
- [`net\lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20020)
- [`net\lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L19976)
- [`net\netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L22976)
- [`net\netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L21482)
- [`net\netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L22096)
- [`net\netconn_close`](../../docs/core_catalog/bindings/net.lm2#L22880)
- [`net\netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L21487)
- [`net\netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L22885)
- [`net\netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L22890)
- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22085)
- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L20368)
- [`net\netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L22900)
- [`net\netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22275)
- [`net\raw_bind`](../../docs/core_catalog/bindings/net.lm2#L24136)
- [`net\raw_connect`](../../docs/core_catalog/bindings/net.lm2#L24141)
- [`net\raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24074)
- [`net\raw_new`](../../docs/core_catalog/bindings/net.lm2#L24416)
- [`net\raw_remove`](../../docs/core_catalog/bindings/net.lm2#L24079)
- [`net\sio_open`](../../docs/core_catalog/bindings/net.lm2#L24376) — Открыть последовательное устройство для обмена данными.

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

- [`net\socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L417) — Проверить, находится ли сокет у отметки срочных данных OOB/Urgent.
- [`net\socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L321)
- [`net\socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L203) — Задать данные, связанные с текущим сокетом.
- [`net\socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L160) — Получить параметры указанного сокета.
- [`net\socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L123) — Настроить параметры указанного сокета.
- [`net\socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L492)
- [`net\socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L519) — Получить тайм-аут указанного сокета.
- [`net\socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L88) — Задать тайм-аут указанного сокета.
- [`net\socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L530)
- [`net\dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L8855)
- [`net\dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L8951)
- [`net\dyad_end`](../../docs/core_catalog/bindings/net.lm2#L8967)
- [`net\dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L8977)
- [`net\dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L8982)
- [`net\dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L8987)
- [`net\dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L8992)
- [`net\dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L8997)
- [`net\dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L9019)
- [`net\dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L9014)
- [`net\dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L8935)
- [`net\dyad_init`](../../docs/core_catalog/bindings/net.lm2#L9023)
- [`net\dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L8830)
- [`net\dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L9006)
- [`net\dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L8807)
- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L9008)
- [`net\dyad_update`](../../docs/core_catalog/bindings/net.lm2#L9027)
- [`net\enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L9668)
- [`net\enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L9267)
- [`net\enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L9313)
- [`net\enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L9254)
- [`net\enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L9358)
- [`net\enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L9332)
- [`net\fcntl`](../../docs/core_catalog/bindings/net.lm2#L20033)
- [`net\lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L20009)
- [`net\lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L20148)
- [`net\lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L20153)
- [`net\lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L20048)
- [`net\lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L20076)
- [`net\lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L22312)
- [`net\lwip_select`](../../docs/core_catalog/bindings/net.lm2#L20168)
- [`net\lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L20063)
- [`net\netconn_err`](../../docs/core_catalog/bindings/net.lm2#L22895)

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

- [`net\socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L428) — При пустом буфере приёма сокета проверить, закрыл ли удалённый узел свою сторону передачи, так что следующий `apr_socket_read` вернёт `APR_EOF`.
- [`net\socket_recv`](../../docs/core_catalog/bindings/net.lm2#L440) — Прочитать данные из сети.
- [`net\socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L218) — Прочитать данные из сокета.
- [`net\socket_send`](../../docs/core_catalog/bindings/net.lm2#L445) — Отправить данные по сети.
- [`net\socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L262) — Отправить файл из открытого дескриптора в сокет с необязательными заголовками и завершающими данными.
- [`net\socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L232)
- [`net\socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L246) — Отправить несколько буферов по сети.
- [`net\dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L8925)
- [`net\dyad_write`](../../docs/core_catalog/bindings/net.lm2#L8886)
- [`net\dyad_writef`](../../docs/core_catalog/bindings/net.lm2#L8873)
- [`net\enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L9318)
- [`net\lwip_read`](../../docs/core_catalog/bindings/net.lm2#L20207)
- [`net\lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L20089)
- [`net\lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L20234)
- [`net\lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L20250)
- [`net\lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L20106)
- [`net\lwip_send`](../../docs/core_catalog/bindings/net.lm2#L20221)
- [`net\lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L20111)
- [`net\lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L20266)
- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L22487)
- [`net\lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L22492)
- [`net\lwip_write`](../../docs/core_catalog/bindings/net.lm2#L20195)
- [`net\lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L20094)
- [`net\netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L22955)
- [`net\netconn_send`](../../docs/core_catalog/bindings/net.lm2#L22922)
- [`net\netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L21006)
- [`net\netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L22502)
- [`net\netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L22507)
- [`net\netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L21445)
- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L21655)
- [`net\raw_recv`](../../docs/core_catalog/bindings/net.lm2#L20766)
- [`net\raw_send`](../../docs/core_catalog/bindings/net.lm2#L24173)
- [`net\raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L24204)
- [`net\raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L24192)
- [`net\sio_read`](../../docs/core_catalog/bindings/net.lm2#L20419) — Прочитать данные из последовательного устройства.
- [`net\sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L22630) — Прервать блокирующий вызов `sio_read()`.
- [`net\sio_recv`](../../docs/core_catalog/bindings/net.lm2#L22635) — Принять один символ из последовательного устройства.
- [`net\sio_send`](../../docs/core_catalog/bindings/net.lm2#L22389) — Отправить один символ последовательному устройству.
- [`net\sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L20424) — Попытаться прочитать данные из последовательного устройства.
- [`net\sio_write`](../../docs/core_catalog/bindings/net.lm2#L20429) — Записать данные в последовательное устройство.
- [`net\sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L20786) — Запустить поток с именем `name` и приоритетом `prio`, начиная с функции `thread()`.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
