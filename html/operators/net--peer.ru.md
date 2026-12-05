# Обмен между узлами

Обмен между узлами — библиотеки cute_net и ENet.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Узел обмена хранит соединение, очереди пакетов и состояние доставки. Приложение регулярно обслуживает события, принимает входные пакеты и отправляет свои. Статистика задержки, потерь и пропускной способности помогает наблюдать обмен.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-peer"></a>
## Обмен между узлами

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `host`, `peer`, `config`, `client_index` | Client/server, host или peer хранит состояние соединений. Config задаёт сервер Cute Net; client_index выбирает его клиента. |
| `connect_token`, `port`, `application_id`, `use_ipv6`, `address` | Connect_token авторизует подключение Cute Net; port/application_id/use_ipv6 задаёт клиент. Address у ENet create — локальный адрес, у connect — адрес сервера. |
| `channelCount`, `peerCount`, `channelLimit`, `incomingBandwidth`, `outgoingBandwidth` | PeerCount ограничивает число peers, channelLimit/channelCount — число каналов. Incoming/outgoingBandwidth задаёт лимиты ENet в байтах в секунду; ноль снимает соответствующий лимит. |
| `user_allocator_context`, `notify_client`, `data` | User_allocator_context передаётся выделению памяти Cute Net. Notify_client выбирает отправку уведомления об отключении. Data — пользовательское число, передаваемое в событии подключения/отключения ENet. |

- [`net\cn_client_connect`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L387) — Последовательно попытаться подключить клиента ко всем серверам из токена подключения.
- [`net\cn_client_create`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L400)
- [`net\cn_client_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L415)
- [`net\cn_client_disconnect`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L427)
- [`net\cn_server_create`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L730)
- [`net\cn_server_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L742)
- [`net\cn_server_disconnect_client`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L754)
- [`net\cn_server_is_client_connected`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L850)
- [`net\enet_host_connect`](../../docs/core_catalog/bindings/systems_enet.lm3#L850)
- [`net\enet_host_create`](../../docs/core_catalog/bindings/systems_enet.lm3#L865)
- [`net\enet_host_destroy`](../../docs/core_catalog/bindings/systems_enet.lm3#L881)
- [`net\enet_peer_disconnect`](../../docs/core_catalog/bindings/systems_enet.lm3#L1080)
- [`net\enet_peer_disconnect_later`](../../docs/core_catalog/bindings/systems_enet.lm3#L1093)
- [`net\enet_peer_disconnect_now`](../../docs/core_catalog/bindings/systems_enet.lm3#L1106)
- [`net\enet_peer_on_connect`](../../docs/core_catalog/bindings/systems_enet.lm3#L1159)
- [`net\enet_peer_on_disconnect`](../../docs/core_catalog/bindings/systems_enet.lm3#L1171)
- [`net\enet_peer_reset`](../../docs/core_catalog/bindings/systems_enet.lm3#L1268)
- [`net\enet_peer_reset_queues`](../../docs/core_catalog/bindings/systems_enet.lm3#L1280)

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `host`, `peer`, `client_index`, `state`, `address_and_port` | Client/server/host/peer выбирает объект, client_index — клиента сервера. State преобразуется в текст. Address_and_port задаёт адрес запуска сервера либо объявляемый публичный адрес. |
| `latency`, `jitter`, `drop_chance`, `duplicate_chance` | Симулятор принимает задержку и jitter в секундах, вероятности потери/дублирования — от 0 до 1. |
| `incomingBandwidth`, `outgoingBandwidth`, `channelLimit`, `channelID`, `packet` | Bandwidth задаётся в байтах в секунду; channelLimit ограничивает каналы. Broadcast передаёт packet всем peers через channelID. |
| `pingInterval`, `rtt`, `interval`, `acceleration`, `deceleration`, `timeoutLimit`, `timeoutMinimum`, `timeoutMaximum` | PingInterval, rtt, interval и границы timeout измеряются в миллисекундах. Acceleration/deceleration меняют throttle; timeoutLimit — множитель, используемый при определении timeout. |
| `compressor`, `outgoingCommand` | Compressor задаёт функции сжатия и их состояние; outgoingCommand — подготовленная протокольная команда для очереди peer. |

- [`net\cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L439)
- [`net\cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L468)
- [`net\cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L480)
- [`net\cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L504)
- [`net\cn_client_state_get`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L546)
- [`net\cn_client_state_string`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L558)
- [`net\cn_server_config_defaults`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L719)
- [`net\cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L768)
- [`net\cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L798)
- [`net\cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L811)
- [`net\cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L837)
- [`net\cn_server_set_public_ip`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L892)
- [`net\cn_server_start`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L905) — Запустить сервер для приёма новых клиентских соединений.
- [`net\cn_server_stop`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L918)
- [`net\enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/systems_enet.lm3#L759)
- [`net\enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/systems_enet.lm3#L773)
- [`net\enet_host_broadcast`](../../docs/core_catalog/bindings/systems_enet.lm3#L785)
- [`net\enet_host_channel_limit`](../../docs/core_catalog/bindings/systems_enet.lm3#L799)
- [`net\enet_host_compress`](../../docs/core_catalog/bindings/systems_enet.lm3#L825)
- [`net\enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/systems_enet.lm3#L838)
- [`net\enet_host_random`](../../docs/core_catalog/bindings/systems_enet.lm3#L905)
- [`net\enet_host_random_seed`](../../docs/core_catalog/bindings/systems_enet.lm3#L917)
- [`net\enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/systems_enet.lm3#L1147)
- [`net\enet_peer_ping`](../../docs/core_catalog/bindings/systems_enet.lm3#L1183)
- [`net\enet_peer_ping_interval`](../../docs/core_catalog/bindings/systems_enet.lm3#L1195)
- [`net\enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/systems_enet.lm3#L1306)
- [`net\enet_peer_throttle`](../../docs/core_catalog/bindings/systems_enet.lm3#L1319)
- [`net\enet_peer_throttle_configure`](../../docs/core_catalog/bindings/systems_enet.lm3#L1332)
- [`net\enet_peer_timeout`](../../docs/core_catalog/bindings/systems_enet.lm3#L1347)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `peer`, `client_index` | Объект соединения и, у сервера Cute Net, индекс получателя. |
| `packet`, `size`, `send_reliably`, `channelID` | Cute Net send читает size байтов из packet; send_reliably выбирает надёжную доставку. ENet send читает packet и номер канала; receive возвращает пакет результатом, а его channelID — через указатель. |

- [`net\cn_client_send`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L531) — Отправить пакет серверу.
- [`net\cn_server_send`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L876) — Отправить пакет клиенту.
- [`net\enet_peer_receive`](../../docs/core_catalog/bindings/systems_enet.lm3#L1255)
- [`net\enet_peer_send`](../../docs/core_catalog/bindings/systems_enet.lm3#L1292)

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `host`, `peer`, `event` | Объект обслуживаемого соединения; event получает очередное событие Cute Net или ENet. |
| `dt`, `current_time`, `timeout` | Dt — прошедшее время в секундах; current_time — Unix time в секундах. ENet service ожидает не дольше timeout миллисекунд. |
| `channel`, `queuedCommand`, `command`, `sentTime` | Channel выбирает очередь входящих команд; queuedCommand/command содержит команду. SentTime — отметка времени подтверждаемого пакета ENet. |
| `data`, `dataLength`, `flags`, `fragmentCount`, `packet`, `offset`, `length` | Входящая команда читает dataLength байтов data с flags и числом фрагментов fragmentCount. Исходящая команда ссылается на length байтов packet начиная с offset. |

- [`net\cn_client_update`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L570) — Вызывать один раз за итерацию игрового цикла после `cn_client_connect`.
- [`net\cn_server_pop_event`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L863) — Получить события подключения, отключения клиента или приёма пакета данных сервером.
- [`net\cn_server_update`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L930)
- [`net\enet_host_check_events`](../../docs/core_catalog/bindings/systems_enet.lm3#L812)
- [`net\enet_host_flush`](../../docs/core_catalog/bindings/systems_enet.lm3#L893)
- [`net\enet_host_service`](../../docs/core_catalog/bindings/systems_enet.lm3#L928)
- [`net\enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/systems_enet.lm3#L1119)
- [`net\enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/systems_enet.lm3#L1133)
- [`net\enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/systems_enet.lm3#L1208)
- [`net\enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/systems_enet.lm3#L1222)
- [`net\enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/systems_enet.lm3#L1239)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
