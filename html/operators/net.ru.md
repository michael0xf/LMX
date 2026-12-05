# Сетевые операции

Сетевые операции — библиотеки Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP и Mbed TLS.

[Все группы операторов](../operators.ru.md)

Группа: `net`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx) |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | [Каталог](../../docs/core_catalog/catalog/control_extra_lwip.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_enet.lmx) |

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

- [`net\netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1013)
- [`net\netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1014)
- [`net\udp_bind`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1387)
- [`net\udp_connect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1390)
- [`net\udp_debug_print`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1391)
- [`net\udp_disconnect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1393)
- [`net\udp_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1398)
- [`net\udp_input`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1399)
- [`net\udp_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1402)
- [`net\udp_recv`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1405)
- [`net\udp_remove`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1407)
- [`net\udp_send`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1408)
- [`net\udp_send_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1409)
- [`net\udp_sendto`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1410)
- [`net\udp_sendto_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1411)
- [`net\udp_sendto_if`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1412)
- [`net\udp_sendto_if_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1413)
- [`net\udp_sendto_if_src`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1414)
- [`net\udp_sendto_if_src_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1415)

<a id="purpose-multicast"></a>
## Multicast и группы узлов

- [`net\apr_mcast_hops`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L478) — Задать время жизни `ttl` многоадресной передачи.
- [`net\apr_mcast_interface`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L479) — Задать интерфейс исходящей многоадресной передачи.
- [`net\apr_mcast_join`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L480) — Присоединиться к группе многоадресной рассылки.
- [`net\apr_mcast_leave`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L481) — Покинуть группу многоадресной рассылки.
- [`net\apr_mcast_loopback`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L482) — Включить или выключить возврат отправителю пакетов IP multicast.
- [`net\netconn_join_leave_group`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1000)
- [`net\netconn_join_leave_group_netif`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1001)

<a id="purpose-tls"></a>
## Защищённые соединения

- [`net\altcp_tls_alloc`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L475) — Создать PCB слоя `ALTCP_TLS` и его внутренний TCP PCB.
- [`net\altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L476) — Добавить сертификат в дескриптор конфигурации сервера `ALTCP_TLS`.
- [`net\altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L477) — Настроить расширение TLS ALPN.
- [`net\altcp_tls_context`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L478) — Получить указатель на внутренний TLS-контекст для настройки приложением.
- [`net\altcp_tls_create_config_client`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L479) — Создать дескриптор конфигурации клиента `ALTCP_TLS`.
- [`net\altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L480) — Создать дескриптор конфигурации клиента `ALTCP_TLS` с взаимной аутентификацией сервера и клиента.
- [`net\altcp_tls_create_config_server`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L481) — Создать дескриптор конфигурации сервера `ALTCP_TLS`, подготовленный для нескольких сертификатов.
- [`net\altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L482) — Создать дескриптор конфигурации сервера `ALTCP_TLS` с одним сертификатом: сокращение для `altcp_tls_create_config_server` и `altcp_tls_config_server_add_privkey_cert`.
- [`net\altcp_tls_free_config`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L483) — Освободить дескриптор конфигурации `ALTCP_TLS`.
- [`net\altcp_tls_free_entropy`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L484) — Освободить глобальный источник энтропии `ALTCP_TLS`.
- [`net\altcp_tls_free_session`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L485) — Освободить выделенные данные в буфере TLS-сессии.
- [`net\altcp_tls_get_session`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L486) — Сохранить текущую подключённую сессию для повторного использования.
- [`net\altcp_tls_init_session`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L487) — Инициализировать буфер TLS-сессии.
- [`net\altcp_tls_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L488) — Создать `ALTCP_TLS` PCB и его внутренний TCP PCB.
- [`net\altcp_tls_set_session`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L489) — Восстановить ранее сохранённую сессию.
- [`net\altcp_tls_wrap`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L490) — Создать слой `ALTCP_TLS` поверх существующего PCB как внутреннего соединения, например TLS поверх TCP.
- [`net\cn_crypto_generate_key`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L180) — Создать криптографический ключ стойким способом.
- [`net\cn_crypto_random_bytes`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L182) — Заполнить буфер криптографически стойкими данными.
- [`net\cn_crypto_sign_keygen`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L184) — Создать криптографически стойкую пару ключей для токенов соединения.
- [`net\mbedtls_net_accept`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L829) — Принять соединение от удалённого клиента.
- [`net\mbedtls_net_bind`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L830) — Создать принимающий сокет на `bind_ip:port` для выбранного протокола.
- [`net\mbedtls_net_close`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L831) — Закрыть соединение и освободить связанные данные.
- [`net\mbedtls_net_connect`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L832) — Начать соединение с `host:port` по указанному протоколу.
- [`net\mbedtls_net_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L833) — Корректно завершить соединение и освободить связанные данные.
- [`net\mbedtls_net_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L834) — Инициализировать контекст для использования или безопасного освобождения.
- [`net\mbedtls_net_poll`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L835) — Проверить готовность контекста к чтению или записи и дождаться её.
- [`net\mbedtls_net_recv`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L836) — Прочитать не более `len` символов.
- [`net\mbedtls_net_recv_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L837) — Прочитать не более `len` символов с ожиданием не дольше `timeout` секунд.
- [`net\mbedtls_net_send`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L838) — Записать не более `len` символов.
- [`net\mbedtls_net_set_block`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L839) — Перевести сокет в блокирующий режим.
- [`net\mbedtls_net_set_nonblock`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L840) — Перевести сокет в неблокирующий режим.
- [`net\mbedtls_net_usleep`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L841)

<a id="purpose-packet-coding"></a>
## Сжатие и контроль пакетов

- [`net\enet_crc32`](../../docs/core_catalog/catalog/systems_enet.lmx#L80)
- [`net\enet_protocol_command_size`](../../docs/core_catalog/catalog/systems_enet.lmx#L137)
- [`net\enet_range_coder_compress`](../../docs/core_catalog/catalog/systems_enet.lmx#L138)
- [`net\enet_range_coder_create`](../../docs/core_catalog/catalog/systems_enet.lmx#L139)
- [`net\enet_range_coder_decompress`](../../docs/core_catalog/catalog/systems_enet.lmx#L140)
- [`net\enet_range_coder_destroy`](../../docs/core_catalog/catalog/systems_enet.lmx#L141)

[Все группы операторов](../operators.ru.md)
