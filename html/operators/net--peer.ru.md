# Обмен между узлами

Обмен между узлами — библиотеки cute_net и ENet.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Узел обмена хранит соединение, очереди пакетов и состояние доставки. Приложение регулярно обслуживает события, принимает входные пакеты и отправляет свои. Статистика задержки, потерь и пропускной способности помогает наблюдать обмен.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L2784) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L6434) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L2935)

  Клиент попытается подключиться ко всем серверам, указанным в token подключения, один за другим. Если ни один сервер не может быть подключен к состоянию клиента, будет установлено состояние ошибки. Вызовите `cn_client_state_get`, чтобы получить состояние клиента. После вызова `cn_client_connect` ожидаются последовательные вызовы `cn_client_update`, где `cn_client_update` выполнит подтверждение подключения и предпримет попытки подключения к вашим серверам.

  **Форма вызова [`cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L2935):**

  ```lm2
  net\cute_net\cn_client_connect(input_client input_connect_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L350) · [cute_net.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_a0bedad9aeabdc21).

- [`net\cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L2873)

  **Форма вызова [`cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L2873):**

  ```lm2
  net\cute_net\cn_client_create(input_port input_application_id input_use_ipv6 input_user_allocator_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L340) · [cute_net.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_87d759b3f449d254).

- [`net\cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L3242)

  **Форма вызова [`cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L3242):**

  ```lm2
  net\cute_net\cn_client_destroy(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_b56355158bb3c14e).

- [`net\cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L3247)

  **Форма вызова [`cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L3247):**

  ```lm2
  net\cute_net\cn_client_disconnect(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_4ef42a1202e7ae3b).

- [`net\cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L2824)

  **Форма вызова [`cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L2824):**

  ```lm2
  net\cute_net\cn_server_create(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5afffcee93b17b95).

- [`net\cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L3256)

  **Форма вызова [`cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L3256):**

  ```lm2
  net\cute_net\cn_server_destroy(input_server)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_8f6a5eb711991e9f).

- [`net\cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L3165)

  **Форма вызова [`cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L3165):**

  ```lm2
  net\cute_net\cn_server_disconnect_client(input_server input_client_index input_notify_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_43dae543cc2f087d).

- [`net\cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L3123)

  **Форма вызова [`cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L3123):**

  ```lm2
  net\cute_net\cn_server_is_client_connected(input_server input_client_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_8a777f03aeffb190).

- [`net\enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L6867)

  Инициирует соединение с внешним хостом. Возвращенный узел не завершит соединение до тех пор, пока enet_host_service() не уведомит о событии ENET_EVENT_TYPE_CONNECT для узла.

  **Результат:** одноранговый узел, представляющий внешний хост в случае успеха, NULL в случае неудачи

  **Форма вызова [`enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L6867):**

  ```lm2
  net\enet\enet_host_connect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [host.c:174](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L174) · [enet.h:569](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_cc3996afb49ea388).

- [`net\enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L6728)

  Создает хост для общения с одноранговыми узлами.

  **Результат:** хост в случае успеха и NULL в случае неудачи

  **Форма вызова [`enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L6728):**

  ```lm2
  net\enet\enet_host_create(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [host.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L13) · [enet.h:567](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d2bf17e64f0360d4).

- [`net\enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L7213)

  Уничтожает хост и все связанные с ним ресурсы.

  **Форма вызова [`enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L7213):**

  ```lm2
  net\enet\enet_host_destroy(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [host.c:137](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L137) · [enet.h:568](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L568)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f2a35b058b676fe3).

- [`net\enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L6961)

  Запросите отключение от узла. Событие ENET_EVENT_DISCONNECT будет сгенерировано функцией enet_host_service() после завершения отключения.

  **Форма вызова [`enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L6961):**

  ```lm2
  net\enet\enet_peer_disconnect(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:531](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L531) · [enet.h:588](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_c325e5a3b04d492e).

- [`net\enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L6969)

  Запросите отключение от узла, но только после отправки всех стоящих в очереди исходящих packet. Событие ENET_EVENT_DISCONNECT будет сгенерировано функцией enet_host_service() после завершения отключения.

  **Форма вызова [`enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L6969):**

  ```lm2
  net\enet\enet_peer_disconnect_later(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L585) · [enet.h:590](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_1950d17151ecb8c9).

- [`net\enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L6978)

  Принудительно отключиться от узла. Событие ENET_EVENT_DISCONNECT генерироваться не будет. Внешний узел не гарантированно получит уведомление об отключении и сбрасывается сразу после возврата из этой function.

  **Форма вызова [`enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L6978):**

  ```lm2
  net\enet\enet_peer_disconnect_now(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L499) · [enet.h:589](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_6060085453caaf07).

- [`net\enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L7276)

  **Форма вызова [`enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L7276):**

  ```lm2
  net\enet\enet_peer_on_connect(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:601](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_41efd8f67f308ac1).

- [`net\enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L7281)

  **Форма вызова [`enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L7281):**

  ```lm2
  net\enet\enet_peer_on_disconnect(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:602](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_59b59a7f1d84b768).

- [`net\enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L7296)

  Принудительно отключает одноранговый узел. Внешний хост, представленный одноранговым узлом, не уведомляется об отключении, и при его подключении к локальному хосту истечет timeout.

  **Форма вызова [`enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L7296):**

  ```lm2
  net\enet\enet_peer_reset(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:376](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L376) · [enet.h:587](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_00573c214da3068a).

- [`net\enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L7301)

  **Форма вызова [`enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L7301):**

  ```lm2
  net\enet\enet_peer_reset_queues(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:593](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_daaa0ba8bd67a553).

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `host`, `peer`, `client_index`, `state`, `address_and_port` | Client/server/host/peer выбирает объект, client_index — клиента сервера. State преобразуется в текст. Address_and_port задаёт адрес запуска сервера либо объявляемый публичный адрес. |
| `latency`, `jitter`, `drop_chance`, `duplicate_chance` | Симулятор принимает задержку и jitter в секундах, вероятности потери/дублирования — от 0 до 1. |
| `incomingBandwidth`, `outgoingBandwidth`, `channelLimit`, `channelID`, `packet` | Bandwidth задаётся в байтах в секунду; channelLimit ограничивает каналы. Broadcast передаёт packet всем peers через channelID. |
| `pingInterval`, `rtt`, `interval`, `acceleration`, `deceleration`, `timeoutLimit`, `timeoutMinimum`, `timeoutMaximum` | PingInterval, rtt, interval и границы timeout измеряются в миллисекундах. Acceleration/deceleration меняют throttle; timeoutLimit — множитель, используемый при определении timeout. |
| `compressor`, `outgoingCommand` | Compressor задаёт функции сжатия и их состояние; outgoingCommand — подготовленная протокольная команда для очереди peer. |

- [`net\cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L2984)

  **Форма вызова [`cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L2984):**

  ```lm2
  net\cute_net\cn_client_enable_network_simulator(input_client input_latency input_jitter input_drop_chance input_duplicate_chance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_74d57b9c65513642).

- [`net\cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3219)

  **Форма вызова [`cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3219):**

  ```lm2
  net\cute_net\cn_client_get_incoming_kbps_estimate(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_1b1863732546e743).

- [`net\cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3224)

  **Форма вызова [`cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3224):**

  ```lm2
  net\cute_net\cn_client_get_outgoing_kbps_estimate(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_68112a86a001af33).

- [`net\cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L3234)

  **Форма вызова [`cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L3234):**

  ```lm2
  net\cute_net\cn_client_get_rtt_estimate(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_cf0e91312d94f8e9).

- [`net\cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L2844)

  **Форма вызова [`cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L2844):**

  ```lm2
  net\cute_net\cn_client_state_get(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_7198be6c17b22e60).

- [`net\cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L2792)

  **Форма вызова [`cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L2792):**

  ```lm2
  net\cute_net\cn_client_state_string(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_e9cea56344ef5cc6).

- [`net\cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L3209)

  **Форма вызова [`cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L3209):**

  ```lm2
  net\cute_net\cn_server_config_defaults()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cute_net.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_0550ec2dc5571007).

- [`net\cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3111)

  **Форма вызова [`cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3111):**

  ```lm2
  net\cute_net\cn_server_enable_network_simulator(input_server input_latency input_jitter input_drop_chance input_duplicate_chance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_812d61668d1143ec).

- [`net\cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3134)

  **Форма вызова [`cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3134):**

  ```lm2
  net\cute_net\cn_server_get_incoming_kbps_estimate(input_server input_client_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_9b1f695c0e60fe5a).

- [`net\cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3140)

  **Форма вызова [`cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3140):**

  ```lm2
  net\cute_net\cn_server_get_outgoing_kbps_estimate(input_server input_client_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_33c9fc421c204c25).

- [`net\cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L3152)

  **Форма вызова [`cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L3152):**

  ```lm2
  net\cute_net\cn_server_get_rtt_estimate(input_server input_client_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5ff53d56cff5b272).

- [`net\cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L3061)

  предупреждение — только для тестовых/девелоперских сборок!

  **Форма вызова [`cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L3061):**

  ```lm2
  net\cute_net\cn_server_set_public_ip(input_server input_address_and_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L540) · [cute_net.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5f50bd2ed16fd54f).

- [`net\cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L3050)

  Запускает сервер, готовый принимать новые клиентские соединения.

  **Форма вызова [`cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L3050):**

  ```lm2
  net\cute_net\cn_server_start(input_server input_address_and_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L460) · [cute_net.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_ea836941380d6452).

- [`net\cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L3261)

  **Форма вызова [`cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L3261):**

  ```lm2
  net\cute_net\cn_server_stop(input_server)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_7a97c4baaa8f5669).

- [`net\enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L6834)

  Регулирует ограничения пропускной способности хоста. parameter входящей и исходящей полосы пропускания идентичны по function parameter, указанным в enet_host_create().

  **Форма вызова [`enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L6834):**

  ```lm2
  net\enet\enet_host_bandwidth_limit(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [host.c:323](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L323) · [enet.h:577](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_66940a52dc133bf4).

- [`net\enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L7207)

  **Форма вызова [`enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L7207):**

  ```lm2
  net\enet\enet_host_bandwidth_throttle(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:578](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_cfc8bbf50881d96e).

- [`net\enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L6848)

  Ставит packet в queue для отправки всем узлам, связанным с хостом.

  **Форма вызова [`enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L6848):**

  ```lm2
  net\enet\enet_host_broadcast(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [host.c:266](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L266) · [enet.h:573](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_4dcc7ce8c879559e).

- [`net\enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L6923)

  Ограничивает максимально разрешенные каналы будущих входящих соединений.

  **Форма вызова [`enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L6923):**

  ```lm2
  net\enet\enet_host_channel_limit(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [host.c:306](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L306) · [enet.h:576](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_031a97569f2c730e).

- [`net\enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L6879)

  Устанавливает компрессор packet, который хост должен использовать для сжатия и распаковки packet.

  **Форма вызова [`enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L6879):**

  ```lm2
  net\enet\enet_host_compress(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [host.c:290](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L290) · [enet.h:574](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_07cc1209f93ed7b7).

- [`net\enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L7230)

  Устанавливает компрессор packet, который должен использовать хост, в кодировщик диапазона по умолчанию.

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L7230):**

  ```lm2
  net\enet\enet_host_compress_with_range_coder(input_host)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [compress.c:633](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/compress.c#L633) · [enet.h:575](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_9c5b94a085865ed4).

- [`net\enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L7199)

  **Форма вызова [`enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L7199):**

  ```lm2
  net\enet\enet_host_random(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:580](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f654efcba3a07e3f).

- [`net\enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L7143)

  **Форма вызова [`enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L7143):**

  ```lm2
  net\enet\enet_host_random_seed()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [enet.h:579](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_77aa20150b1ea626).

- [`net\enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L7268)

  **Форма вызова [`enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L7268):**

  ```lm2
  net\enet\enet_peer_has_outgoing_commands(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:594](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_5ae0330c30d19e1f).

- [`net\enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L7289)

  Отправляет запрос ping партнеру. Запросы ping учитываются в среднем времени прохождения туда и обратно, как указано в field roundTripTime в structure ENetPeer. ENet автоматически проверяет все подключенные узлы через определенные промежутки времени, однако эту function можно вызывать для обеспечения более частых запросов проверки связи.

  **Форма вызова [`enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L7289):**

  ```lm2
  net\enet\enet_peer_ping(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:438](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L438) · [enet.h:584](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L584)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_5c9e4bc633700f75).

- [`net\enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L6985)

  Устанавливает интервал, с которым пинги будут отправляться одноранговому узлу.

  **Форма вызова [`enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L6985):**

  ```lm2
  net\enet\enet_peer_ping_interval(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:459](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L459) · [enet.h:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_3c4113e5ab3f07b0).

- [`net\enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L7110)

  **Форма вызова [`enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L7110):**

  ```lm2
  net\enet\enet_peer_setup_outgoing_command(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:595](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_58e11d7479c3fa9c).

- [`net\enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L6949)

  **Форма вызова [`enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L6949):**

  ```lm2
  net\enet\enet_peer_throttle(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:592](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_4843059d4dc2777a).

- [`net\enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L7002)

  Настраивает parameter дроссельной заслонки для узла.

  **Форма вызова [`enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L7002):**

  ```lm2
  net\enet\enet_peer_throttle_configure(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L13) · [enet.h:591](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d8eaace214de8a19).

- [`net\enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L7011)

  Устанавливает parameter timeout для однорангового узла.

  **Форма вызова [`enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L7011):**

  ```lm2
  net\enet\enet_peer_timeout(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:474](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L474) · [enet.h:586](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L586)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_dab361d10782627b).

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `peer`, `client_index` | Объект соединения и, у сервера Cute Net, индекс получателя. |
| `packet`, `size`, `send_reliably`, `channelID` | Cute Net send читает size байтов из packet; send_reliably выбирает надёжную доставку. ENet send читает packet и номер канала; receive возвращает пакет результатом, а его channelID — через указатель. |

- [`net\cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L2953)

  Отправляет packet на сервер. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

  **Форма вызова [`cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L2953):**

  ```lm2
  net\cute_net\cn_client_send(input_client input_packet input_size input_send_reliably)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L372) · [cute_net.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_afdd0f2a9111ebd6).

- [`net\cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L3081)

  Отправляет packet клиенту. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

  **Форма вызова [`cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L3081):**

  ```lm2
  net\cute_net\cn_server_send(input_server input_packet input_size input_client_index input_send_reliably)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L512) · [cute_net.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_7ada3ae9978b32df).

- [`net\enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L7124)

  Пытается исключить из очереди любой входящий packet, поставленный в очередь.

  **Результат:** pointer на packet или NULL, если нет доступных входящих packet в очереди

  **Форма вызова [`enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L7124):**

  ```lm2
  net\enet\enet_peer_receive(input_arg1 input_channelID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:224](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L224) · [enet.h:583](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_289a493a5e43989a).

- [`net\enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L7027)

  Ставит packet в queue на отправку.

  **Результат:** 0 в случае успеха < 0 в случае неудачи

  **Форма вызова [`enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L7027):**

  ```lm2
  net\enet\enet_peer_send(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [peer.c:92](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L92) · [enet.h:582](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f0b12ca441a9b669).

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `host`, `peer`, `event` | Объект обслуживаемого соединения; event получает очередное событие Cute Net или ENet. |
| `dt`, `current_time`, `timeout` | Dt — прошедшее время в секундах; current_time — Unix time в секундах. ENet service ожидает не дольше timeout миллисекунд. |
| `channel`, `queuedCommand`, `command`, `sentTime` | Channel выбирает очередь входящих команд; queuedCommand/command содержит команду. SentTime — отметка времени подтверждаемого пакета ENet. |
| `data`, `dataLength`, `flags`, `fragmentCount`, `packet`, `offset`, `length` | Входящая команда читает dataLength байтов data с flags и числом фрагментов fragmentCount. Исходящая команда ссылается на length байтов packet начиная с offset. |

- [`net\cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L2967)

  Вы должны вызывать его для каждого игрового цикла после вызова `cn_client_connect`.

  **Форма вызова [`cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L2967):**

  ```lm2
  net\cute_net\cn_client_update(input_client input_dt input_current_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L360) · [cute_net.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_d0044db4a141c00b).

- [`net\cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L3192)

  События сервера уведомляют о том, когда клиент подключается/отключается или отправляет packet payload. Когда закончите, вы должны освободить packet payload с помощью `cn_server_free_packet`.

  **Форма вызова [`cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L3192):**

  ```lm2
  net\cute_net\cn_server_pop_event(input_server input_event)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L502) · [cute_net.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_8d16859e2d296079).

- [`net\cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L3094)

  **Форма вызова [`cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L3094):**

  ```lm2
  net\cute_net\cn_server_update(input_server input_dt input_current_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_f24880ae276fdf53).

- [`net\enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L6893)

  Проверяет наличие событий в очереди на хосте и отправляет одно из них, если оно доступно.

  **Результат:** > 0, если событие было отправлено. 0, если событий нет. < 0 в случае сбоя.

  **Форма вызова [`enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L6893):**

  ```lm2
  net\enet\enet_host_check_events(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [protocol.c:1759](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1759) · [enet.h:570](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_9231fb418f86124f).

- [`net\enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L7219)

  Отправляет все packet, находящиеся в очереди на указанном хосте, назначенным узлам.

  **Форма вызова [`enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L7219):**

  ```lm2
  net\enet\enet_host_flush(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [protocol.c:1745](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1745) · [enet.h:572](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_176ee1420728e47a).

- [`net\enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L6910)

  Ожидает событий на указанном хосте и передает packet между хостом и его узлами.

  **Результат:** > 0, если событие произошло в течение указанного периода времени. 0, если событие не произошло. < 0 в случае сбоя.

  **Форма вызова [`enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L6910):**

  ```lm2
  net\enet\enet_host_service(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [protocol.c:1780](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1780) · [enet.h:571](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_3153064a9e075cfd).

- [`net\enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L7092)

  **Форма вызова [`enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L7092):**

  ```lm2
  net\enet\enet_peer_dispatch_incoming_reliable_commands(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:600](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_7dc1e2c6dd57cb4c).

- [`net\enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L7099)

  **Форма вызова [`enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L7099):**

  ```lm2
  net\enet\enet_peer_dispatch_incoming_unreliable_commands(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:599](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_121daf251e11445c).

- [`net\enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L7041)

  **Форма вызова [`enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L7041):**

  ```lm2
  net\enet\enet_peer_queue_acknowledgement(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:598](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_eb73d3dd42a634a3).

- [`net\enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L7079)

  **Форма вызова [`enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L7079):**

  ```lm2
  net\enet\enet_peer_queue_incoming_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:597](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_7160313a754e0c09).

- [`net\enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L7059)

  **Форма вызова [`enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L7059):**

  ```lm2
  net\enet\enet_peer_queue_outgoing_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:596](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_28692119266604f9).

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
