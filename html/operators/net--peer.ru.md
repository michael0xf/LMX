# Обмен между узлами

Обмен между узлами — библиотеки cute_net и ENet.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Узел обмена хранит соединение, очереди пакетов и состояние доставки. Приложение регулярно обслуживает события, принимает входные пакеты и отправляет свои. Статистика задержки, потерь и пропускной способности помогает наблюдать обмен.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L3662) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_enet.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L8240) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L3856)

  Клиент попытается подключиться ко всем серверам, указанным в token подключения, один за другим. Если ни один сервер не может быть подключен к состоянию клиента, будет установлено состояние ошибки. Вызовите `cn_client_state_get`, чтобы получить состояние клиента. После вызова `cn_client_connect` ожидаются последовательные вызовы `cn_client_update`, где `cn_client_update` выполнит подтверждение подключения и предпримет попытки подключения к вашим серверам.

  **Форма вызова [`cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L3856):**

  ```lm2
  net\cute_net\cn_client_connect(input_client input_connect_token)
  ```

  **Реализация в заголовке:** [cute_net.h:8988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8988) · [Адаптер LMX: net.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3843)

  Источник: [cute_net.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-350) · [Адаптер LMX: net.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3843) · [cute_net.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-357) · [Адаптер LMX: net.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3843)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_a0bedad9aeabdc21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L4144)

  **Форма вызова [`cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L4144):**

  ```lm2
  net\cute_net\cn_client_create(input_port input_application_id input_use_ipv6 input_user_allocator_context)
  ```

  **Реализация в заголовке:** [cute_net.h:8957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8957) · [Адаптер LMX: net.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131)

  Источник: [cute_net.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-340) · [Адаптер LMX: net.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131) · [cute_net.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-342) · [Адаптер LMX: net.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_87d759b3f449d254).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L4241)

  **Форма вызова [`cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L4241):**

  ```lm2
  net\cute_net\cn_client_destroy(input_client)
  ```

  **Реализация в заголовке:** [cute_net.h:8979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8979) · [Адаптер LMX: net.lm2:4236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4236)

  Источник: [cute_net.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-348) · [Адаптер LMX: net.lm2:4236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4236)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_b56355158bb3c14e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L4247)

  **Форма вызова [`cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L4247):**

  ```lm2
  net\cute_net\cn_client_disconnect(input_client)
  ```

  **Реализация в заголовке:** [cute_net.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8993) · [Адаптер LMX: net.lm2:4236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4236)

  Источник: [cute_net.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-358) · [Адаптер LMX: net.lm2:4236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4236)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_4ef42a1202e7ae3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L3783)

  **Форма вызова [`cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L3783):**

  ```lm2
  net\cute_net\cn_server_create(input_config)
  ```

  **Реализация в заголовке:** [cute_net.h:9118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9118) · [Адаптер LMX: net.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3777)

  Источник: [cute_net.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-457) · [Адаптер LMX: net.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3777)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5afffcee93b17b95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L4256)

  **Форма вызова [`cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L4256):**

  ```lm2
  net\cute_net\cn_server_destroy(input_server)
  ```

  **Реализация в заголовке:** [cute_net.h:9133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9133) · [Адаптер LMX: net.lm2:4252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4252)

  Источник: [cute_net.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-458) · [Адаптер LMX: net.lm2:4252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4252)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_8f6a5eb711991e9f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L4098)

  **Форма вызова [`cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L4098):**

  ```lm2
  net\cute_net\cn_server_disconnect_client(input_server input_client_index input_notify_client)
  ```

  **Реализация в заголовке:** [cute_net.h:9283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9283) · [Адаптер LMX: net.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4090)

  Источник: [cute_net.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-510) · [Адаптер LMX: net.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4090)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_43dae543cc2f087d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L4085)

  **Форма вызова [`cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L4085):**

  ```lm2
  net\cute_net\cn_server_is_client_connected(input_server input_client_index)
  ```

  <a id="worked-capi_8a777f03aeffb190"></a>
  **Пример на LMX · `cn_server_is_client_connected`**

  Сохраним ответ `cn_server_is_client_connected` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := net\cute_net\cn_server_is_client_connected(server client_index)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [cute_net.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9300) · [Адаптер LMX: net.lm2:4078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4078)

  Источник: [cute_net.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:4078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4078)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_8a777f03aeffb190).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L8847)

  Инициирует соединение с внешним хостом. Возвращенный узел не завершит соединение до тех пор, пока enet_host_service() не уведомит о событии ENET_EVENT_TYPE_CONNECT для узла.

  **Результат:** одноранговый узел, представляющий внешний хост в случае успеха, NULL в случае неудачи

  **Форма вызова [`enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L8847):**

  ```lm2
  net\enet\enet_host_connect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [host.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-184)

  Источник: [host.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-174) · [enet.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-569) · [Адаптер LMX: net.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8833)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_cc3996afb49ea388).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:569 (enet: enet_host_connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-569) · [Адаптер LMX: net.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8833)

- [`net\enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L9172)

  Создает хост для общения с одноранговыми узлами.

  **Результат:** хост в случае успеха и NULL в случае неудачи

  **Форма вызова [`enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L9172):**

  ```lm2
  net\enet\enet_host_create(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ENet будет стратегически отбрасывать packet на определенных сторонах соединения между хостами, чтобы гарантировать, что пропускная способность хоста не будет перегружена.  parameter полосы пропускания также определяют размер окна соединения, который ограничивает количество надежных packet, которые могут находиться в пути в любой момент времени.

  </details>

  **Реализация C:** [host.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-29)

  Источник: [host.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-13) · [enet.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-567) · [Адаптер LMX: net.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9153)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d2bf17e64f0360d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:567 (enet: enet_host_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-567) · [Адаптер LMX: net.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9153)

- [`net\enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L9275)

  Уничтожает хост и все связанные с ним ресурсы.

  **Форма вызова [`enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L9275):**

  ```lm2
  net\enet\enet_host_destroy(input_arg1)
  ```

  **Реализация C:** [host.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-141)

  Источник: [host.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-137) · [enet.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-568) · [Адаптер LMX: net.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9264)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f2a35b058b676fe3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:568 (enet: enet_host_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-568) · [Адаптер LMX: net.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9264)

- [`net\enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L8911)

  Запросите отключение от узла. Событие ENET_EVENT_DISCONNECT будет сгенерировано функцией enet_host_service() после завершения отключения.

  **Форма вызова [`enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L8911):**

  ```lm2
  net\enet\enet_peer_disconnect(input_arg1 input_arg2)
  ```

  **Реализация C:** [peer.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-538)

  Источник: [peer.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-531) · [enet.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-588) · [Адаптер LMX: net.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8903)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_c325e5a3b04d492e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:588 (enet: enet_peer_disconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-588) · [Адаптер LMX: net.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8903)

- [`net\enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L8919)

  Запросите отключение от узла, но только после отправки всех стоящих в очереди исходящих packet. Событие ENET_EVENT_DISCONNECT будет сгенерировано функцией enet_host_service() после завершения отключения.

  **Форма вызова [`enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L8919):**

  ```lm2
  net\enet\enet_peer_disconnect_later(input_arg1 input_arg2)
  ```

  **Реализация C:** [peer.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-592)

  Источник: [peer.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-585) · [enet.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-590) · [Адаптер LMX: net.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8903)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_1950d17151ecb8c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:590 (enet: enet_peer_disconnect_later)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-590) · [Адаптер LMX: net.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8903)

- [`net\enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L8928)

  Принудительно отключиться от узла. Событие ENET_EVENT_DISCONNECT генерироваться не будет. Внешний узел не гарантированно получит уведомление об отключении и сбрасывается сразу после возврата из этой function.

  **Форма вызова [`enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L8928):**

  ```lm2
  net\enet\enet_peer_disconnect_now(input_arg1 input_arg2)
  ```

  **Реализация C:** [peer.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-507)

  Источник: [peer.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-499) · [enet.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-589) · [Адаптер LMX: net.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8903)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_6060085453caaf07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:589 (enet: enet_peer_disconnect_now)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-589) · [Адаптер LMX: net.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8903)

- [`net\enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L9340)

  **Форма вызова [`enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L9340):**

  ```lm2
  net\enet\enet_peer_on_connect(input_arg1)
  ```

  **Реализация C:** [peer.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-353)

  Источник: [enet.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-601) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335) · [peer.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-353)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_41efd8f67f308ac1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:601 (enet: enet_peer_on_connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-601) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335)

- [`net\enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L9346)

  **Форма вызова [`enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L9346):**

  ```lm2
  net\enet\enet_peer_on_disconnect(input_arg1)
  ```

  **Реализация C:** [peer.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-365)

  Источник: [enet.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-602) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335) · [peer.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-365)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_59b59a7f1d84b768).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:602 (enet: enet_peer_on_disconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-602) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335)

- [`net\enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L9361)

  Принудительно отключает одноранговый узел. Внешний хост, представленный одноранговым узлом, не уведомляется об отключении, и при его подключении к локальному хосту истечет timeout.

  **Форма вызова [`enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L9361):**

  ```lm2
  net\enet\enet_peer_reset(input_arg1)
  ```

  **Реализация C:** [peer.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-382)

  Источник: [peer.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-376) · [enet.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-587) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_00573c214da3068a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:587 (enet: enet_peer_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-587) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335)

- [`net\enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L9367)

  **Форма вызова [`enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L9367):**

  ```lm2
  net\enet\enet_peer_reset_queues(input_arg1)
  ```

  **Реализация C:** [peer.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-316)

  Источник: [enet.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-593) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335) · [peer.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-316)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_daaa0ba8bd67a553).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:593 (enet: enet_peer_reset_queues)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-593) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335)

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `host`, `peer`, `client_index`, `state`, `address_and_port` | Client/server/host/peer выбирает объект, client_index — клиента сервера. State преобразуется в текст. Address_and_port задаёт адрес запуска сервера либо объявляемый публичный адрес. |
| `latency`, `jitter`, `drop_chance`, `duplicate_chance` | Симулятор принимает задержку и jitter в секундах, вероятности потери/дублирования — от 0 до 1. |
| `incomingBandwidth`, `outgoingBandwidth`, `channelLimit`, `channelID`, `packet` | Bandwidth задаётся в байтах в секунду; channelLimit ограничивает каналы. Broadcast передаёт packet всем peers через channelID. |
| `pingInterval`, `rtt`, `interval`, `acceleration`, `deceleration`, `timeoutLimit`, `timeoutMinimum`, `timeoutMaximum` | PingInterval, rtt, interval и границы timeout измеряются в миллисекундах. Acceleration/deceleration меняют throttle; timeoutLimit — множитель, используемый при определении timeout. |
| `compressor`, `outgoingCommand` | Compressor задаёт функции сжатия и их состояние; outgoingCommand — подготовленная протокольная команда для очереди peer. |

- [`net\cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3895)

  **Форма вызова [`cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3895):**

  ```lm2
  net\cute_net\cn_client_enable_network_simulator(input_client input_latency input_jitter input_drop_chance input_duplicate_chance)
  ```

  **Реализация в заголовке:** [cute_net.h:9069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9069) · [Адаптер LMX: net.lm2:3881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3881)

  Источник: [cute_net.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-415) · [Адаптер LMX: net.lm2:3881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3881)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_74d57b9c65513642).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4214)

  **Форма вызова [`cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4214):**

  ```lm2
  net\cute_net\cn_client_get_incoming_kbps_estimate(input_client)
  ```

  **Реализация в заголовке:** [cute_net.h:9084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9084) · [Адаптер LMX: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

  Источник: [cute_net.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_1b1863732546e743).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4220)

  **Форма вызова [`cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4220):**

  ```lm2
  net\cute_net\cn_client_get_outgoing_kbps_estimate(input_client)
  ```

  **Реализация в заголовке:** [cute_net.h:9089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9089) · [Адаптер LMX: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

  Источник: [cute_net.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-419) · [Адаптер LMX: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_68112a86a001af33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4232)

  **Форма вызова [`cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4232):**

  ```lm2
  net\cute_net\cn_client_get_rtt_estimate(input_client)
  ```

  **Реализация в заголовке:** [cute_net.h:9079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9079) · [Адаптер LMX: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

  Источник: [cute_net.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-417) · [Адаптер LMX: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_cf0e91312d94f8e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L4272)

  **Форма вызова [`cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L4272):**

  ```lm2
  net\cute_net\cn_client_state_get(input_client)
  ```

  **Реализация в заголовке:** [cute_net.h:9046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9046) · [Адаптер LMX: net.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4266)

  Источник: [cute_net.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-413) · [Адаптер LMX: net.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4266)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_7198be6c17b22e60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L3680)

  **Форма вызова [`cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L3680):**

  ```lm2
  net\cute_net\cn_client_state_string(input_state)
  ```

  **Реализация в заголовке:** [cute_net.h:9051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9051) · [Адаптер LMX: net.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3675)

  Источник: [cute_net.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-414) · [Адаптер LMX: net.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3675)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_e9cea56344ef5cc6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L4203)

  **Форма вызова [`cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L4203):**

  ```lm2
  net\cute_net\cn_server_config_defaults()
  ```

  **Реализация в заголовке:** [cute_net.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-446) · [Адаптер LMX: net.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4198)

  Источник: [cute_net.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-446) · [Адаптер LMX: net.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4198)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_0550ec2dc5571007).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L4030)

  **Форма вызова [`cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L4030):**

  ```lm2
  net\cute_net\cn_server_enable_network_simulator(input_server input_latency input_jitter input_drop_chance input_duplicate_chance)
  ```

  **Реализация в заголовке:** [cute_net.h:9311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9311) · [Адаптер LMX: net.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4017)

  Источник: [cute_net.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-557) · [Адаптер LMX: net.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4017)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_812d61668d1143ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4056)

  **Форма вызова [`cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4056):**

  ```lm2
  net\cute_net\cn_server_get_incoming_kbps_estimate(input_server input_client_index)
  ```

  **Реализация в заголовке:** [cute_net.h:9328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9328) · [Адаптер LMX: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

  Источник: [cute_net.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-560) · [Адаптер LMX: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_9b1f695c0e60fe5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4062)

  **Форма вызова [`cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4062):**

  ```lm2
  net\cute_net\cn_server_get_outgoing_kbps_estimate(input_server input_client_index)
  ```

  **Реализация в заголовке:** [cute_net.h:9334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9334) · [Адаптер LMX: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

  Источник: [cute_net.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-561) · [Адаптер LMX: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_33c9fc421c204c25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4074)

  **Форма вызова [`cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4074):**

  ```lm2
  net\cute_net\cn_server_get_rtt_estimate(input_server input_client_index)
  ```

  **Реализация в заголовке:** [cute_net.h:9322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9322) · [Адаптер LMX: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

  Источник: [cute_net.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-559) · [Адаптер LMX: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5ff53d56cff5b272).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L3991)

  предупреждение — только для тестовых/девелоперских сборок!

  **Форма вызова [`cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L3991):**

  ```lm2
  net\cute_net\cn_server_set_public_ip(input_server input_address_and_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если ваш сервер работает в облаке с общедоступным IP-адресом (настоятельно рекомендуется), эта function совсем не обязательна. Однако в целях тестирования многие разработчики хотят начать с переадресации портов на своей личной машине. К сожалению, современные маршрутизаторы, скорее всего, будут действовать как ваш общедоступный IP. token подключения, который использует клиент, должен использовать адрес IP маршрутизатора. Когда token открывается сервером, сервер заметит, что это локальный IP (что-то вроде 192.168.1.3)  не будет соответствовать общедоступному IP-адресу сервера, указанному в token подключения, что приведет к отключению.

  Вместо этого вы можете указать сервер для сопоставления с его *локальным IP* вместо общедоступного IP. Это, конечно, ставит под угрозу всю систему безопасности, но это отличный способ начать работу, прежде чем изучать, как настроить правильный выделенный сервер с реальным общедоступным адресом IP.

  Для получения дополнительной информации/context вы можете увидеть исходную проблему GitHub по этой теме: https://github.com/RandyGaul/cute_headers/issues/344.

  </details>

  **Реализация в заголовке:** [cute_net.h:9305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9305) · [Адаптер LMX: net.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3984)

  Источник: [cute_net.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3984) · [cute_net.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-555) · [Адаптер LMX: net.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3984)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_5f50bd2ed16fd54f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L3980)

  Запускает сервер, готовый принимать новые клиентские соединения.

  **Форма вызова [`cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L3980):**

  ```lm2
  net\cute_net\cn_server_start(input_server input_address_and_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что не все пользователи смогут получить доступ к адресу сервера ipv6, поэтому было бы полезно также предоставить возможность подключения через ipv4.

  </details>

  **Реализация в заголовке:** [cute_net.h:9143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9143) · [Адаптер LMX: net.lm2:3972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3972)

  Источник: [cute_net.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-460) · [Адаптер LMX: net.lm2:3972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3972) · [cute_net.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-466) · [Адаптер LMX: net.lm2:3972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3972)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_ea836941380d6452).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L4261)

  **Форма вызова [`cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L4261):**

  ```lm2
  net\cute_net\cn_server_stop(input_server)
  ```

  **Реализация в заголовке:** [cute_net.h:9160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9160) · [Адаптер LMX: net.lm2:4252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4252)

  Источник: [cute_net.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-467) · [Адаптер LMX: net.lm2:4252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4252)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_7a97c4baaa8f5669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L8783)

  Регулирует ограничения пропускной способности хоста. parameter входящей и исходящей полосы пропускания идентичны по function parameter, указанным в enet_host_create().

  **Форма вызова [`enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L8783):**

  ```lm2
  net\enet\enet_host_bandwidth_limit(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [host.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-331)

  Источник: [host.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-323) · [enet.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-577) · [Адаптер LMX: net.lm2:8773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8773)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_66940a52dc133bf4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:577 (enet: enet_host_bandwidth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-577) · [Адаптер LMX: net.lm2:8773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8773)

- [`net\enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L9269)

  **Форма вызова [`enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L9269):**

  ```lm2
  net\enet\enet_host_bandwidth_throttle(input_arg1)
  ```

  **Реализация C:** [host.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-339)

  Источник: [enet.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-578) · [Адаптер LMX: net.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9264) · [host.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-339)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_cfc8bbf50881d96e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:578 (enet: enet_host_bandwidth_throttle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-578) · [Адаптер LMX: net.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9264)

- [`net\enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L8797)

  Ставит packet в queue для отправки всем узлам, связанным с хостом.

  **Форма вызова [`enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L8797):**

  ```lm2
  net\enet\enet_host_broadcast(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [host.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-272)

  Источник: [host.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-266) · [enet.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-573) · [Адаптер LMX: net.lm2:8788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8788)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_4dcc7ce8c879559e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:573 (enet: enet_host_broadcast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-573) · [Адаптер LMX: net.lm2:8788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8788)

- [`net\enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L8872)

  Ограничивает максимально разрешенные каналы будущих входящих соединений.

  **Форма вызова [`enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L8872):**

  ```lm2
  net\enet\enet_host_channel_limit(input_arg1 input_arg2)
  ```

  <a id="worked-capi_031a97569f2c730e"></a>
  **Пример на LMX · `enet_host_channel_limit`**

  Посчитаем вызовы `enet_host_channel_limit` при обработке очередного элемента.

  ```lm2
  if: hasItem
      net\enet\enet_host_channel_limit(inputENetHost1 inputSizeT2)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [host.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-311)

  Источник: [host.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-306) · [enet.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:8864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8864)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_031a97569f2c730e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:576 (enet: enet_host_channel_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:8864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8864)

- [`net\enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L8859)

  Устанавливает компрессор packet, который хост должен использовать для сжатия и распаковки packet.

  **Форма вызова [`enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L8859):**

  ```lm2
  net\enet\enet_host_compress(input_arg1 input_arg2)
  ```

  **Реализация C:** [host.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-295)

  Источник: [host.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-290) · [enet.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-574) · [Адаптер LMX: net.lm2:8852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8852)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_07cc1209f93ed7b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:574 (enet: enet_host_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-574) · [Адаптер LMX: net.lm2:8852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8852)

- [`net\enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L9292)

  Устанавливает компрессор packet, который должен использовать хост, в кодировщик диапазона по умолчанию.

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L9292):**

  ```lm2
  net\enet\enet_host_compress_with_range_coder(input_host)
  ```

  **Реализация C:** [compress.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-638)

  Источник: [compress.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-633) · [enet.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9285)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_9c5b94a085865ed4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:575 (enet: enet_host_compress_with_range_coder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9285)

- [`net\enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L9260)

  **Форма вызова [`enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L9260):**

  ```lm2
  net\enet\enet_host_random(input_arg1)
  ```

  **Реализация C:** [host.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-165)

  Источник: [enet.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-580) · [Адаптер LMX: net.lm2:9254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9254) · [host.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f654efcba3a07e3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:580 (enet: enet_host_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-580) · [Адаптер LMX: net.lm2:9254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9254)

- [`net\enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L9203)

  **Форма вызова [`enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L9203):**

  ```lm2
  net\enet\enet_host_random_seed()
  ```

  **Реализация C — варианты исходников:** [unix.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-78) · [win32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-46)

  Источник: [enet.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-579) · [Адаптер LMX: net.lm2:9198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9198)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_77aa20150b1ea626).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:579 (enet: enet_host_random_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-579) · [Адаптер LMX: net.lm2:9198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9198)

- [`net\enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L9331)

  **Форма вызова [`enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L9331):**

  ```lm2
  net\enet\enet_peer_has_outgoing_commands(input_arg1)
  ```

  **Реализация C:** [peer.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-575)

  Источник: [enet.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-594) · [Адаптер LMX: net.lm2:9325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9325) · [peer.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-575)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_5ae0330c30d19e1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:594 (enet: enet_peer_has_outgoing_commands)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-594) · [Адаптер LMX: net.lm2:9325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9325)

- [`net\enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L9354)

  Отправляет запрос ping партнеру. Запросы ping учитываются в среднем времени прохождения туда и обратно, как указано в field roundTripTime в structure ENetPeer. ENet автоматически проверяет все подключенные узлы через определенные промежутки времени, однако эту function можно вызывать для обеспечения более частых запросов проверки связи.

  **Форма вызова [`enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L9354):**

  ```lm2
  net\enet\enet_peer_ping(input_arg1)
  ```

  **Реализация C:** [peer.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-446)

  Источник: [peer.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-438) · [enet.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-584) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_5c9e4bc633700f75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:584 (enet: enet_peer_ping)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-584) · [Адаптер LMX: net.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9335)

- [`net\enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L8935)

  Устанавливает интервал, с которым пинги будут отправляться одноранговому узлу.

  **Форма вызова [`enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L8935):**

  ```lm2
  net\enet\enet_peer_ping_interval(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пинги используются как для мониторинга работоспособности соединения, так и для динамической регулировки дроссельной заслонки в периоды низкого трафика, чтобы дроссельная заслонка имела разумную реакцию во время пиков трафика.

  </details>

  **Реализация C:** [peer.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-469)

  Источник: [peer.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-459) · [enet.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-585) · [Адаптер LMX: net.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8903)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_3c4113e5ab3f07b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:585 (enet: enet_peer_ping_interval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-585) · [Адаптер LMX: net.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8903)

- [`net\enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9012)

  **Форма вызова [`enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9012):**

  ```lm2
  net\enet\enet_peer_setup_outgoing_command(input_arg1 input_arg2)
  ```

  **Реализация C:** [peer.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-637)

  Источник: [enet.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-595) · [Адаптер LMX: net.lm2:9004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9004) · [peer.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-637)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_58e11d7479c3fa9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:595 (enet: enet_peer_setup_outgoing_command)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-595) · [Адаптер LMX: net.lm2:9004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9004)

- [`net\enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L8899)

  **Форма вызова [`enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L8899):**

  ```lm2
  net\enet\enet_peer_throttle(input_arg1 input_arg2)
  ```

  **Реализация C:** [peer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-62)

  Источник: [enet.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-592) · [Адаптер LMX: net.lm2:8891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8891) · [peer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_4843059d4dc2777a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:592 (enet: enet_peer_throttle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-592) · [Адаптер LMX: net.lm2:8891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8891)

- [`net\enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L8952)

  Настраивает parameter дроссельной заслонки для узла.

  **Форма вызова [`enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L8952):**

  ```lm2
  net\enet\enet_peer_throttle_configure(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ненадежные packet отбрасываются ENet в ответ на изменяющиеся условия интернет-соединения с одноранговым узлом. Регулирование представляет собой вероятность того, что ненадежный packet не будет отброшен и, таким образом, отправлен ENet партнеру. Наименьшее среднее время прохождения туда и обратно от отправки надежного packet до получения его подтверждения измеряется в течение времени, заданного parameter интервала в миллисекундах.

  Если измеренное время туда и обратно оказывается значительно меньше среднего времени туда и обратно, измеренного за интервал, то вероятность дросселирования увеличивается, чтобы разрешить больший трафик на величину, указанную в parameter ускорения, который является отношением к константе ENET_PEER_PACKET_THROTTLE_SCALE.

  Если измеренное время туда и обратно оказывается значительно больше, чем среднее время туда и обратно, измеренное за интервал, то вероятность дросселирования уменьшается, чтобы ограничить трафик на величину, указанную в parameter замедления, который является отношением к константе ENET_PEER_PACKET_THROTTLE_SCALE. Если дроссель имеет значение ENET_PEER_PACKET_THROTTLE_SCALE, ENet не отбрасывает ненадежные packet, поэтому будет отправлено 100% всех ненадежных packet. Когда дроссель имеет значение 0, все ненадежные packet отбрасываются ENet, и поэтому будет отправлено 0% всех ненадежных packet.

  Промежуточные значения дроссельной заслонки представляют собой промежуточные вероятности между 0% и 100% отправки ненадежных packet. Ограничения пропускной способности локальных и зарубежных хостов принимаются во внимание для определения разумного предела вероятности дросселирования, выше которого она не должна подниматься даже в самых лучших условиях.

  </details>

  **Реализация C:** [peer.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-43)

  Источник: [peer.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-13) · [enet.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-591) · [Адаптер LMX: net.lm2:8940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8940)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_d8eaace214de8a19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:591 (enet: enet_peer_throttle_configure)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-591) · [Адаптер LMX: net.lm2:8940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8940)

- [`net\enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L8961)

  Устанавливает parameter timeout для однорангового узла.

  **Форма вызова [`enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L8961):**

  ```lm2
  net\enet\enet_peer_timeout(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter timeout управляет тем, как и когда партнер истечет по timeout из-за неспособности подтвердить надежный трафик. В значениях timeout используется экспоненциальный механизм отсрочки, при котором, если надежный packet не подтверждается в пределах, кратных среднему значению RTT плюс допуск на отклонение, timeout будет удваиваться, пока не достигнет установленного предела. Если timeout достигает этого предела и надежные packet были отправлены, но не подтверждены в течение определенного минимального периода времени, партнер будет отключен.

  Альтернативно, если надежные packet были отправлены, но не подтверждены в течение определенного максимального периода времени, одноранговый узел будет отключен независимо от текущего предельного значения timeout.

  </details>

  **Реализация C:** [peer.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-492)

  Источник: [peer.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-474) · [enet.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-586) · [Адаптер LMX: net.lm2:8940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8940)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_dab361d10782627b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:586 (enet: enet_peer_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-586) · [Адаптер LMX: net.lm2:8940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8940)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `peer`, `client_index` | Объект соединения и, у сервера Cute Net, индекс получателя. |
| `packet`, `size`, `send_reliably`, `channelID` | Cute Net send читает size байтов из packet; send_reliably выбирает надёжную доставку. ENet send читает packet и номер канала; receive возвращает пакет результатом, а его channelID — через указатель. |

- [`net\cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L3876)

  Отправляет packet на сервер. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

  **Форма вызова [`cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L3876):**

  ```lm2
  net\cute_net\cn_client_send(input_client input_packet input_size input_send_reliably)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение `send_reliably` true означает, что packet будет отправлен надежно в порядке относительно других надежных packet. При потере packet packet будет отправляться непрерывно до тех пор, пока не будет получено подтверждение от сервера. Ложь означает отправку типичного packet UDP без каких-либо специальных механизмов, касающихся потери packet.

  Надежные packet значительно дороже ненадежных, поэтому старайтесь отправлять любые данные, которые могут быть потеряны из-за потери packet, как ненадежный packet. Конечно, некоторые packet необходимо отправить, поэтому надежность является подходящей. В целях оптимизации некоторые виды данных, например частые обновления преобразований, могут отправляться ненадежно.

  Возвращает результат ошибки, если packet по какой-либо причине не может быть поставлен в очередь. Обычно это означает, что вы отправляете слишком много данных на другой конец и вам нужно замедлиться.

  важное примечание. Если вы отправляете надежные packet, вы _MUST_ отправляете packet как на сервер, так и на клиент. Требуется двусторонняя связь. Если вы отправляете надежные packet только в одну сторону, он никогда не получит ответа от другого конца, благополучно ли прибыли эти packet, и вы остановите соединение. Рекомендуется постоянно отправлять packet туда и обратно на каждом игровом тике. Каждый packet может подтвердить 32 другие packet, поэтому, как правило, убедитесь, что вы отправляете хотя бы один packet на каждый полученный 16.

  </details>

  **Реализация в заголовке:** [cute_net.h:9035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9035) · [Адаптер LMX: net.lm2:3861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3861)

  Источник: [cute_net.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-372) · [Адаптер LMX: net.lm2:3861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3861) · [cute_net.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-397) · [Адаптер LMX: net.lm2:3861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3861)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_afdd0f2a9111ebd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L4012)

  Отправляет packet клиенту. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

  **Форма вызова [`cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L4012):**

  ```lm2
  net\cute_net\cn_server_send(input_server input_packet input_size input_client_index input_send_reliably)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение `send_reliably` true означает, что packet будет отправлен надежно в порядке относительно других надежных packet. При потере packet packet будет отправляться непрерывно до тех пор, пока не будет получено подтверждение от клиента. Ложь означает отправку типичного packet UDP без каких-либо специальных механизмов, касающихся потери packet.

  Надежные packet значительно дороже ненадежных, поэтому старайтесь отправлять любые данные, которые могут быть потеряны из-за потери packet, как ненадежный packet. Конечно, некоторые packet необходимо отправить, поэтому надежность является подходящей. В целях оптимизации некоторые виды данных, например частые обновления преобразований, могут отправляться ненадежно.

  Возвращает результат ошибки, если packet по какой-либо причине не может быть поставлен в очередь. Обычно это означает, что вы отправляете слишком много данных на другой конец и вам нужно замедлиться.

  важное примечание. Если вы отправляете надежные packet, вы _MUST_ отправляете packet как на сервер, так и на клиент. Требуется двусторонняя связь. Если вы отправляете надежные packet только в одну сторону, он никогда не получит ответа от другого конца, благополучно ли прибыли эти packet, и вы остановите соединение. Рекомендуется постоянно отправлять packet туда и обратно на каждом игровом тике. Каждый packet может подтвердить 32 другие packet, поэтому, как правило, убедитесь, что вы отправляете хотя бы один packet на каждый полученный 16.

  </details>

  **Реализация в заголовке:** [cute_net.h:9290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9290) · [Адаптер LMX: net.lm2:3996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3996)

  Источник: [cute_net.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-512) · [Адаптер LMX: net.lm2:3996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3996) · [cute_net.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-537) · [Адаптер LMX: net.lm2:3996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3996)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_7ada3ae9978b32df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L9084)

  Пытается исключить из очереди любой входящий packet, поставленный в очередь.

  **Результат:** pointer на packet или NULL, если нет доступных входящих packet в очереди

  **Форма вызова [`enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L9084):**

  ```lm2
  net\enet\enet_peer_receive(input_arg1 input_channelID)
  ```

  <a id="worked-capi_289a493a5e43989a"></a>
  **Пример на LMX · `enet_peer_receive`**

  Сохраним адрес, возвращённый `enet_peer_receive`, и проверим его перед обращением к данным.

  ```lm2
  @net\enet\ENetPacket: address := net\enet\enet_peer_receive(inputENetPeer1 channelID)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [peer.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-230)

  Источник: [peer.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-224) · [enet.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-583) · [Адаптер LMX: net.lm2:9075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9075)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_289a493a5e43989a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:583 (enet: enet_peer_receive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-583) · [Адаптер LMX: net.lm2:9075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9075)

- [`net\enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L8977)

  Ставит packet в queue на отправку.

  **Результат:** 0 в случае успеха < 0 в случае неудачи

  **Форма вызова [`enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L8977):**

  ```lm2
  net\enet\enet_peer_send(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае успеха ENet примет на себя владение packet, и поэтому enet_packet_destroy в дальнейшем не следует вызывать к нему. В случае сбоя вызывающая сторона все равно должна уничтожить packet самостоятельно, поскольку ENet не поставила packet в очередь. Вызывающая сторона также может проверить field referenceCount packet после отправки, чтобы проверить, поставил ли ENet packet в очередь и, таким образом, увеличил referenceCount.

  </details>

  **Реализация C:** [peer.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-107)

  Источник: [peer.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-92) · [enet.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-582) · [Адаптер LMX: net.lm2:8966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8966)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_f0b12ca441a9b669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:582 (enet: enet_peer_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-582) · [Адаптер LMX: net.lm2:8966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8966)

### Очереди и обслуживание событий

Очереди сохраняют ожидающую работу, а обслуживание событий продвигает обмен.

| Аргументы | Назначение и применение |
| --- | --- |
| `client`, `server`, `host`, `peer`, `event` | Объект обслуживаемого соединения; event получает очередное событие Cute Net или ENet. |
| `dt`, `current_time`, `timeout` | Dt — прошедшее время в секундах; current_time — Unix time в секундах. ENet service ожидает не дольше timeout миллисекунд. |
| `channel`, `queuedCommand`, `command`, `sentTime` | Channel выбирает очередь входящих команд; queuedCommand/command содержит команду. SentTime — отметка времени подтверждаемого пакета ENet. |
| `data`, `dataLength`, `flags`, `fragmentCount`, `packet`, `offset`, `length` | Входящая команда читает dataLength байтов data с flags и числом фрагментов fragmentCount. Исходящая команда ссылается на length байтов packet начиная с offset. |

- [`net\cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L3911)

  Вы должны вызывать его для каждого игрового цикла после вызова `cn_client_connect`.

  **Форма вызова [`cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L3911):**

  ```lm2
  net\cute_net\cn_client_update(input_client input_dt input_current_time)
  ```

  **Реализация в заголовке:** [cute_net.h:8998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8998) · [Адаптер LMX: net.lm2:3900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3900)

  Источник: [cute_net.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-360) · [Адаптер LMX: net.lm2:3900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3900) · [cute_net.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-363) · [Адаптер LMX: net.lm2:3900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3900)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_d0044db4a141c00b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L4126)

  События сервера уведомляют о том, когда клиент подключается/отключается или отправляет packet payload. Когда закончите, вы должны освободить packet payload с помощью `cn_server_free_packet`.

  **Форма вызова [`cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L4126):**

  ```lm2
  net\cute_net\cn_server_pop_event(input_server input_event)
  ```

  <a id="worked-capi_8d16859e2d296079"></a>
  **Пример на LMX · `cn_server_pop_event`**

  Сохраним ответ `cn_server_pop_event` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := net\cute_net\cn_server_pop_event(server event)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [cute_net.h:9271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9271) · [Адаптер LMX: net.lm2:4116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4116)

  Источник: [cute_net.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:4116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4116) · [cute_net.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:4116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4116)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_8d16859e2d296079).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L4044)

  **Форма вызова [`cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L4044):**

  ```lm2
  net\cute_net\cn_server_update(input_server input_dt input_current_time)
  ```

  **Реализация в заголовке:** [cute_net.h:9188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9188) · [Адаптер LMX: net.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4035)

  Источник: [cute_net.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-509) · [Адаптер LMX: net.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4035)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_f24880ae276fdf53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L8811)

  Проверяет наличие событий в очереди на хосте и отправляет одно из них, если оно доступно.

  **Результат:** > 0, если событие было отправлено. 0, если событий нет. < 0 в случае сбоя.

  **Форма вызова [`enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L8811):**

  ```lm2
  net\enet\enet_host_check_events(input_arg1 input_arg2)
  ```

  **Реализация C:** [protocol.c:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1769)

  Источник: [protocol.c:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1759) · [enet.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-570) · [Адаптер LMX: net.lm2:8802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8802)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_9231fb418f86124f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:570 (enet: enet_host_check_events)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-570) · [Адаптер LMX: net.lm2:8802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8802)

- [`net\enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L9281)

  Отправляет все packet, находящиеся в очереди на указанном хосте, назначенным узлам.

  **Форма вызова [`enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L9281):**

  ```lm2
  net\enet\enet_host_flush(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эту function необходимо использовать только в случаях, когда необходимо отправить packet в очереди раньше, чем при вызове enet_host_service().

  </details>

  **Реализация C:** [protocol.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1752)

  Источник: [protocol.c:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1745) · [enet.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-572) · [Адаптер LMX: net.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9264)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_176ee1420728e47a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:572 (enet: enet_host_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-572) · [Адаптер LMX: net.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9264)

- [`net\enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L8828)

  Ожидает событий на указанном хосте и передает packet между хостом и его узлами.

  **Результат:** > 0, если событие произошло в течение указанного периода времени. 0, если событие не произошло. < 0 в случае сбоя.

  **Форма вызова [`enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L8828):**

  ```lm2
  net\enet\enet_host_service(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  enet_host_service следует вызывать достаточно регулярно для адекватной производительности.

  </details>

  **Реализация C:** [protocol.c:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1794)

  Источник: [protocol.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1780) · [enet.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-571) · [Адаптер LMX: net.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8816)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_3153064a9e075cfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:571 (enet: enet_host_service)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-571) · [Адаптер LMX: net.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8816)

- [`net\enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8991)

  **Форма вызова [`enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8991):**

  ```lm2
  net\enet\enet_peer_dispatch_incoming_reliable_commands(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [peer.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-808)

  Источник: [enet.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-600) · [Адаптер LMX: net.lm2:8982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8982) · [peer.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-808)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_7dc1e2c6dd57cb4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:600 (enet: enet_peer_dispatch_incoming_reliable_commands)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-600) · [Адаптер LMX: net.lm2:8982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8982)

- [`net\enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8999)

  **Форма вызова [`enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8999):**

  ```lm2
  net\enet\enet_peer_dispatch_incoming_unreliable_commands(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [peer.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-725)

  Источник: [enet.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-599) · [Адаптер LMX: net.lm2:8982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8982) · [peer.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-725)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_121daf251e11445c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:599 (enet: enet_peer_dispatch_incoming_unreliable_commands)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-599) · [Адаптер LMX: net.lm2:8982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8982)

- [`net\enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L9050)

  **Форма вызова [`enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L9050):**

  ```lm2
  net\enet\enet_peer_queue_acknowledgement(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [peer.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-605)

  Источник: [enet.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-598) · [Адаптер LMX: net.lm2:9039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9039) · [peer.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-605)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_eb73d3dd42a634a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:598 (enet: enet_peer_queue_acknowledgement)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-598) · [Адаптер LMX: net.lm2:9039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9039)

- [`net\enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L9034)

  **Форма вызова [`enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L9034):**

  ```lm2
  net\enet\enet_peer_queue_incoming_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [peer.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-847)

  Источник: [enet.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-597) · [Адаптер LMX: net.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9017) · [peer.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-847)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_7160313a754e0c09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:597 (enet: enet_peer_queue_incoming_command)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-597) · [Адаптер LMX: net.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9017)

- [`net\enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9070)

  **Форма вызова [`enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9070):**

  ```lm2
  net\enet\enet_peer_queue_outgoing_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [peer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-706)

  Источник: [enet.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-596) · [Адаптер LMX: net.lm2:9055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9055) · [peer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-706)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_28692119266604f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:596 (enet: enet_peer_queue_outgoing_command)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-596) · [Адаптер LMX: net.lm2:9055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9055)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
