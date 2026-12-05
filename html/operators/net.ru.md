# Сетевые операции

Сетевые операции — библиотеки Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP и Mbed TLS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Сетевой обмен включает адресацию, создание соединения или датаграммного канала, передачу и обработку событий. Здесь оставлены общие операции, а TCP, сокеты, HTTP и другие крупные семейства вынесены на отдельные страницы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L31774) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4772) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L22088) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L34) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10193) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/bindings/net.lm2#L42577)
- [`net\netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L42578)
- [`net\udp_bind`](../../docs/core_catalog/bindings/net.lm2#L42802)
- [`net\udp_connect`](../../docs/core_catalog/bindings/net.lm2#L42804)
- [`net\udp_debug_print`](../../docs/core_catalog/bindings/net.lm2#L42805)
- [`net\udp_disconnect`](../../docs/core_catalog/bindings/net.lm2#L42806)
- [`net\udp_input`](../../docs/core_catalog/bindings/net.lm2#L42808)
- [`net\udp_recv`](../../docs/core_catalog/bindings/net.lm2#L42812)
- [`net\udp_remove`](../../docs/core_catalog/bindings/net.lm2#L42813)
- [`net\udp_send`](../../docs/core_catalog/bindings/net.lm2#L42814)
- [`net\udp_send_chksum`](../../docs/core_catalog/bindings/net.lm2#L42815)
- [`net\udp_sendto`](../../docs/core_catalog/bindings/net.lm2#L42816)
- [`net\udp_sendto_chksum`](../../docs/core_catalog/bindings/net.lm2#L42817)
- [`net\udp_sendto_if`](../../docs/core_catalog/bindings/net.lm2#L42818)
- [`net\udp_sendto_if_chksum`](../../docs/core_catalog/bindings/net.lm2#L42819)
- [`net\udp_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L42820)
- [`net\udp_sendto_if_src_chksum`](../../docs/core_catalog/bindings/net.lm2#L42821)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Аргументов нет: udp_init подготавливает подсистему UDP, udp_new возвращает новый UDP PCB.

- [`net\udp_init`](../../docs/core_catalog/bindings/net.lm2#L42807)
- [`net\udp_new`](../../docs/core_catalog/bindings/net.lm2#L42810)

<a id="purpose-multicast"></a>
## Multicast и группы узлов

Участие в группе определяет, какие групповые сообщения принимает интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `conn` | Сокет APR или netconn, для которого настраивают multicast. |
| `join`, `addr`, `multiaddr`, `source` | Join/addr/multiaddr выбирает multicast-группу. Source ограничивает подписку указанным отправителем, если передан. |
| `iface`, `netif_addr`, `if_idx` | Интерфейс участия в группе: адрес интерфейса либо его индекс. |
| `ttl`, `opt`, `join_or_leave` | Ttl ограничивает число переходов пакета; opt включает loopback multicast. Join_or_leave выбирает вступление в группу или выход. |

- [`net\mcast_hops`](../../docs/core_catalog/bindings/net.lm2#L42505) — Задать время жизни `ttl` многоадресной передачи.
- [`net\mcast_interface`](../../docs/core_catalog/bindings/net.lm2#L42506) — Задать интерфейс исходящей многоадресной передачи.
- [`net\mcast_join`](../../docs/core_catalog/bindings/net.lm2#L42507) — Присоединиться к группе многоадресной рассылки.
- [`net\mcast_leave`](../../docs/core_catalog/bindings/net.lm2#L42508) — Покинуть группу многоадресной рассылки.
- [`net\mcast_loopback`](../../docs/core_catalog/bindings/net.lm2#L42509) — Включить или выключить возврат отправителю пакетов IP multicast.
- [`net\netconn_join_leave_group`](../../docs/core_catalog/bindings/net.lm2#L42569)
- [`net\netconn_join_leave_group_netif`](../../docs/core_catalog/bindings/net.lm2#L42570)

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

- [`net\altcp_tls_alloc`](../../docs/core_catalog/bindings/net.lm2#L42051) — Создать PCB слоя `ALTCP_TLS` и его внутренний TCP PCB.
- [`net\altcp_tls_create_config_client`](../../docs/core_catalog/bindings/net.lm2#L42055) — Создать дескриптор конфигурации клиента `ALTCP_TLS`.
- [`net\altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/bindings/net.lm2#L42056) — Создать дескриптор конфигурации клиента `ALTCP_TLS` с взаимной аутентификацией сервера и клиента.
- [`net\altcp_tls_create_config_server`](../../docs/core_catalog/bindings/net.lm2#L42057) — Создать дескриптор конфигурации сервера `ALTCP_TLS`, подготовленный для нескольких сертификатов.
- [`net\altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L42058) — Создать дескриптор конфигурации сервера `ALTCP_TLS` с одним сертификатом: сокращение для `altcp_tls_create_config_server` и `altcp_tls_config_server_add_privkey_cert`.
- [`net\altcp_tls_init_session`](../../docs/core_catalog/bindings/net.lm2#L42063) — Инициализировать буфер TLS-сессии.
- [`net\altcp_tls_new`](../../docs/core_catalog/bindings/net.lm2#L42064) — Создать `ALTCP_TLS` PCB и его внутренний TCP PCB.
- [`net\mbedtls_net_init`](../../docs/core_catalog/bindings/net.lm2#L42497) — Инициализировать контекст для использования или безопасного освобождения.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `config`, `conf`, `privkey`, `privkey_len`, `privkey_pass`, `privkey_pass_len`, `cert`, `cert_len` | Config/conf получает пару закрытый ключ/сертификат и пароль ключа при необходимости; длины соответствующих массивов задаются в байтах. |
| `protos` | Список имён ALPN-протоколов, завершённый NULL, в порядке предпочтения. |
| `conn`, `from` | Conn — TLS-соединение ALTCP; from содержит сохранённую session для возобновления. |
| `ctx` | Сетевой контекст Mbed TLS, переводимый в блокирующий или неблокирующий режим. |

- [`net\altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L42052) — Добавить сертификат в дескриптор конфигурации сервера `ALTCP_TLS`.
- [`net\altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L42053) — Настроить расширение TLS ALPN.
- [`net\altcp_tls_set_session`](../../docs/core_catalog/bindings/net.lm2#L42065) — Восстановить ранее сохранённую сессию.
- [`net\mbedtls_net_set_block`](../../docs/core_catalog/bindings/net.lm2#L42502) — Перевести сокет в блокирующий режим.
- [`net\mbedtls_net_set_nonblock`](../../docs/core_catalog/bindings/net.lm2#L42503) — Перевести сокет в неблокирующий режим.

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

- [`net\altcp_tls_context`](../../docs/core_catalog/bindings/net.lm2#L42054) — Получить указатель на внутренний TLS-контекст для настройки приложением.
- [`net\altcp_tls_wrap`](../../docs/core_catalog/bindings/net.lm2#L42066) — Создать слой `ALTCP_TLS` поверх существующего PCB как внутреннего соединения, например TLS поверх TCP.
- [`net\cn_crypto_generate_key`](../../docs/core_catalog/bindings/net.lm2#L42091) — Создать криптографический ключ стойким способом.
- [`net\cn_crypto_sign_keygen`](../../docs/core_catalog/bindings/net.lm2#L42093) — Создать криптографически стойкую пару ключей для токенов соединения.
- [`net\mbedtls_net_accept`](../../docs/core_catalog/bindings/net.lm2#L42492) — Принять соединение от удалённого клиента.
- [`net\mbedtls_net_bind`](../../docs/core_catalog/bindings/net.lm2#L42493) — Создать принимающий сокет на `bind_ip:port` для выбранного протокола.
- [`net\mbedtls_net_connect`](../../docs/core_catalog/bindings/net.lm2#L42495) — Начать соединение с `host:port` по указанному протоколу.
- [`net\mbedtls_net_poll`](../../docs/core_catalog/bindings/net.lm2#L42498) — Проверить готовность контекста к чтению или записи и дождаться её.
- [`net\mbedtls_net_recv`](../../docs/core_catalog/bindings/net.lm2#L42499) — Прочитать не более `len` символов.
- [`net\mbedtls_net_recv_timeout`](../../docs/core_catalog/bindings/net.lm2#L42500) — Прочитать не более `len` символов с ожиданием не дольше `timeout` секунд.
- [`net\mbedtls_net_send`](../../docs/core_catalog/bindings/net.lm2#L42501) — Записать не более `len` символов.
- [`net\mbedtls_net_usleep`](../../docs/core_catalog/bindings/net.lm2#L42504)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conf` — ALT TCP TLS config, `dest` — сохранённая TLS session, `ctx` — Mbed TLS network context. Соответствующая free/close-функция завершает работу выбранного объекта.

- [`net\altcp_tls_free_config`](../../docs/core_catalog/bindings/net.lm2#L42059) — Освободить дескриптор конфигурации `ALTCP_TLS`.
- [`net\altcp_tls_free_entropy`](../../docs/core_catalog/bindings/net.lm2#L42060) — Освободить глобальный источник энтропии `ALTCP_TLS`.
- [`net\altcp_tls_free_session`](../../docs/core_catalog/bindings/net.lm2#L42061) — Освободить выделенные данные в буфере TLS-сессии.
- [`net\mbedtls_net_close`](../../docs/core_catalog/bindings/net.lm2#L42494) — Закрыть соединение и освободить связанные данные.
- [`net\mbedtls_net_free`](../../docs/core_catalog/bindings/net.lm2#L42496) — Корректно завершить соединение и освободить связанные данные.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `dest` | Conn — действующее TLS-соединение ALTCP; get_session записывает его session в dest. |
| `data`, `byte_count` | Random_bytes заполняет data указанным числом случайных байтов. |

- [`net\altcp_tls_get_session`](../../docs/core_catalog/bindings/net.lm2#L42062) — Сохранить текущую подключённую сессию для повторного использования.
- [`net\cn_crypto_random_bytes`](../../docs/core_catalog/bindings/net.lm2#L42092) — Заполнить буфер криптографически стойкими данными.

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

- [`net\enet_crc32`](../../docs/core_catalog/bindings/net.lm2#L42282)
- [`net\enet_protocol_command_size`](../../docs/core_catalog/bindings/net.lm2#L42332)
- [`net\enet_range_coder_compress`](../../docs/core_catalog/bindings/net.lm2#L42333)
- [`net\enet_range_coder_create`](../../docs/core_catalog/bindings/net.lm2#L42334)
- [`net\enet_range_coder_decompress`](../../docs/core_catalog/bindings/net.lm2#L42335)
- [`net\enet_range_coder_destroy`](../../docs/core_catalog/bindings/net.lm2#L42336)

[Все группы операторов](../operators.ru.md)
