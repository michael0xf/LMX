# Обмен между узлами

Обмен между узлами — библиотеки cute_net и ENet.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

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

- `net\cn_client_connect` — Последовательно попытаться подключить клиента ко всем серверам из токена подключения.
- `net\cn_client_create`
- `net\cn_client_destroy`
- `net\cn_client_disconnect`
- `net\cn_server_create`
- `net\cn_server_destroy`
- `net\cn_server_disconnect_client`
- `net\cn_server_is_client_connected`
- `net\enet_host_connect`
- `net\enet_host_create`
- `net\enet_host_destroy`
- `net\enet_peer_disconnect`
- `net\enet_peer_disconnect_later`
- `net\enet_peer_disconnect_now`
- `net\enet_peer_on_connect`
- `net\enet_peer_on_disconnect`
- `net\enet_peer_reset`
- `net\enet_peer_reset_queues`

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

- `net\cn_client_enable_network_simulator`
- `net\cn_client_get_incoming_kbps_estimate`
- `net\cn_client_get_outgoing_kbps_estimate`
- `net\cn_client_get_rtt_estimate`
- `net\cn_client_state_get`
- `net\cn_client_state_string`
- `net\cn_server_config_defaults`
- `net\cn_server_enable_network_simulator`
- `net\cn_server_get_incoming_kbps_estimate`
- `net\cn_server_get_outgoing_kbps_estimate`
- `net\cn_server_get_rtt_estimate`
- `net\cn_server_set_public_ip`
- `net\cn_server_start` — Запустить сервер для приёма новых клиентских соединений.
- `net\cn_server_stop`
- `net\enet_host_bandwidth_limit`
- `net\enet_host_bandwidth_throttle`
- `net\enet_host_broadcast`
- `net\enet_host_channel_limit`
- `net\enet_host_compress`
- `net\enet_host_compress_with_range_coder`
- `net\enet_host_random`
- `net\enet_host_random_seed`
- `net\enet_peer_has_outgoing_commands`
- `net\enet_peer_ping`
- `net\enet_peer_ping_interval`
- `net\enet_peer_setup_outgoing_command`
- `net\enet_peer_throttle`
- `net\enet_peer_throttle_configure`
- `net\enet_peer_timeout`

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

- `net\cn_client_send` — Отправить пакет серверу.
- `net\cn_server_send` — Отправить пакет клиенту.
- `net\enet_peer_receive`
- `net\enet_peer_send`

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

- `net\cn_client_update` — Вызывать один раз за итерацию игрового цикла после `cn_client_connect`.
- `net\cn_server_pop_event` — Получить события подключения, отключения клиента или приёма пакета данных сервером.
- `net\cn_server_update`
- `net\enet_host_check_events`
- `net\enet_host_flush`
- `net\enet_host_service`
- `net\enet_peer_dispatch_incoming_reliable_commands`
- `net\enet_peer_dispatch_incoming_unreliable_commands`
- `net\enet_peer_queue_acknowledgement`
- `net\enet_peer_queue_incoming_command`
- `net\enet_peer_queue_outgoing_command`

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
