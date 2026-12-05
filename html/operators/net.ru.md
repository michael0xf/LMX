# Сетевые операции

Сетевые операции — библиотеки Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP и Mbed TLS.

[Все группы операторов](../operators.ru.md)

Группа: `net`.

Сетевой обмен включает адресацию, создание соединения или датаграммного канала, передачу и обработку событий. Здесь оставлены общие операции, а TCP, сокеты, HTTP и другие крупные семейства вынесены на отдельные страницы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- `net\netconn_recv_udp_raw_netbuf`
- `net\netconn_recv_udp_raw_netbuf_flags`
- `net\udp_bind`
- `net\udp_connect`
- `net\udp_debug_print`
- `net\udp_disconnect`
- `net\udp_input`
- `net\udp_recv`
- `net\udp_remove`
- `net\udp_send`
- `net\udp_send_chksum`
- `net\udp_sendto`
- `net\udp_sendto_chksum`
- `net\udp_sendto_if`
- `net\udp_sendto_if_chksum`
- `net\udp_sendto_if_src`
- `net\udp_sendto_if_src_chksum`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\udp_init`
- `net\udp_new`

<a id="purpose-multicast"></a>
## Multicast и группы узлов

Участие в группе определяет, какие групповые сообщения принимает интерфейс.

- `net\apr_mcast_hops` — Задать время жизни `ttl` многоадресной передачи.
- `net\apr_mcast_interface` — Задать интерфейс исходящей многоадресной передачи.
- `net\apr_mcast_join` — Присоединиться к группе многоадресной рассылки.
- `net\apr_mcast_leave` — Покинуть группу многоадресной рассылки.
- `net\apr_mcast_loopback` — Включить или выключить возврат отправителю пакетов IP multicast.
- `net\netconn_join_leave_group`
- `net\netconn_join_leave_group_netif`

<a id="purpose-tls"></a>
## Защищённые соединения

Настройки защищённого канала связывают транспорт с ключами и проверкой удалённой стороны.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\altcp_tls_alloc` — Создать PCB слоя `ALTCP_TLS` и его внутренний TCP PCB.
- `net\altcp_tls_create_config_client` — Создать дескриптор конфигурации клиента `ALTCP_TLS`.
- `net\altcp_tls_create_config_client_2wayauth` — Создать дескриптор конфигурации клиента `ALTCP_TLS` с взаимной аутентификацией сервера и клиента.
- `net\altcp_tls_create_config_server` — Создать дескриптор конфигурации сервера `ALTCP_TLS`, подготовленный для нескольких сертификатов.
- `net\altcp_tls_create_config_server_privkey_cert` — Создать дескриптор конфигурации сервера `ALTCP_TLS` с одним сертификатом: сокращение для `altcp_tls_create_config_server` и `altcp_tls_config_server_add_privkey_cert`.
- `net\altcp_tls_init_session` — Инициализировать буфер TLS-сессии.
- `net\altcp_tls_new` — Создать `ALTCP_TLS` PCB и его внутренний TCP PCB.
- `net\mbedtls_net_init` — Инициализировать контекст для использования или безопасного освобождения.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\altcp_tls_config_server_add_privkey_cert` — Добавить сертификат в дескриптор конфигурации сервера `ALTCP_TLS`.
- `net\altcp_tls_configure_alpn_protocols` — Настроить расширение TLS ALPN.
- `net\altcp_tls_set_session` — Восстановить ранее сохранённую сессию.
- `net\mbedtls_net_set_block` — Перевести сокет в блокирующий режим.
- `net\mbedtls_net_set_nonblock` — Перевести сокет в неблокирующий режим.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\altcp_tls_context` — Получить указатель на внутренний TLS-контекст для настройки приложением.
- `net\altcp_tls_wrap` — Создать слой `ALTCP_TLS` поверх существующего PCB как внутреннего соединения, например TLS поверх TCP.
- `net\cn_crypto_generate_key` — Создать криптографический ключ стойким способом.
- `net\cn_crypto_sign_keygen` — Создать криптографически стойкую пару ключей для токенов соединения.
- `net\mbedtls_net_accept` — Принять соединение от удалённого клиента.
- `net\mbedtls_net_bind` — Создать принимающий сокет на `bind_ip:port` для выбранного протокола.
- `net\mbedtls_net_connect` — Начать соединение с `host:port` по указанному протоколу.
- `net\mbedtls_net_poll` — Проверить готовность контекста к чтению или записи и дождаться её.
- `net\mbedtls_net_recv` — Прочитать не более `len` символов.
- `net\mbedtls_net_recv_timeout` — Прочитать не более `len` символов с ожиданием не дольше `timeout` секунд.
- `net\mbedtls_net_send` — Записать не более `len` символов.
- `net\mbedtls_net_usleep`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\altcp_tls_free_config` — Освободить дескриптор конфигурации `ALTCP_TLS`.
- `net\altcp_tls_free_entropy` — Освободить глобальный источник энтропии `ALTCP_TLS`.
- `net\altcp_tls_free_session` — Освободить выделенные данные в буфере TLS-сессии.
- `net\mbedtls_net_close` — Закрыть соединение и освободить связанные данные.
- `net\mbedtls_net_free` — Корректно завершить соединение и освободить связанные данные.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\altcp_tls_get_session` — Сохранить текущую подключённую сессию для повторного использования.
- `net\cn_crypto_random_bytes` — Заполнить буфер криптографически стойкими данными.

<a id="purpose-packet-coding"></a>
## Сжатие и контроль пакетов

Сжатие изменяет представление передаваемого блока, а контрольное значение проверяет его содержимое.

- `net\enet_crc32`
- `net\enet_protocol_command_size`
- `net\enet_range_coder_compress`
- `net\enet_range_coder_create`
- `net\enet_range_coder_decompress`
- `net\enet_range_coder_destroy`

[Все группы операторов](../operators.ru.md)
